# Handoff: Orra / Bellmouth, Batch_047 (doors and windows, courtyard, coast and repaired)

**What this is.** 60 original asset families: catalog rows ORRA-1541 to 1560 (V4, sheltered courtyard), ORRA-2041 to 2060 (V5, coast-facing) and ORRA-2541 to 2560 (V6, repaired legacy): doors, cellar
hatches, door frames, windows, shutters, blinds, planters, roof glass, grilles and transoms. Leaves, sashes, flaps, shutters, boards and props are separate meshes with the pivot on the hinge or slide line.
V1 of the same subjects is in Batch_008, V2 and V3 in Batch_022.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the opening table in `README.md`.
1. Put `ORRA-1541_CourtDoor_Frame` into a bare doorway of 1.16 x 2.24 m and hang both half leaves on their points. Check scale, the front direction (-Y in Blender, +Y in Unreal) and that the upper leaf opens
   alone while the lower one stays shut.
2. Put `ORRA-2042_SeaGateDoors_Frame` into an opening of 2.30 x 2.80 m. Set the three flood boards, take them out again, then open both leaves to 108 degrees.
3. Put `ORRA-1546_NichePortal` into a wall gap of 1.96 x 2.58 m and hang a door of 1.16 x 2.24 m (ORRA-0041, 1541 or 2541) on its `door` point.
4. Set up `ORRA-1549_FoldingShopWindow_Frame` with two linked turns: the second leaf hangs on the first. Check that the player can walk through when it is open.
5. Place `ORRA-2056_CopperLouver_Frame` with six blades and turn all of them together from 0 to -75 degrees.
6. Set the paving hatches 1544, 2044 and 2544 into holes of the sizes in the table and walk around and over them. 2044 has a rim of 0.34 m.
7. Walk through `ORRA-2046_SaltWornPortal` with the flood board in place (0.26 m high): is the step height of the player enough?
8. Set up the clear glass of 1545, 1549, 1558, 2053, 2058 and 2558 with Nanite off.
9. Compare with `previews/_assembly_*.png`: court, courtgate, trellis, seafront, boathouse, quaygate, oldhouse, oldyard, oldshop, roofs.

**Checked.** Every FBX was re-imported into an empty Blender scene and measured. Surfaces face outwards. Frames were set into wall openings of the named size; every leaf, sash, flap and shutter was moved
through its range against its frame or the wall. See `validation/` and the end of `README.md`.

**Not checked.** Anything in Unreal: Nanite, collision, moving parts, glass, light and frame cost.
