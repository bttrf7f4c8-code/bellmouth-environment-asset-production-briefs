## Pictures
`previews/<name>.png` shows each mesh alone, close by: **from this distance the enlarged leaves are plain to see, that is expected.** `previews/_compare_<plant>.png` shows level 0, 1 and 2 side by side: above close by, below at the distance where the lighter level takes over.

## Tests

All tests ran on the finished files in Blender and Python. **Nothing has been opened in Unreal.**

* **Vertex colours:** wetness, moss, grime and random value of all 82 meshes agree with level 0 (`tools/leaf_lod/check_levels.py`, result in `validation/levels_report.json`). This test did not exist for the first edition, which is why its fault went out.
* **Files:** every FBX was imported again into an empty scene: 82 files, no failure, 17 with a notice. The notices: on 14 meshes 1 to 3 % of the leaf corners carry a normal that points away from their face; that is the soft leaf shading taken over from level 0. On `0166_OrchardTree_LOD1` 0.6 % of the triangles have no UV area. The earth under `1207_ChardRow` has finer texture than usual, as at level 0.
* **Material slots:** each level has the slots of level 0 in the same order, and none of them is empty.
* **Direction of the faces:** 82 of 82 as meant. A first version had twigs that ended as flat strips, seen from one side only; now every branch stays a tube.
* **Looking in from outside:** 49 of 82 closed. On the other 33 (7 of them LOD 1) you can look into open ends of branches: 0.3 to 5.4 % of the view rays, the most on `0662_SlimYoungOak_LOD2`. At the distances of the table they are a few pixels.
* **Faces in the same plane:** one mesh has leaves that lie on each other: 12 cm2 on `1170_SplitWillow_LeafRoom_LOD1`, 5 to 6 m up.
* **Compared with level 0** at the distance where the level takes over: area covered 0.99 to 1.02 of level 0 at both levels; outlines overlap by 0.65 to 0.95 (LOD 1) and 0.60 to 0.93 (LOD 2); mean colour differs by at most 5.1 and 11.5 of 255, the most on the two lavenders.
* **`attach_lods.py`:** 16 of 16 tests passed against a stand-in for the editor functions (dry run, staging folder only, refuses without a project name, stops when the engine lacks a function). It has never run in Unreal.

## Known weak points

* From close by LOD 2 looks coarse: big leaves, bare twigs. It is made for the distance in the table.
* From below and close by you can look into open branch ends at LOD 2.
* The white flowers of the meadows become sparse at LOD 2, and the reeds lose most of their thin stalks.
* The two hedges have dark boards inside that keep the light out. They stay in every level; from close by they show between the thinned leaves.
* The change from one level to the next is a jump. Dithered LOD transition in the material softens it.
* Leaves that stay are bigger, so their shadows on the ground have fewer and larger spots of light.
* Nobody has measured the gain in the engine. Section 4 is arithmetic on the placed pieces.
* The other 76 trees are in Batch_083. About 125 low plants of the library have no lighter versions; `tools/leaf_lod` can make them in the same way.

## Rebuild
`python calibrate.py` measures the growth again (about half an hour, result `lod_table.json`), `python generator.py --skip-textures --previews` rebuilds the meshes, `python make_plan.py` and `python layout_saving.py` write the tables. All of it needs the whole repository.
