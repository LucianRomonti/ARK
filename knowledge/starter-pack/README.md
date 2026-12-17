# ARK Basic Needs Starter

Copy the whole `ARK_DATA` folder to a USB drive. Open it in your file manager and double-click [START_HERE.html](ARK_DATA/START_HERE.html) to search. Nothing needs to be installed; it opens in an existing browser. Use [START_HERE.txt](ARK_DATA/START_HERE.txt) or [START_HERE_RO.txt](ARK_DATA/START_HERE_RO.txt) if browser search is unavailable.

This draft pack is separate from tests/fixtures/core-archive. Source links and human-review status travel with each card. Safety-critical drafts are not approved public-health instructions. Validate their summaries, regional applicability, and translations before publishing a release.

## Build the USB ZIP

From the repository root, run:

```sh
python -X utf8 scripts/build_usb_pack.py
```

This creates `dist/ARK-USB.zip` and verifies the ZIP. It rebuilds search using a temporary copy and does not change the source archive, write to a USB stick, or overwrite an existing ZIP. For another build, use `--output dist/ARK-USB-next.zip`.

Extract the ZIP, copy its contents to the stick, then double-click `OPEN ARK.html`. Keep `ARK_DATA` beside the launcher. The optional `autorun.inf` only suggests a display label; Windows will not launch the search on insertion. Python is only needed to build the ZIP, not to read it.

From the repository root:

```sh
python -X utf8 src/ark_search.py knowledge/starter-pack/ARK_DATA "apa potabila" --lang ro
```

From ARK_DATA, verify with `sha256sum -c manifests/checksums.sha256`.

After editing the catalog or cards, rebuild from the repository root before copying:

```sh
python -X utf8 scripts/build_offline_search.py knowledge/starter-pack/ARK_DATA
python -X utf8 scripts/build_offline_search.py knowledge/starter-pack/ARK_DATA --check
```

The HTML includes the card text locally and does not fetch files, make network calls, or use AI. The plain-text cards remain independent.
