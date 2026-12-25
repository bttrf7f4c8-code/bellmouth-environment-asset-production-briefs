# Production tracker

Updated 2026-12-25 20:23 UTC. Written by `tools/deliver_batch.py tracker` from the files and the verified uploads.

| | Catalog rows |
|---|---:|
| Completed (files exist) | 60 |
| Validated (file checks passed) | 60 |
| Uploaded (content verified on GitHub) | 60 |
| Remaining (not started) | 2940 |
| Total | 3000 |

Nothing has been tested in Unreal. Row by row: `tracker/tracker.csv`.

## Uploads

`git push` rows: meshes, textures, previews, reports and checksums are in this repository. Their editable .blend files and ZIPs are sent to the owner directly, because the production session may not create GitHub Releases.

| Batch | Rows | Where | Size | Date |
|---|---|---|---:|---|
| Batch_001 | ORRA-0101 to ORRA-0120 (20) | [commit a81dba4](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/a81dba42e486add61f97355400f28af3386bf504/Batch_001) | 159 MB | 2026-12-25 20:23 |
| Batch_002 | ORRA-0121 to ORRA-0140 (20) | [commit 0412f00](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/0412f0063562e96a6d30f8ad704d5dd6ee26c291/Batch_002) | 218 MB | 2026-12-25 20:23 |
| Batch_003 | ORRA-0141 to ORRA-0160 (20) | [commit a81dba4](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/a81dba42e486add61f97355400f28af3386bf504/Batch_003) | 176 MB | 2026-12-25 20:23 |

## By category

| Category | Rows | Completed | Validated | Uploaded | Remaining |
|---|---:|---:|---:|---:|---:|
| Modular town architecture | 120 | 0 | 0 | 0 | 120 |
| Roofs, galleries and structure | 120 | 0 | 0 | 0 | 120 |
| Doors, windows and glazing | 120 | 0 | 0 | 0 | 120 |
| Commerce and facade detail | 120 | 0 | 0 | 0 | 120 |
| Harbor and coastal structures | 120 | 0 | 0 | 0 | 120 |
| Roads, pathways and circulation | 120 | 20 | 20 | 20 | 100 |
| Terrain and geological formations | 120 | 20 | 20 | 20 | 100 |
| Water, shore and wet ground | 120 | 20 | 20 | 20 | 100 |
| Trees and woody vegetation | 120 | 0 | 0 | 0 | 120 |
| Understory and ground cover | 120 | 0 | 0 | 0 | 120 |
| Farms, orchards and gardens | 120 | 0 | 0 | 0 | 120 |
| Player settlement construction kit | 120 | 0 | 0 | 0 | 120 |
| Water, energy and town utilities | 120 | 0 | 0 | 0 | 120 |
| Lighting and street furniture | 120 | 0 | 0 | 0 | 120 |
| Kitchen, bakery and dining | 120 | 0 | 0 | 0 | 120 |
| Homes, textiles and interiors | 120 | 0 | 0 | 0 | 120 |
| Workshop and trades | 120 | 0 | 0 | 0 | 120 |
| Education, medicine and community | 120 | 0 | 0 | 0 | 120 |
| Markets and food supplies | 120 | 0 | 0 | 0 | 120 |
| Containers, resources and inventory props | 120 | 0 | 0 | 0 | 120 |
| Vehicles and travel scenery | 120 | 0 | 0 | 0 | 120 |
| Local wildlife and environmental life | 120 | 0 | 0 | 0 | 120 |
| Lore, ruins and old infrastructure | 120 | 0 | 0 | 0 | 120 |
| Tileable visual surfaces and decals | 120 | 0 | 0 | 0 | 120 |
| Wayfinding and civic identity | 120 | 0 | 0 | 0 | 120 |

## Checkpoint

* In production: Batch_004 harbor (ORRA-0081 to 0100) and Batch_005 town architecture (ORRA-0001 to 0020).
* Next in order: 0021 to 0080 (roofs, doors and windows, shopfronts), then 0161 to 0200 (trees, ground cover), then 0201 to 0500, then variants V2 to V6 of every family (0501 to 3000).
* To resume: read this file and tracker/tracker.csv, copy shared/orra_core.py (1.0.5) and shared/textures into the new batch, write its generator.py, validate, finalize, then deliver_batch.py pack, push, record.
* Open: nothing has been tested in Unreal. GitHub Releases cannot be created by the production session (HTTP 403).
