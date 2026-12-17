# Core archive fixture

`ARK_DATA/` is the folder to copy. It is synthetic test data, not a release.
It deliberately has no app, installer, browser UI, search index, model or boot image.

1. Copy `ARK_DATA/` to a spare drive as ordinary files. On Debian, offline,
   open `START_HERE.txt` and `START_HERE_RO.txt` in a text editor. Follow
   the documented path and open the sample document directly.
2. Open `manifests/documents.jsonl` and check its title, path, source and license.
3. From the copied `ARK_DATA/` directory, run:

   ```sh
   sha256sum -c manifests/checksums.sha256
   ```

   Every line must report `OK`, and the command must exit zero.
4. In a separate disposable copy, change the sample file, run the same command,
   and expect a nonzero exit. Repeat with the sample file missing.
   Do not modify the original fixture for this test.

A successful check establishes byte integrity for these files only. It does not
establish authenticity or validate boot, search, AI, or long-term storage.

## Search prototype

From the repository root, with Python and its bundled SQLite FTS5 support:

```sh
python -X utf8 src/ark_search.py tests/fixtures/core-archive/ARK_DATA "water distillation" --lang en
python -X utf8 src/ark_search.py tests/fixtures/core-archive/ARK_DATA "apa distilare" --lang ro
```

The index is rebuilt in memory on each run. No dependencies to download,
no server, no AI, and no files written to the archive. Plain text is the only
indexed format in this prototype; the archive remains readable without search.
The two CDC-based water cards are safety-critical drafts for human review,
not approved release content. Search displays their review status.
