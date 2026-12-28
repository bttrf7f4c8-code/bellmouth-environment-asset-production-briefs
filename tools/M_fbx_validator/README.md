# Tool M: FBX batch validator

Re-imports every FBX in a batch into an empty Blender scene, also reads the raw FBX, and compares both with `manifest.json`. It is read-only: it reports defects and never repairs or rewrites an export.

    python orra_validate.py <batch_dir> [--only ORRA-0101,ORRA-0113] [--out DIR] [--quiet]
    blender -b --factory-startup -P orra_validate.py -- <batch_dir>

It needs `bpy` and was built and tested with the `bpy` 5.2.6 module. The second form (full Blender program) uses the same code but has not been run. Reports go to `<batch>/validation/`: `validation_report.json`, `.csv` and `.md`. Exit code: 0 no FAIL, 1 at least one FAIL, 2 could not run.

## What it checks

| Check | FAIL when | WARN when |
|---|---|---|
| `file_present`, `file_name` | file missing, or stem differs from the asset name | blend or preview missing |
| `finite_coords` | NaN or infinite positions | |
| `object_names` | not exactly one render mesh with the asset's name plus `UCX_` hulls | |
| `transforms` | offset, leftover rotation or non-uniform scale | unit/axis conversion sits on the FBX node instead of in the mesh |
| `unit_scale` | raw size in cm is wrong | right only if the importer honours UnitScaleFactor |
| `bounds`, `counts` | more than 2 mm off, triangle count differs | vertex count differs |
| `material_slots` | empty, unused, missing or undocumented slot | order differs |
| `uv_layer`, `uv_area` | missing, non-finite, or over 5% of triangles without UV area (for a material whose `tile_size_m` is over 100 m, such as one picture over a sky dome, the area is measured against that size) | over 0.5% |
| `texel_density` | outside 0.1 to 10x of the tile size | outside 0.5 to 2x |
| `vertex_colors` | missing or outside 0..1 | other layer name |
| `degenerate_triangles`, `duplicate_faces` | over 0.5%, over 1% | any |
| `normals` | zero-length, or over 20% oppose their face | over 1% |
| `winding` | a closed shell is inside out, or neighbours disagree | |
| `ucx_*` | wrong count or name, not convex, open, inside out, far too big | sticks out noticeably |
| `seam_x`, `seam_y` | open edges on opposite module faces differ by over 1 mm | up to 1% of them, or closed ends that differ (a step, not a hole); a closing face up to 6 mm behind the end counts as closed |
| `pivot`, `loose_geometry` | | origin outside the bounds; loose vertices |

At batch level it checks that textures exist with power-of-two sizes, the 1 m reference cube, and FBX files nobody listed. All thresholds are in the `T` table at the top of the script and are copied into each report.

Each asset also gets a `geometry_fingerprint` that ignores vertex order and position. Tool L uses it to find repeated meshes.

## Limits

- Files only. Import, collision behaviour, Nanite, materials and performance in Unreal are untested.
- Open shells (stones without undersides) cannot be proven right side out. `open_shells` only lists ones worth a look.
- It does not detect parts passing through each other, UV overlaps, or whether an asset looks right.
- A seam check needs `snap.tiles_along` and `snap.module_m` in the manifest. Seams between two different assets are not checked.

## Tests

`python test_orra_validate.py` rebuilds `fixtures/` (synthetic meshes, not Bellmouth assets) and checks that each deliberately broken file is caught by the right check, that the clean ones raise nothing, and that no input changed. The last real output is in `examples/test_output.txt`.
