# Batch_002 - Terrain and geological formations

Catalog rows **ORRA-0121 to ORRA-0140** (variant V1, `P1_Map_Core`): 20 primary assets plus 5 companion stones that share the ID of their kit
and are **not** counted as extra rows. 25 of 25 meshes carry status `validated` in `manifest.json`.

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

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | FBX MB | Validator | Pivot |
|---|---|---|---|---|---|---|---|---|
| ORRA-0121_SandstoneCliff | primary | 8 x 4.11 x 6.46 | 8x0x0 along x | 160,582 | 48 | 7.7 | PASS | start of the run (x = 0), z = 0 at the foot; cliff line at about y = 0.3, rock runs back to y = 3 and 0.4 m below grade |
| ORRA-0122_BasaltOutcrop | primary | 6.13 x 4.75 x 3.36 | one-off | 57,397 | 8 | 2.5 | PASS | base centre at ground, columns buried 0.4 m |
| ORRA-0123_LimestoneBoulder | primary | 1.8 x 1.38 x 1.27 | one-off | 35,392 | 1 | 1.7 | PASS | base centre at ground, buried 0.34 m |
| ORRA-0124_AngularRockCluster | primary | 1.76 x 1.44 x 0.57 | one-off | 19,804 | 5 | 0.9 | PASS | cluster centre at ground, stones sunk about a fifth |
| ORRA-0124_AngularRock_A | companion | 0.5 x 0.6 x 0.45 | one-off | 3,656 | 1 | 0.2 | PASS | base centre at ground, sunk about a sixth |
| ORRA-0124_AngularRock_B | companion | 0.38 x 0.46 x 0.37 | one-off | 2,344 | 1 | 0.1 | PASS | base centre at ground, sunk about a sixth |
| ORRA-0124_AngularRock_C | companion | 0.48 x 0.39 x 0.15 | one-off | 2,182 | 1 | 0.1 | PASS | base centre at ground, sunk about a sixth |
| ORRA-0125_TalusSlope | primary | 7.58 x 5.04 x 3.24 | one-off | 125,557 | 40 | 5.7 | PASS | centre of the toe line at ground (x = 0, y = 0), slope climbs towards +Y to about z = 2.7 at y = 4.4 |
| ORRA-0125_TalusBlock_A | companion | 1.45 x 1.48 x 1 | one-off | 4,958 | 1 | 0.2 | PASS | base centre at ground, sunk about a sixth |
| ORRA-0125_TalusBlock_B | companion | 1.27 x 1.49 x 0.45 | one-off | 4,036 | 1 | 0.2 | PASS | base centre at ground, sunk about a sixth |
| ORRA-0126_RiverbankBluff | primary | 6 x 4 x 2.84 | 6x0x0 along x | 107,104 | 9 | 4.6 | PASS | start of the run (x = 0), z = 0 at the bank foot, face near y = 0.6, bank top z = 2.4 from about y = 1 to 2.6; silt toe reaches y = -1.4 at z = -0.3 |
| ORRA-0127_OverhangingLedge | primary | 5.93 x 5.1 x 3.91 | one-off | 170,156 | 3 | 8.1 | PASS | base centre of the pedestal at ground (slab projects towards -Y), buried 0.36 m |
| ORRA-0128_CliffCaveMouth | primary | 8 x 6.64 x 6.46 | 8x0x0 along x | 219,624 | 19 | 10.2 | PASS | start of the run (x = 0), z = 0 at the foot; same line and end profiles as ORRA-0121, chamber runs back to about y = 4.8, shell to y = 5.6 |
| ORRA-0129_RockShelter | primary | 7.92 x 5.27 x 3.96 | one-off | 162,124 | 7 | 7.8 | PASS | centre of the brow line (x = 0, y = 0) at ground, rock extends to +Y, buried 0.36 m |
| ORRA-0130_HillsideTerrace | primary | 8 x 4.17 x 2.42 | 8x0x0 along x | 86,780 | 4 | 3.9 | PASS | start of the run at the lower grade (x = 0, y = 0, z = 0); climbs 2 m over 4 m towards +Y |
| ORRA-0131_GrassyMound | primary | 6 x 5 x 1.16 | one-off | 38,698 | 16 | 1.4 | PASS | centre at ground; all four edges of the 6 x 5 m footprint lie at z = 0 with a 0.3 m skirt |
| ORRA-0132_BedrockPavement | primary | 5.4 x 3.78 x 0.77 | one-off | 154,428 | 3 | 7.6 | PASS | centre at ground, about 0.35 m proud, skirt buried 0.3 m |
| ORRA-0133_ShingleBank | primary | 8 x 4 x 1.28 | 8x0x0 along x | 162,562 | 12 | 6.7 | WARN | start of the run at the seaward toe (x = 0, y = 0, z = 0); landward toe at y = 4, z = 0; crest 0.75 m near y = 2.5 |
| ORRA-0134_SiltBankRoots | primary | 6.48 x 2.78 x 1.94 | one-off | 77,900 | 4 | 3.4 | PASS | centre of the bank lip at the foot (x = 0, y = 0, z = 0), bank body to +Y, buried 0.36 m |
| ORRA-0135_CrackedClayTile | primary | 4 x 4 x 0.21 | 4x4x0 along x+y | 101,748 | 1 | 4.0 | PASS | centre of the 4 x 4 m tile, z = 0 at the mean plate surface |
| ORRA-0136_DampDepression | primary | 4 x 4 x 0.48 | one-off | 44,092 | 9 | 1.8 | PASS | centre of the 4 x 4 m footprint; all edges at z = 0, hollow 0.3 m deep |
| ORRA-0137_TidalRockShelf | primary | 8 x 5.04 x 1.34 | 8x0x0 along x | 86,642 | 18 | 4.0 | PASS | start of the run at the seaward edge (x = 0, y = 0); z = 0 at the landward edge y = 5, lowest bench about z = -1.0 |
| ORRA-0138_GullyWall | primary | 6 x 4.79 x 3.83 | one-off | 93,627 | 20 | 4.4 | PASS | low end of the wall (x = 0), z = 0 at the gully floor; face leans back from y = 0.3, land behind to y = 4 |
| ORRA-0139_TerraceEndTransition | primary | 4 x 4.12 x 2.42 | one-off | 45,859 | 18 | 2.2 | PASS | terrace side at the lower grade (x = 0, y = 0, z = 0) |
| ORRA-0140_FarCoastalRidge | primary | 400 x 87.17 x 50.04 | one-off | 10,096 | 0 | 0.5 | PASS | centre of the ridge at the waterline (z = 0); seaward cliffs face -Y |

