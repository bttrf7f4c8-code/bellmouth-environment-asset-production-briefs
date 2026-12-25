# Manifest check: Batch_001, Batch_002

**SYNTHETIC TEST DATA - not Bellmouth assets, not real progress**

**FAIL**: 9 fail, 0 warn, 0 info across 5 assets and 29 files. 5 meshes compared for repeated geometry.

Catalog progress: **3 of 3000 rows completed**, 0 made but not validated, 477 P1 rows not started.

| Priority | Rows | Completed | Made, not validated |
|---|---:|---:|---:|
| P1_Map_Core | 480 | 3 | 0 |
| P2_Settlement_Detail | 1320 | 0 | 0 |
| P3_Lore_Wildlife | 240 | 0 | 0 |
| P2_Map_Variation | 960 | 0 | 0 |

Categories started:

- Roads, pathways and circulation: 3 completed, 0 made, of 120

Next P1 rows in catalog order: ORRA-0001 Rough limestone wall panel, ORRA-0002 Whitewashed lime-plaster wall panel, ORRA-0003 Weathered timber-frame wall panel, ORRA-0004 Dark fired-brick foundation wall, ORRA-0005 Curved corner masonry module, ORRA-0006 Chamfered street corner facade, ORRA-0007 Ground-floor narrow rowhouse shell, ORRA-0008 Two-storey fisherman's house shell, ORRA-0009 Three-storey merchant house shell, ORRA-0010 Terraced hillside cottage shell, ORRA-0011 Small stone chapel exterior, ORRA-0012 Council hall exterior module, ORRA-0013 Harbor warehouse shell, ORRA-0014 Sloped-roof granary shell, ORRA-0015 Raised pier dwelling shell, ORRA-0016 Courtyard apartment wing, ORRA-0017 Covered passage arcade bay, ORRA-0018 Masonry archway module, ORRA-0019 Exterior stair tower module, ORRA-0020 Public market hall shell

## Findings

- FAIL `catalog_mismatch` Batch_001 / ORRA-0103_C: priority is 'P2_Map_Variation', catalog says 'P1_Map_Core'
- FAIL `id_not_in_catalog` Batch_002 / ORRA-9999_X: ORRA-9999 is not a catalog row
- FAIL `licence_missing` Batch_002 / licences/: no licence or provenance statement in the batch
- FAIL `name_collision` * / textures/T_BM_A_BC.png: same filename, different content: Batch_001/textures/T_BM_A_BC.png 256611a2c9, Batch_002/textures/T_BM_A_BC.png d9298a10d1
- FAIL `name_collision` * / textures/T_BM_A_N.png: same filename, different content: Batch_001/textures/T_BM_A_N.png 4ef6594955, Batch_002/textures/T_BM_A_N.png d14871b171
- FAIL `name_collision` * / textures/T_BM_A_ORM.png: same filename, different content: Batch_001/textures/T_BM_A_ORM.png 12abac9b64, Batch_002/textures/T_BM_A_ORM.png 21ef02c867
- FAIL `primary_repeated` * / ORRA-0101: 2 primary assets for one catalog row: ['Batch_001/ORRA-0101_A', 'Batch_002/ORRA-0101_A2']
- FAIL `provenance_missing` Batch_001 / ORRA-0102_B: no provenance given
- FAIL `repeated_geometry` * / ORRA-0102_B: same mesh as Batch_001/ORRA-0101_A: ship a material or placement variant instead of a second mesh
