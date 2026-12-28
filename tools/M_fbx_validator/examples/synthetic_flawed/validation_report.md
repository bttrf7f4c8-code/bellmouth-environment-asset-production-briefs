# Validation: flawed

**SYNTHETIC TEST DATA - not Bellmouth assets**

31 assets re-imported in Blender 5.2.6 LTS: **0 pass, 7 pass with warnings, 24 fail**. Batch-level checks: FAIL.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0001_WrongScale | FAIL | 524 | 1 | 0.02 x 0.02 x 0.00 | FAIL `unit_scale`: raw FBX size is about 0.01x the manifest size after unit conversion<br>FAIL `bounds`: bounds_min_m manifest [-1.0, -1.0, -0.05] vs measured [-0.01, -0.01, -0.0005] (off by 0.9900 m); bounds_max_m manifest [1.0, 1.0, 0.25] vs measured [0.01, 0.01, 0.0025] (off by 0.9900 m); dimensions_m manifest [2.0, 2.0, 0.3] vs measured [0.02, 0.02, 0.003] (off by 1.9800 m)<br>FAIL `texel_density`: M_BM_TestStone: 100x the density its 2.0 m tile implies; M_BM_TestSoil: 99.9x the density its 1.0 m tile implies |
| ORRA-0002_UnitOnlyInHeader | WARN | 524 | 1 | 2.00 x 2.00 x 0.30 | WARN `unit_scale`: size is only right if the importer honours UnitScaleFactor=100; with 'Convert Scene Unit' off it arrives 100x too small |
| ORRA-0003_ConversionOnNode | WARN | 524 | 1 | 2.00 x 2.00 x 0.30 | WARN `transforms`: ORRA-0003_ConversionOnNode: the unit/axis conversion sits on the FBX node (rotation [-90.0, 0.0, 0.0], scale [100.0, 100.0, 100.0]), not in the mesh: export with bake_space_transform<br>WARN `ucx_transforms`: UCX_ORRA-0003_ConversionOnNode_00: the unit/axis conversion sits on the FBX node (rotation [-90.0, 0.0, 0.0], scale [100.0, 100.0, 100.0]), not in the mesh: export with bake_space_transform |
| ORRA-0004_FlippedShell | FAIL | 524 | 1 | 2.00 x 2.00 x 0.30 | FAIL `winding`: 1 closed shell(s) are inside out |
| ORRA-0005_MixedWinding | FAIL | 524 | 1 | 2.00 x 2.00 x 0.30 | FAIL `winding`: 4 edges join faces of opposite winding in 1 shell(s) |
| ORRA-0006_MissingUV | FAIL | 524 | 1 | 2.00 x 2.00 x 0.30 | FAIL `uv_layer`: no UV layer |
| ORRA-0007_CollapsedUV | FAIL | 524 | 1 | 2.00 x 2.00 x 0.30 | FAIL `uv_area`: 524 of 524 triangles (100.00%) have no UV area |
| ORRA-0008_WrongTexelDensity | WARN | 524 | 1 | 2.00 x 2.00 x 0.30 | WARN `texel_density`: M_BM_TestStone: 5x the density its 2.0 m tile implies; M_BM_TestSoil: 5x the density its 1.0 m tile implies |
| ORRA-0009_MissingMaterial | FAIL | 512 | 1 | 2.00 x 2.00 x 0.05 | FAIL `material_slots`: mesh has no material slots; slots [] differ from manifest ['M_BM_TestStone'] |
| ORRA-0010_UnusedSlot | FAIL | 512 | 1 | 2.00 x 2.00 x 0.05 | FAIL `material_slots`: slots with no faces: ['M_BM_TestStone'] |
| ORRA-0011_MissingColours | FAIL | 524 | 1 | 2.00 x 2.00 x 0.30 | FAIL `vertex_colors`: no vertex colour layer |
| ORRA-0012_ColourOutOfRange | FAIL | 524 | 1 | 2.00 x 2.00 x 0.30 | FAIL `vertex_colors`: values outside 0..1: min [0.005, 0.002, 0.003, 0.002] max [2.499, 2.494, 2.498, 2.498] |
| ORRA-0013_NonConvexUCX | FAIL | 524 | 1 | 2.00 x 2.00 x 0.30 | FAIL `ucx_convex`: not convex: UCX_ORRA-0013_NonConvexUCX_00 (by 1.414 m) |
| ORRA-0014_InsideOutUCX | FAIL | 524 | 1 | 2.00 x 2.00 x 0.30 | FAIL `ucx_closed`: inside out: ['UCX_ORRA-0014_InsideOutUCX_00'] |
| ORRA-0015_OversizeUCX | FAIL | 524 | 1 | 2.00 x 2.00 x 0.30 | FAIL `ucx_size`: UCX_ORRA-0015_OversizeUCX_00 sticks out 4.250 m past the render mesh |
| ORRA-0016_MissingUCX | FAIL | 524 | 0 | 2.00 x 2.00 x 0.30 | FAIL `ucx_count`: manifest says 1 hull(s), file has 0 |
| ORRA-0017_WrongBounds | FAIL | 524 | 1 | 2.00 x 2.00 x 0.30 | FAIL `bounds`: bounds_max_m manifest [1.0, 1.0, 0.3] vs measured [1.0, 1.0, 0.25] (off by 0.0500 m) |
| ORRA-0018_NameMismatch | FAIL | 524 | 1 | 2.00 x 2.00 x 0.30 | FAIL `object_names`: render mesh is called SM_SomethingElse, expected ORRA-0018_NameMismatch |
| ORRA-0019_WrongTriangleCount | FAIL | 524 | 1 | 2.00 x 2.00 x 0.30 | FAIL `counts`: triangles manifest 9999 vs file 524 |
| ORRA-0020_DegenerateTris | FAIL | 530 | 1 | 2.00 x 2.00 x 0.35 | FAIL `degenerate_triangles`: 6 of 530 triangles have (near) zero area<br>WARN `duplicate_faces`: 5 triangles duplicate another one in the same place |
| ORRA-0021_DuplicateFaces | FAIL | 1048 | 1 | 2.00 x 2.00 x 0.30 | FAIL `duplicate_faces`: 524 triangles duplicate another one in the same place |
| ORRA-0022_LooseVertex | WARN | 524 | 1 | 2.00 x 2.00 x 0.30 | WARN `loose_geometry`: 1 loose vertices, 0 loose edges |
| ORRA-0023_BrokenSeam | FAIL | 524 | 1 | 2.00 x 2.00 x 0.30 | FAIL `seam_x`: 34 of 34 open seam vertices are more than 1 mm from the opposite edge (worst 15.0 mm) |
| ORRA-0024_SteppedCappedEnds | WARN | 12 | 1 | 2.00 x 0.30 x 0.43 | WARN `seam_x`: 2 of 8 capped seam vertices are more than 1 mm from the opposite edge (worst 30.0 mm): ends are closed, so a visible step, not a hole |
| ORRA-0025_SteppedRecessedCaps | WARN | 12 | 1 | 2.00 x 0.30 x 0.43 | WARN `seam_x`: 2 of 8 capped seam vertices are more than 1 mm from the opposite edge (worst 30.0 mm): ends are closed, so a visible step, not a hole |
| ORRA-0026_DeepRecessedCaps | FAIL | 12 | 1 | 2.00 x 0.30 x 0.43 | FAIL `seam_x`: 2 of 8 open seam vertices are more than 1 mm from the opposite edge (worst 30.0 mm) |
| ORRA-0027_NaNVertex | FAIL |  |  |  | FAIL `finite_coords`: NaN/Inf vertex positions in ['ORRA-0027_NaNVertex']; geometry checks skipped |
| ORRA-0028_OffsetNode | FAIL | 524 | 1 | 2.00 x 2.00 x 0.30 | FAIL `transforms`: ORRA-0028_OffsetNode: object is offset by [0.5, 0.0, 0.0] m; the offset belongs in the mesh or the level, not in the node<br>FAIL `bounds`: bounds_min_m manifest [-1.0, -1.0, -0.05] vs measured [-0.5, -1.0, -0.05] (off by 0.5000 m); bounds_max_m manifest [1.0, 1.0, 0.25] vs measured [1.5, 1.0, 0.25] (off by 0.5000 m)<br>WARN `ucx_size`: UCX_ORRA-0028_OffsetNode_00 sticks out 0.500 m past the render mesh |
| ORRA-0029_FarPivot | WARN | 524 | 1 | 2.00 x 2.00 x 0.30 | WARN `pivot`: origin is 29.000 m outside the bounds |
| ORRA-0030_MissingFile | FAIL |  |  |  | FAIL `file_present`: missing: meshes/ORRA-0030_MissingFile.fbx |
| ORRA-0031_ZeroNormals | FAIL | 524 | 1 | 2.00 x 2.00 x 0.30 | FAIL `normals`: 30 zero-length/non-finite, 0.00% of corners oppose their face |

## Batch-level

- FAIL `textures:M_BM_TestStone`: textures/T_BM_TestStone_ORM.png is 60x64, not power of two
- FAIL `textures:M_BM_TestSoil`: missing textures/T_BM_TestSoil_N.png
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
- WARN `unlisted_fbx`: FBX files not in the manifest: ['Stray.fbx']