### Notes per asset

* **ORRA-0121_SandstoneCliff**: End profiles match ORRA-0128 and itself, so runs can mix both. Meets terrain at z = 6 along y = 3. Not walkable except the top (about 0-5 deg).
* **ORRA-0122_BasaltOutcrop**: Columnar outcrop with drum joints; stepped tops 0.3 m apart are climbable from -Y. Real joints stay as 1-2 cm gaps.
* **ORRA-0123_LimestoneBoulder**: Wind polish and hollows face -Y and +X; turn that side to the prevailing sea wind.
* **ORRA-0124_AngularRockCluster**: Fresh angular debris: use at cliff feet and beside paths. Companions A-C are single stones for hand placement.
* **ORRA-0125_TalusSlope**: 33 deg angle of repose, coarse at the toe and fine at the top. Too steep and loose to be a route: treat as blocking or slow.
* **ORRA-0126_RiverbankBluff**: Set the river surface at about z = -0.15. Foot strip about 11 deg; the top is flat. The undercut edge should not carry gameplay weight closer than 0.4 m.
* **ORRA-0127_OverhangingLedge**: Slab projects about 1.4 m beyond its support; measured headroom 1.5 m at the lowest, about 1.85 m typically: a crouch shelter, not a doorway. Slab top about 4 deg.
* **ORRA-0128_CliffCaveMouth**: Dead-end chamber, floor about 1.5 deg on average. Corridor kept clear and measured: 1.8 m wide x 2.2 m high from the mouth to y = 4.0 (validation/site_checks.json).
* **ORRA-0129_RockShelter**: Open-fronted hollow about 5 m wide and 1.7 m deep, headroom about 1.9 m at the brow, sinking towards the back and the ends. Floor nearly flat.
* **ORRA-0130_HillsideTerrace**: Two 1.0 m risers (blocking), treads about 3 deg. Stack the next flight at (0, 4, 2). End profiles match ORRA-0139.
* **ORRA-0131_GrassyMound**: Flanks 15-30 deg with small sheep-track steps that are locally steeper; the hulls are smooth. Grass blades are not modelled: scatter the ground-cover batch over the green channel.
* **ORRA-0132_BedrockPavement**: Walkable, 2-4 deg overall. Grikes are 5-17 cm wide: collision is flat over them on purpose so feet do not catch.
* **ORRA-0133_ShingleBank**: Stones coarsen from the swash line to the storm crest; two beach cusps per module. Mean slope about 13 deg seaward, 21 deg landward; single stones are steeper, so walk on the hulls (complex collision would be bumpy).
* **ORRA-0134_SiltBankRoots**: Roots spread from (0.15, 0.85, 1.4): put a tree from the foliage batch there. Ends die into the ground, so it drops into any bank line.
* **ORRA-0135_CrackedClayTile**: Tiles with itself on all four sides without rotation. Plate rims curl up to about 4 cm; damp plates (vertex R) lie flatter. Flat to walk on.
* **ORRA-0136_DampDepression**: Cut a hole in the landscape or lower it by 0.35 m under the footprint. For standing water put a puddle plane at z = -0.22. Sides about 20 deg, locally up to 40.
* **ORRA-0137_TidalRockShelf**: Four benches with 0.3 m risers (climbable), treads about 5 deg. Mean water around z = -0.75; potholes hold no water plane, use ORRA-0147/0151 for that.
* **ORRA-0138_GullyWall**: Wall height grows from 1.05 m to 3.4 m along +X. Face 55-63 deg (blocking), rim path along the top rises at about 23 deg. Mirror in X for the opposite gully side.
* **ORRA-0139_TerraceEndTransition**: Right-hand end: x = 0 mates with the x = 8 end of ORRA-0130, x = 4 is a plain 26.6 deg slope (z = y/2). For the left-hand end scale X by -1 in Unreal. The slope side measures 26.5 deg.
* **ORRA-0140_FarCoastalRidge**: Backdrop only: keep it at least 600 m from the player. The 64 m texture tile is deliberate (16 px/m).

