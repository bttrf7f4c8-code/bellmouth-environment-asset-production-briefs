# Handoff: Orra / Bellmouth, Batch_051 (water and shore: high water, low water, overgrown)

**What this is.** 60 original water pieces, catalog rows ORRA-1641 to 1660, 2141 to 2160 and 2641 to 2660. They show the pieces of Batch_003 in three other states and use the same water materials.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. `WATER_IN_UNREAL.md` has the settings.
1. Build the water material of `WATER_IN_UNREAL.md` first; without it the water meshes are plain grey sheets.
2. Import `ORRA-0141` (Batch_003), `1641`, `2141` and `2641` and join them on `downstream` in this order: 0141, 2141, 0141, 1641, 0141, 2641. Check that banks and stones run through without a step. Use the two `StepDownSheet` meshes where the water level changes.
3. Do the same with the canal: `ORRA-0157`, `1657`, `2157`, `2657`.
4. Put `ORRA-1658`, `2158` and `2658` side by side and compare the three falls.
5. Walk over the crossings `ORRA-1654`, `2154` and `2654`, over the planks of `1650` and down the steps of `2145`.
6. Measure frame time with Nanite on for the pieces named under "Heavy pieces" in `README.md`.

**Checked.** Every FBX was re-imported into an empty Blender scene and measured; surfaces, joints and walking routes were tested there. See `validation/` and the test section of `README.md`.

**Not checked.** Anything in Unreal: the water materials, Nanite, landscape cut-outs, collision against the real player capsule. Weak points are listed at the end of `README.md`.
