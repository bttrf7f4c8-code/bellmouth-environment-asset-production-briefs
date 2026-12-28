## Pictures
`previews/<name>.png` shows each mesh alone, close by: **from this distance the enlarged leaves are plain to see, that is expected.** `previews/_compare_<plant>.png` shows level 0, 1 and 2 side by side: above close by, below at the distance where the lighter level takes over.

## Tests

All tests ran on the finished files in Blender and Python. **Nothing has been opened in Unreal.**

* **Files:** every FBX was imported again into an empty scene: 152 files, no failure, 41 with a notice. On 34 meshes 1.0 to 5.5 % of the leaf corners carry a normal that points away from their face; that is the soft leaf shading taken over from level 0. On 5 meshes 0.5 to 2.9 % of the triangles have no UV area. `0166_FigTree` has a fruit skin 2.6 times as fine as usual, as at level 0. `0175_PlaneBough_LOD1` has two triangles without area.
* **Material slots:** each level has the slots of level 0 in the same order, and none of them is empty.
* **Colours, outline and stones, read from the FBX files** (`tools/leaf_lod/check_levels.py`): moss, damp and grime agree with level 0 to within 0.06 of 1, no level reaches more than 4 % (or 12 cm) further in or out than level 0, and no stone of level 0 is missing: 152 of 152. This test was written during this batch, because the first build had the vertex colours far too weak and had lost small stones and root flares at LOD 2. Both were repaired before publishing, and all 152 meshes were built anew.
* **Direction of the faces:** 152 of 152 as meant. One mesh (`2662_StagheadOak_LOD2`) had failed: a stub of three loose triangles showed its back; it was taken out.
* **Looking in from outside:** 76 of 152 closed. On the other 76 (23 of them LOD 1) you can look into open ends of branches: 0.3 to 7.3 % of the view rays, the most on `1163_OpenGrownOak_LOD2`. The roots `1177`, `1677` and `2677` show the same number as at level 0. On `1678_RibbedStump` (7.1 %) most of it is a false alarm, because the check does not see the cut top; what is real there is a gap of about 3 cm between the cut top and the rim of the trunk.
* **Faces in the same plane:** three meshes have leaves that lie on each other, 4 to 9 cm2 (`0165` LOD 1, `1670` LOD 2, `2164` LOD 1).
* **Compared with level 0** at the distance where the level takes over: area covered 0.99 to 1.02 of level 0 (LOD 1) and 0.95 to 1.02 (LOD 2); outlines overlap by 0.69 to 1.00 and 0.59 to 0.98; mean colour differs by at most 4.1 and 9.4 of 255, the most on `0670_UprightWillow` and `2175_DroopingFruitBough`.
* **`attach_lods.py`:** 16 of 16 tests passed against a stand-in for the editor functions (dry run, staging folder only, refuses without a project name, stops when the engine lacks a function). It has never run in Unreal.

## Known weak points

* From close by LOD 2 looks coarse: big leaves, bare twigs. It is made for the distance in the table.
* From below and close by you can look into open branch ends at LOD 2.
* `0680_LowGardenHedge` has dark boards inside that keep the light out. They stay in every level; from close by they show between the thinned leaves.
* `2672_HalfBrownConifer` changes colour at LOD 2: the dead half is pale grey at level 0 and 1 and brown at LOD 2, because the fine dead twigs are gone and the brown needles stay. At 18 m you can still see it.
* The change from one level to the next is a jump. Dithered LOD transition in the material softens it.
* Leaves that stay are bigger, so their shadows on the ground have fewer and larger spots of light.
* Nobody has measured the gain in the engine. Section 4 is arithmetic on the placed pieces.
* The bushes and ground covers of the library (about 125 plants, most below 20,000 triangles) have no lighter versions yet; `tools/leaf_lod` can make them in the same way.

## Rebuild
`python calibrate.py` measures the growth again (about twenty minutes, result `lod_table.json`), `python generator.py --skip-textures --previews` rebuilds the meshes, `python make_plan.py` writes the tables. All of it needs the whole repository.