## Measured, not estimated

Cave corridor of `0128` (1.8 m wide, 2.2 m high, from in front of the mouth to y = 4.0): 0 render and 0 collision hits.
Headroom in metres, floor to roof: `0127` median 1.85, 10 % below 1.56, lowest 1.46; `0129` median 1.92, 10 % below 1.28, lowest 0.33.

Seams, measured on the exported FBX. For cliff to cave only the front 2.6 m is compared, because the cave shell is deeper.

| Seam | Result | Largest gap (mm) | Points over 1 mm |
|---|---|---|---|
| 0121 to 0121 | ok | 0.01 | 0.0% |
| 0121 to 0128 | ok | 0.01 | 0.0% |
| 0128 to 0121 | ok | 0.01 | 0.0% |
| 0128 to 0128 | ok | 0.01 | 0.0% |
| 0126 to 0126 | ok | 0.0 | 0.0% |
| 0130 to 0130 | ok | 0.01 | 0.0% |
| 0130 to 0139 | ok | 0.01 | 0.0% |
| 0133 to 0133 | ok | 1.71 | 0.2% |
| 0137 to 0137 | ok | 0.01 | 0.0% |

Slopes. "Mean plane" is what a character walks on when the hulls are used; "local" describes single triangles of the render mesh, stones and tussocks included.

