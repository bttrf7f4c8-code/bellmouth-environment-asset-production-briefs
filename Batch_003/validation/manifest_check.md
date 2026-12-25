# Manifest check: Batch_003

**WARN**: 0 fail, 5 warn, 1 info across 37 assets and 123 files. 37 meshes compared for repeated geometry.

Catalog progress: **20 of 3000 rows completed**, 0 made but not validated, 460 P1 rows not started.

| Priority | Rows | Completed | Made, not validated |
|---|---:|---:|---:|
| P1_Map_Core | 480 | 20 | 0 |
| P2_Settlement_Detail | 1320 | 0 | 0 |
| P3_Lore_Wildlife | 240 | 0 | 0 |
| P2_Map_Variation | 960 | 0 | 0 |

Categories started:

- Water, shore and wet ground: 20 completed, 0 made, of 120

Next P1 rows in catalog order: ORRA-0001 Rough limestone wall panel, ORRA-0002 Whitewashed lime-plaster wall panel, ORRA-0003 Weathered timber-frame wall panel, ORRA-0004 Dark fired-brick foundation wall, ORRA-0005 Curved corner masonry module, ORRA-0006 Chamfered street corner facade, ORRA-0007 Ground-floor narrow rowhouse shell, ORRA-0008 Two-storey fisherman's house shell, ORRA-0009 Three-storey merchant house shell, ORRA-0010 Terraced hillside cottage shell, ORRA-0011 Small stone chapel exterior, ORRA-0012 Council hall exterior module, ORRA-0013 Harbor warehouse shell, ORRA-0014 Sloped-roof granary shell, ORRA-0015 Raised pier dwelling shell, ORRA-0016 Courtyard apartment wing, ORRA-0017 Covered passage arcade bay, ORRA-0018 Masonry archway module, ORRA-0019 Exterior stair tower module, ORRA-0020 Public market hall shell

## Findings

- WARN `file_unlisted` Batch_003 / textures/T_BM_HarborEdgeMask_M.png: on disk but not referenced by the manifest
- WARN `file_unlisted` Batch_003 / textures/T_BM_WaterFoam_M.png: on disk but not referenced by the manifest
- WARN `file_unlisted` Batch_003 / textures/T_BM_WaterRipple_N.png: on disk but not referenced by the manifest
- WARN `file_unlisted` Batch_003 / textures/T_BM_WaterfallStreaks_M.png: on disk but not referenced by the manifest
- WARN `repeated_geometry` * / ORRA-0146_HarborWaterOpen: same mesh as Batch_003/ORRA-0146_HarborWaterEdge: ship a material or placement variant instead of a second mesh
