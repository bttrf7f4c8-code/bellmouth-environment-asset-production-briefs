# Handoff: Orra / Bellmouth, Batch_018 (shopfronts, facade details, construction kit)

**What this is.** 40 original asset families: catalog rows ORRA-0061 to ORRA-0080 (eight shop bays of 4 m, a serving hatch, a kiosk, a counter, a booth, two awnings, a sign bracket, stone
pilasters, a tile border, a number plaque, a show case, a night-shift lamp box) and ORRA-0221 to ORRA-0240 (a construction kit on a 2 m grid: floor, foundation, ramp, timber and stone walls, window,
door, gable, cut corner, eaves, ridge, stair, balcony, fence, yard wall, gate, work bay, store, lookout). Glass, doors, flaps, shutters and screens are separate meshes.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the interface table in `README.md`.
1. Put `ORRA-0061_SailMerchant_Front` and `ORRA-0062_ProvisionsStore_Front` side by side, 4 m apart, with `ORRA-0076_StonePilaster_Mid` on the joint. Check scale and the front direction (-Y in Blender,
   +Y in Unreal).
2. Add the `_Glass` meshes at the same origin. Set the glass up as see-through (Nanite off) and as opaque dark glass, and decide which look you want for open and shut shops.
3. Hang the doors on their `hinge` points and turn them outwards. The pair in 0062 stops at 75 degrees.
4. Put a storey of Batch_005 walls or a roof of Batch_008 on top at z = 3.00.
5. Open the flaps of `ORRA-0066_FishStall_Front` and set the stays. Wind the awning 0073 out: arms at 62 degrees, cloth visible, valance on the bar.
6. Walk into the porch of 0062 and onto the platform of 0067.
7. Build the small house of `previews/_assembly_kit_house.png` from the kit with a snap of 200 cm in plan. The order is in `README.md` under "Building with it". Look at the corners, the gable ends and
   the ridge.
8. Stack two `ORRA-0233_StairModule_2m` and walk up to a floor panel at 3.00 m. Try the ramp 0223 as well: check that your character goes up the slope.
9. Mirror a `ORRA-0229_GablePanel_2m` with scale X = -1 and check that light and collision are right.

**Checked.** Every FBX was re-imported into an empty Blender scene and measured. Surfaces face outwards, moving parts were turned through their range against the fixed parts, bays were joined with the
pilasters and with doors of Batch_008, three buildings were put together from the kit and tested as a whole. See `validation/` and the end of `README.md`.

**Not checked.** Anything in Unreal: Nanite, collision, moving parts, glass, light and frame cost.