| Surface | Mean plane | Local median | Local 90% |
|---|---|---|---|
| ORRA-0126 foot | 10.9 deg | 11.8 deg | 39.5 deg |
| ORRA-0127 top | 3.9 deg | 6.8 deg | 16.4 deg |
| ORRA-0130 lower tread | 3.4 deg | 5.2 deg | 10.4 deg |
| ORRA-0131 mound | 0.1 deg | 24.5 deg | 45.5 deg |
| ORRA-0132 top | 2.8 deg | 12.2 deg | 33.2 deg |
| ORRA-0133 seaward | 13.4 deg | 22.4 deg | 53.9 deg |
| ORRA-0133 landward | 21.1 deg | 35.2 deg | 59.0 deg |
| ORRA-0136 sides | 0.2 deg | 21.8 deg | 38.8 deg |
| ORRA-0137 treads | 4.8 deg | 6.8 deg | 27.9 deg |
| ORRA-0138 rim | 23.4 deg | 25.8 deg | 34.3 deg |
| ORRA-0139 slope side | 26.5 deg | 26.8 deg | 31.2 deg |
| ORRA-0125 slope | 23.6 deg | 34.2 deg | 53.8 deg |
| ORRA-0128 floor | 1.4 deg | 6.4 deg | 12.2 deg |

## Materials

| Material | Tile (m) | Texture (px) |
|---|---|---|
| M_BM_BasaltRock | 2 | 2048 |
| M_BM_ClayCrust | 2 | 1024 |
| M_BM_CliffStrata | 4 | 2048 |
| M_BM_CoastalShingle | 2 | 2048 |
| M_BM_DistantRidge | 64 | 1024 |
| M_BM_EarthPacked | 2 | 2048 |
| M_BM_GrassSoil | 2 | 2048 |
| M_BM_GravelCompacted | 2 | 2048 |
| M_BM_LimestoneWeathered | 2 | 2048 |
| M_BM_TimberWeathered | 2 | 2048 |
| M_BM_WetSilt | 2 | 1024 |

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

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0135_CrackedClayTile`: the clay plates now have sides that reach into the ground and a closed underside; before, one could look through the cracks at the inside of the plates. The surface you walk on is the same. Origin, size, connection points, collision and material names are unchanged.
* Collision of `0121_SandstoneCliff`, `0125_TalusSlope`, `0131_GrassyMound`, `0133_ShingleBank`, `0137_TidalRockShelf`, `0138_GullyWall` and `0139_TerraceEndTransition`: the hulls are now fitted to the finished surface (12 to 48 convex hulls per piece). Where a person can stand, 81 to 97 % of the area now holds the feet within 10 cm of what you see; before it was 32 to 76 %. The visible meshes are unchanged.
* `0122_BasaltOutcrop`, `0127_OverhangingLedge`, `0128_CliffCaveMouth` and `0129_RockShelter` keep their old, coarser collision: hulls that fit the top better would have closed parts of the walking area at the foot of the rock.
* `0121_SandstoneCliff`, `0127_OverhangingLedge`, `0128_CliffCaveMouth` and `0129_RockShelter`: the surface of the rock no longer folds through itself at the undersides, the back and the module ends, so there are no holes to look through from inside; the shape changes by less than you can see from the path. Origin, connection points, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: the two strata blocks on the step of `0139_TerraceEndTransition` lie on the ledge (they hung 13 and 16 cm above it). Its collision hulls were taken from the new surface; their number stays at 18. Origin, module size, connection points and material names are unchanged.
