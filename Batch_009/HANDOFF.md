# Handoff: Orra / Bellmouth, Batch_009 (farms, gardens, lamps, street furniture)

**What this is.** 40 original asset families, catalog rows ORRA-0201 to 0220 and ORRA-0261 to 0280, plus five companion meshes (water surface, gate leaf, single hay bale, empty clothesline, bell).

**What you are asked to do.** Import into a sandbox project, not the live Orra project.
1. Import `ORRA-0268_PublicTimberBench`, `ORRA-0261_WroughtStreetLamp` and `ORRA-0216_SeedlingGreenhouse` first. Check scale, the front direction (-Y in Blender, +Y in Unreal) and glass.
2. Put a point light on the `light` point of one lamp and set its colour next to the low amber sun. Copy that setting to all lamps.
3. Place twenty `ORRA-0205_MatureGrainRow` end to end and side by side and measure frame time.
4. Turn +X of plants, trellis and greenhouse towards the fixed sun.
5. Hang `ORRA-0280_ShiftBell` and `ORRA-0215_FieldGateLeaf` on their connection points (see `manifest.json`).

**Checked.** Every FBX was re-imported into an empty Blender scene and measured, the direction of all surfaces was tested, and rays from player eye height found no surface seen from behind.
See `validation/`.

**Not checked.** Anything in Unreal. Weak points are listed at the end of `README.md`.
