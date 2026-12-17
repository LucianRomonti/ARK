# ARK Basic Needs Starter

Open [START_HERE.txt](ARK_DATA/START_HERE.txt) or [START_HERE_RO.txt](ARK_DATA/START_HERE_RO.txt). Copy only ARK_DATA for offline reading.

This draft pack is separate from tests/fixtures/core-archive. Source links and human-review status travel with each card. Safety-critical drafts are not approved public-health instructions. Validate their summaries, regional applicability, and translations before publishing a release.

From the repository root:

```sh
python -X utf8 src/ark_search.py knowledge/starter-pack/ARK_DATA "apa potabila" --lang ro
```

From ARK_DATA, verify with `sha256sum -c manifests/checksums.sha256`.
