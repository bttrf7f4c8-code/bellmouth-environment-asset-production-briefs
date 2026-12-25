# Tool L: manifest, licence and duplicate checker

Reads one or more batch folders and compares them with the 3,000-row catalog. Python 3.9+ standard library only. It never deletes, renames or edits an asset.

    python orra_manifest_check.py <batch_dir> [<batch_dir> ...] [--catalog CSV] [--out DIR] [--next 20]
    python orra_manifest_check.py /path/to/folder_with_batches

The default catalog is `../../catalog/Orra_Bellmouth_3000_Asset_Catalog.csv`. Reports: `manifest_check.json`, `.md`, `_findings.csv`, `_hashes.csv` (SHA-256 of every file) and `_progress.csv`. They go to `<batch>/validation/` for one batch, or a `reports/` folder beside the batches for several. Exit code: 0 no FAIL, 1 at least one FAIL, 2 could not run.

Run Tool M first: repeated geometry and progress both use its report.

## What it checks

- Every asset ID exists in the catalog, and family, variant, category, priority and asset name match the row.
- Exactly one `primary` asset per catalog row across all batches.
- Byte-identical files, and the same filename with different content. The same shared texture copied into several batches is reported as information only.
- The same mesh delivered twice: moved copies are a FAIL between two rows; rotated, mirrored or scaled copies are a WARN.
- Missing provenance or licence folder, external sources without a licence name.
- Files listed but missing, on disk but unlisted, absolute paths, and names that differ only in letter case.
- `status.csv` against the manifest, and assets marked `validated` without a matching, current Tool M report.

## What counts as completed

A row is completed only if its primary asset is marked `validated`, Tool M gave it PASS or WARN, and that report was made from the FBX now on disk. Everything else is "made, not validated" or not started.

## Limits

- Repeated geometry compares size, area and mass distribution at equal triangle and vertex counts. A copy that was re-triangulated, decimated or slightly edited is not caught.
- It cannot judge whether a provenance statement is true.

`python test_orra_manifest_check.py` runs the synthetic tests; the last real output is in `examples/test_output.txt`.
