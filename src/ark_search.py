"""Search a small ARK text archive locally. The index is derived, never required."""
import argparse
from contextlib import closing
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sqlite3

TERMS = re.compile(r"[^\W_]+", re.UNICODE)


def local_text(archive, record):
    name = record["path"]
    relative = PurePosixPath(name)
    if (relative.is_absolute() or ".." in relative.parts
            or "\\" in name or ":" in name or relative.suffix.lower() != ".txt"):
        raise ValueError(f"Invalid text document path: {name!r}")
    path = (archive / relative).resolve()
    if archive not in path.parents:
        raise ValueError(f"Document escapes archive: {name!r}")
    raw = path.read_bytes()
    if (len(raw) != record["size_bytes"]
            or hashlib.sha256(raw).hexdigest() != record["sha256"]):
        raise ValueError(f"Document checksum or size mismatch: {name}")
    return raw.decode("utf-8-sig")


def search(archive, query, language, limit):
    terms = TERMS.findall(query)
    if not terms:
        raise ValueError("Enter at least one search word.")
    if len(terms) > 24 or len(query) > 256:
        raise ValueError("Search is limited to 24 words and 256 characters.")
    match = " AND ".join(f'"{term}"' for term in terms)
    archive = archive.resolve()
    with closing(sqlite3.connect(":memory:")) as db:
        try:
            db.execute("""
                CREATE VIRTUAL TABLE docs USING fts5(
                    title, path UNINDEXED, language UNINDEXED, body,
                    review UNINDEXED, tokenize='unicode61 remove_diacritics 2'
                )
            """)
        except sqlite3.OperationalError as exc:
            if "no such module" in str(exc):
                raise ValueError("This Python SQLite build does not provide FTS5.") from exc
            raise
        with (archive / "manifests" / "documents.jsonl").open(encoding="utf-8-sig") as src:
            for lineno, line in enumerate(src, 1):
                if not line.strip():
                    continue
                try:
                    record = json.loads(line)
                    if record["schema_version"] != 1:
                        raise ValueError("Unsupported metadata schema")
                    if PurePosixPath(record["path"]).suffix.lower() != ".txt":
                        continue  # Other formats remain directly accessible.
                    db.execute("INSERT INTO docs VALUES (?, ?, ?, ?, ?)", (
                        record["title"], record["path"], record["language"],
                        local_text(archive, record),
                        record["verification_status"],
                    ))
                except (KeyError, TypeError, ValueError, OSError) as exc:
                    raise ValueError(f"documents.jsonl line {lineno}: {exc}") from exc
        return db.execute("""
            SELECT title, path, language, review, snippet(docs, 3, '[', ']', ' ... ', 14)
            FROM docs WHERE docs MATCH ? AND (? IS NULL OR language = ?)
            ORDER BY bm25(docs, 8, 0, 0, 1, 0), path LIMIT ?
        """, (match, language, language, limit)).fetchall()


def safe_line(value):
    return "".join(ch if ch.isprintable() else " " for ch in str(value))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="directory containing ARK_DATA files")
    parser.add_argument("query", help="words to find; put multiple words in quotes")
    parser.add_argument("--lang", choices=("en", "ro"))
    parser.add_argument("--limit", type=int, default=10)
    args = parser.parse_args()
    if not 1 <= args.limit <= 50:
        parser.error("--limit must be 1 through 50")
    try:
        rows = search(args.archive, args.query, args.lang, args.limit)
    except (OSError, ValueError, sqlite3.Error) as exc:
        parser.exit(2, f"ARK search: {safe_line(exc)}\n")
    for title, path, language, review, snippet in rows:
        print(safe_line(f"[{language} | {review}] {title}"))
        print("  " + safe_line(path))
        print("  " + safe_line(snippet))
    if not rows:
        print("No matching documents.")


if __name__ == "__main__":
    main()
