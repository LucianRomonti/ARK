"""Build the portable ARK browser search from a local text archive."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sys

TEMPLATE = Path(__file__).resolve().parents[1] / "ui" / "offline-search.html"
COMPONENT = re.compile(r"[A-Za-z0-9_][A-Za-z0-9_.-]*")


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def read_records(root):
    records = []
    seen = set()
    catalog = root / "manifests/documents.jsonl"
    for lineno, line in enumerate(catalog.read_text(encoding="utf-8-sig").splitlines(), 1):
        if not line.strip():
            continue
        row = json.loads(line)
        name = row["path"]
        rel = PurePosixPath(name)
        if rel.suffix.lower() != ".txt":
            continue
        if row["schema_version"] != 1 or row["language"] not in {"en", "ro"}:
            raise ValueError(f"{catalog.name}:{lineno}: unsupported schema or language")
        if (not name.startswith("knowledge/") or rel.as_posix() != name
                or not all(COMPONENT.fullmatch(part) for part in rel.parts)):
            raise ValueError(f"{catalog.name}:{lineno}: unsafe local path")
        path = (root / rel).resolve(strict=True)
        if root not in path.parents or name in seen:
            raise ValueError(f"{catalog.name}:{lineno}: escaping or duplicate path")
        seen.add(name)
        data = path.read_bytes()
        if len(data) != row["size_bytes"] or digest(data) != row["sha256"]:
            raise ValueError(f"Document size or checksum mismatch: {name}")
        records.append(dict(path=name, title=row["title"], lang=row["language"],
                            priority=row["priority"], review=row["verification_status"],
                            body=data.decode("utf-8-sig")))
    if not records:
        raise ValueError("No searchable text documents in this archive.")
    return records


def build(root, check=False):
    index = read_records(root)
    template = TEMPLATE.read_text(encoding="utf-8")
    marker = "__ARK_DATA__"
    if template.count(marker) != 1:
        raise ValueError("The search template must contain exactly one data marker.")
    # Prevent an archived string from terminating the HTML script element.
    payload = json.dumps(index, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    html = template.replace(marker, payload).encode("utf-8")
    homepage = root / "START_HERE.html"
    checksum_file = root / "manifests/checksums.sha256"
    files = {f.relative_to(root).as_posix(): f for f in root.rglob("*")
             if f.is_file() and f not in {homepage, checksum_file}}
    names = sorted([*files, homepage.name])
    for name in names:
        if not all(COMPONENT.fullmatch(part) for part in PurePosixPath(name).parts):
            raise ValueError(f"Cannot put a nonportable path in the checksum manifest: {name!r}")
        if name in files and root not in files[name].resolve().parents:
            raise ValueError(f"File escapes archive: {name!r}")
    checksums = "".join(
        f"{digest(html if name == homepage.name else files[name].read_bytes())}  {name}\n"
        for name in names
    ).encode("ascii")
    if check:
        if homepage.read_bytes() != html or checksum_file.read_bytes() != checksums:
            raise ValueError("Search page or checksums are out of date; rebuild before copying.")
    else:
        homepage.write_bytes(html)
        checksum_file.write_bytes(checksums)
    print(f"{homepage.name}: {len(index)} searchable cards; {len(names)} checksums.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="directory containing ARK_DATA files")
    parser.add_argument("--check", action="store_true", help="verify the page without writing")
    args = parser.parse_args()
    try:
        build(args.archive.resolve(), args.check)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"ARK offline search: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
