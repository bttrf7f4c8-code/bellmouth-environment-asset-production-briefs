# Handoff: Orra / Bellmouth, Batch_008 (roofs, galleries, doors and windows)

**What this is.** 40 original asset families, catalog rows ORRA-0021 to ORRA-0060: six roofs and their fittings, balconies, a gallery, two outside stairs, and the doors and
windows for the walls of Batch_005. Door leaves, sashes, shutters and roof ends are separate meshes.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the interface table in `README.md`.
1. Put `ORRA-0041_PlankDoor_Frame` and `ORRA-0053_CasementWindow_Frame` into a Batch_005 wall. Check scale, gaps and the front direction (-Y in Blender, +Y in Unreal).
2. Hang the leaves on their `hinge` points and turn them. **They open outwards.** Report any contact.
3. Build a roof on `ORRA-0007_NarrowRowhouse`: `ClayGableRoof_AtticWall4x8` at z = 3.0, roof bay and two gable ends at z = 3.75. Walk up into the attic.
4. Walk up 0039 and 0040 and through a mirrored 0041 at the top.
5. Set the glass up as described in the README: opaque and dark for closed buildings, see-through only for 0049 and 0058.
6. Measure eight clay roof bays with Nanite on. One bay has 47,000 triangles.

**Checked.** Every FBX was re-imported into an empty Blender scene and measured. All surfaces face outwards, and rays from player eye height found no surface seen from behind.
Doors and windows were put into real wall openings and moved, roofs were closed and tested for light, stairs were walked. See `validation/` and the end of `README.md`.

**Not checked.** Anything in Unreal: Nanite, collision, moving doors, materials, light and frame cost.
