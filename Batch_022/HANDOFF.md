# Handoff: Orra / Bellmouth, Batch_022 (doors and windows, compact and wide)

**What this is.** 40 original asset families: catalog rows ORRA-0541 to ORRA-0560 (V2, for narrow openings) and ORRA-1041 to ORRA-1060 (V3, for wide openings): doors, cellar hatches, door frames, windows,
shutters, blinds, planters, roof glass, grilles and transoms. Leaves, sashes, flaps, shutters and stays are separate meshes with the pivot on the hinge or slide line. The V1 pieces of the same subjects are
ORRA-0041 to ORRA-0060 in Batch_008.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the opening table in `README.md`.
1. Put `ORRA-0541_PivotDoor_Stops` into a doorway of 1.12 x 2.20 m and hang `ORRA-0541_PivotDoor_Leaf` on its `hinge` point. Check scale, the front direction (-Y in Blender, +Y in Unreal) and that the leaf
   turns into the house.
2. Do the same with `ORRA-1042_CartDoor_Frame`: two leaves on the frame, the wicket on the right leaf. The wicket must move with the leaf.
3. Put `ORRA-0553_BoxSashWindow_Frame` into an opening of 0.90 x 1.10 m, add both sashes, then hang the folding shutters 0554 on four `ORRA-0554_FoldShutter_WallPin`. Pin heights are in `README.md`.
4. Place `ORRA-0556_FinBlind_Frame` with nine `ORRA-0556_FinBlind_Fin` on the points `fin_1` to `fin_9` and turn all fins from 8 to 80 degrees.
5. Set the paving hatch 0544 into a hole of 1.22 x 1.22 m and walk over it. Open it and set the prop.
6. Lay `ORRA-0558_RoofLight_Kerb` on the clay roof of Batch_008 at the pitch of the roof.
7. Put `ORRA-1046_SeatPortal` into an opening of 2.50 x 2.95 m and a door frame ORRA-0041 or ORRA-0541 on its `door` point.
8. Set up the clear glass of 0549, 0558, 1049 and 1058 with Nanite off.
9. Compare with `previews/_assembly_*.png`: lane, square, shops, yard, hall, porch, roofs, glasshouse.

**Checked.** Every FBX was re-imported into an empty Blender scene and measured. Surfaces face outwards. Frames were set into wall openings of the named size; every leaf, sash, flap and shutter was moved
through its range against its frame or the wall. See `validation/` and the end of `README.md`.

**Not checked.** Anything in Unreal: Nanite, collision, moving parts, glass, light and frame cost.
