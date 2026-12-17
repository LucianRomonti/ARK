"""Build a USB-ready ARK ZIP from the starter archive (maintainer tool)."""
import argparse
from pathlib import Path
import shutil
import stat
import sys
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from build_offline_search import build

REPO = Path(__file__).resolve().parents[1]
ARCHIVE = REPO / "knowledge" / "starter-pack" / "ARK_DATA"
DEFAULT_OUTPUT = REPO / "dist" / "ARK-USB.zip"
LAUNCHER = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Open ARK</title>
<meta http-equiv="refresh" content="0; url=ARK_DATA/START_HERE.html">
</head><body><main>
<h1>ARK Offline Library</h1>
<p><a href="ARK_DATA/START_HERE.html">Open search / Deschide c&#259;utarea</a></p>
<p><a href="ARK_DATA/START_HERE.txt">English plain-text index</a> |
<a href="ARK_DATA/START_HERE_RO.txt">Index &#238;n rom&#226;n&#259;</a></p>
</main></body></html>
"""
README = """ARK Offline Library

Double-click OPEN ARK.html in the extracted folder to search offline.
Deschide OPEN ARK.html din dosarul extras pentru a cauta offline.

Keep ARK_DATA beside OPEN ARK.html. No internet, Python, or installation is
needed to read the archive. For plain text, use ARK_DATA/START_HERE.txt or
ARK_DATA/START_HERE_RO.txt. Windows does not launch ARK on insertion;
autorun.inf contains a display label only.

Draft content: check the review status before relying on any safety guidance.
Material provizoriu: verifica stadiul revizuirii instructiunilor de siguranta.
"""
LABEL = b"[AutoRun]\r\nlabel=ARK Offline Library\r\n"


def reject_links(root):
    for path in (root, *root.rglob("*")):
        info = path.lstat()
        if path.is_symlink() or (
            getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
        ):
            raise ValueError(f"Archive contains a link or reparse point: {path}")
        if not (stat.S_ISDIR(info.st_mode) or stat.S_ISREG(info.st_mode)):
            raise ValueError(f"Archive contains a non-file entry: {path}")


def package(archive, output):
    if output.suffix.lower() != ".zip":
        raise ValueError("The output filename must end in .zip.")
    if output.exists():
        raise FileExistsError(f"Will not replace existing ZIP: {output}")
    reject_links(archive)
    with tempfile.TemporaryDirectory(prefix="ark-usb-") as directory:
        stage = Path(directory).resolve()
        data = stage / "ARK_DATA"
        shutil.copytree(archive, data)
        build(data)
        (stage / "OPEN ARK.html").write_bytes(LAUNCHER.encode("utf-8"))
        (stage / "READ ME.txt").write_bytes(README.encode("utf-8"))
        (stage / "autorun.inf").write_bytes(LABEL)

        files = sorted(
            (p.relative_to(stage).as_posix(), p)
            for p in stage.rglob("*") if p.is_file()
        )
        staged_zip = stage / "verified.zip"
        with ZipFile(staged_zip, "w") as bundle:
            for name, path in files:
                info = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
                info.create_system = 3
                info.external_attr = (stat.S_IFREG | 0o644) << 16
                bundle.writestr(info, path.read_bytes(), compress_type=ZIP_DEFLATED)
        output.parent.mkdir(parents=True, exist_ok=True)
        with staged_zip.open("rb") as source, output.open("xb") as target:
            try:
                shutil.copyfileobj(source, target)
                target.flush()
            except OSError:
                target.close()
                output.unlink()
                raise
        try:
            with ZipFile(output) as bundle:
                bad = bundle.testzip()
                if bad is not None:
                    raise ValueError(f"ZIP verification failed for {bad}")
        except (OSError, ValueError):
            output.unlink()
            raise
    print(f"{output}: {len(files)} verified ZIP entries.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT,
                        help="new ZIP path (default: dist/ARK-USB.zip)")
    args = parser.parse_args()
    try:
        package(ARCHIVE, args.output.absolute())
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"ARK USB build: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
