# Manifest check: Batch_006

**WARN**: 0 fail, 10 warn, 3 info across 30 assets and 110 files. 30 meshes compared for repeated geometry.

Catalog progress: **0 of 3000 rows completed**, 8 made but not validated, 480 P1 rows not started.

| Priority | Rows | Completed | Made, not validated |
|---|---:|---:|---:|
| P1_Map_Core | 480 | 0 | 0 |
| P2_Settlement_Detail | 1320 | 0 | 0 |
| P3_Lore_Wildlife | 240 | 0 | 0 |
| P2_Map_Variation | 960 | 0 | 8 |

Categories started:

- Roads, pathways and circulation: 0 completed, 8 made, of 120

Next P1 rows in catalog order: ORRA-0001 Rough limestone wall panel, ORRA-0002 Whitewashed lime-plaster wall panel, ORRA-0003 Weathered timber-frame wall panel, ORRA-0004 Dark fired-brick foundation wall, ORRA-0005 Curved corner masonry module, ORRA-0006 Chamfered street corner facade, ORRA-0007 Ground-floor narrow rowhouse shell, ORRA-0008 Two-storey fisherman's house shell, ORRA-0009 Three-storey merchant house shell, ORRA-0010 Terraced hillside cottage shell, ORRA-0011 Small stone chapel exterior, ORRA-0012 Council hall exterior module, ORRA-0013 Harbor warehouse shell, ORRA-0014 Sloped-roof granary shell, ORRA-0015 Raised pier dwelling shell, ORRA-0016 Courtyard apartment wing, ORRA-0017 Covered passage arcade bay, ORRA-0018 Masonry archway module, ORRA-0019 Exterior stair tower module, ORRA-0020 Public market hall shell

## Findings

- WARN `file_unlisted` Batch_006 / source/Batch_006.blend1: on disk but not referenced by the manifest
- WARN `layout` Batch_006 / README.md: expected file is missing from the batch folder
- WARN `primary_missing` * / ORRA-0101: only ['alternate'] delivered: the row itself is not covered
- WARN `primary_missing` * / ORRA-0106: only ['alternate'] delivered: the row itself is not covered
- WARN `primary_missing` * / ORRA-0116: only ['alternate'] delivered: the row itself is not covered
- WARN `primary_missing` * / ORRA-0117: only ['alternate'] delivered: the row itself is not covered
- WARN `primary_missing` * / ORRA-0118: only ['alternate'] delivered: the row itself is not covered
- WARN `primary_missing` * / ORRA-0120: only ['alternate'] delivered: the row itself is not covered
- WARN `repeated_geometry` * / ORRA-2101_PitchRoad_1m_C: same mesh as Batch_006/ORRA-2101_PitchRoad_1m_A: ship a material or placement variant instead of a second mesh
- WARN `repeated_geometry` * / ORRA-2101_PitchRoad_1m_C: same mesh as Batch_006/ORRA-2101_PitchRoad_1m_B: ship a material or placement variant instead of a second mesh
