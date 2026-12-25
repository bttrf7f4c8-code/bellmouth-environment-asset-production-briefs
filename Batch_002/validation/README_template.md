# Batch_002 - Terrain and geological formations

Catalog rows **ORRA-0121 to ORRA-0140** (variant V1, `P1_Map_Core`): 20 primary assets plus 5 companion stones that share the ID of their kit
and are **not** counted as extra rows. {{COUNT}} meshes carry status `validated` in `manifest.json`.

Staging only. Nothing here touches the live Orra project, and nothing has been opened in Unreal yet.

## How the pieces fit together

* z = 0 is ground level. Free-standing rock goes 0.3 to 0.5 m below it, so it can be pushed into a landscape without a visible gap.
* **Cliff line:** `0121_SandstoneCliff` repeats every 8 m along +X. `0128_CliffCaveMouth` has the same front profile at both ends and replaces any one cliff module.
  Its shell runs 2.6 m deeper into the hill than the plain cliff.
* **Terraces:** `0130_HillsideTerrace` repeats every 8 m along +X and stacks uphill at (0, 4, 2). `0139_TerraceEndTransition` closes its x = 8 end into a plain slope. For the other end, scale X by -1.
* **Shore, from the sea inland:** `0137_TidalRockShelf` (landward edge z = 0) or `0133_ShingleBank`, then cliff `0121`.
* **River:** `0126_RiverbankBluff` repeats every 6 m. `0134_SiltBankRoots` is a one-off that dies out at both ends.
* **Ground:** `0135_CrackedClayTile` tiles on all four sides without rotation. `0131`, `0133` and `0136` meet the ground at z = 0; `0136` needs a hole or a 0.35 m dip in the landscape.
* Repeats of one module are recognisable. Break up long runs with the free-standing pieces (`0122`, `0123`, `0125`, `0127`, `0129`) and foliage.
* Turf is ground texture only. Grass blades, ferns and trees come from the foliage batches.

## Assets

{{ASSETS}}

### Notes per asset

{{NOTES}}

## Measured, not estimated

Cave corridor of `0128` (1.8 m wide, 2.2 m high, from in front of the mouth to y = 4.0): {{CORRIDOR}}.
Headroom in metres, floor to roof: `0127` {{HEAD127}}; `0129` {{HEAD129}}.

Seams, measured on the exported FBX. For cliff to cave only the front 2.6 m is compared, because the cave shell is deeper.

{{SEAMS}}

Slopes. "Mean plane" is what a character walks on when the hulls are used; "local" describes single triangles of the render mesh, stones and tussocks included.

{{SLOPES}}

## Materials

{{MATERIALS}}

Seven maps are new in this batch (CliffStrata, BasaltRock, WetSilt, CoastalShingle, GrassSoil, ClayCrust, DistantRidge). The others are copies of the shared set from Batch_001.

### Unreal recipe

1. One master material: BC (sRGB on), N (DirectX, Normalmap compression, sRGB off), ORM (Masks, sRGB off; R = AO, G = roughness, B = metallic).
2. Vertex colour `Col`: R = wetness (darken base colour to about 55 %, roughness towards 0.15 to 0.25), G = moss/organic (blend `M_BM_Moss`, tile 1 m, break the edge with noise),
   B = grime/cavity (multiply base colour, at most 50 %), A = random per piece (shift brightness by about +/- 8 %).
3. `M_BM_CliffStrata`: V follows world height, one cycle = 4 m, and the mesh was carved from the same bed table. Do not rotate this UV and do not switch it to triplanar,
   or the painted beds will no longer sit on the ledges. Keep modules at the same z, or offset them by 4 m.
4. `M_BM_DistantRidge`: 64 m tile for the backdrop only. Let fog do most of the work.
5. Borders between materials are smooth curves but still hard edges. If they show, add a small noise blend or runtime virtual texturing at the ground contact.
6. Nanite on for everything except `0140`. No lightmap UVs are included: the assets are meant for Lumen.

## What was checked

* Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M (`validation/validation_report.md`): names, scale, bounds, UVs, normals, winding, collision hulls, module seams.
* `validation/site_checks.py` measured the seams between different modules, the cave corridor, headroom and slopes on the same FBX files (`validation/site_checks.json`).
* Previews were looked at one by one, next to a 1.75 m figure, and close up for most assets. They are Blender renders with a preview shader, not engine captures.

## Not verified

* Import, Nanite build, collision behaviour, navigation and look in Unreal Engine.
* Frame cost. Triangle counts are the only performance figure here.
* The slopes against your character settings. Unreal's default walkable limit is about 45 degrees.

## Known weak points

* Free module ends (`0121`, `0126`, `0128`, `0130`, `0137`, `0138`, `0139`): the flat end sheet sits about 3.5 cm behind the face so that it cannot poke through at a join.
  On an uncovered end this shows as a thin slit, clearest on `0126`. Cover free ends with a rock, soil or foliage.
* `0127` still reads a little like a pedestal rock from some angles. Sink or bury the rear against a slope.
* `0124` stones are plain angular blocks: fine as scatter, too simple for a hero shot.
* `0125` is a fan that needs a cliff behind it; seen from the back it is an open slope edge.
* `0136` shows its soil block when placed on top of the ground instead of in it.
* `0140` is a backdrop: up close it is a coarse, flat-textured mesh.
* Rounded stones have no undersides, which saves triangles. Do not turn them over.

## Rebuild

    python generator.py --previews
    python ../tools/M_fbx_validator/orra_validate.py .
    python validation/site_checks.py
    python validation/finalize.py

Needs the `bpy` 5.2.6 module. Seeds are fixed. `--only 121,128` rebuilds single assets, `--skip-textures` keeps the existing maps.
