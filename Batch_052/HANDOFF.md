# Handoff: Orra / Bellmouth, Batch_052 (trees: wind, water's edge, damage)

**What this is.** 60 original plants, catalog rows ORRA-1661 to 1680, 2161 to 2180 and 2661 to 2680. They extend Batch_007 and Batch_030 and use the same bark, leaf atlas and wind data.

**What you are asked to do.** Import into a sandbox project, not the live Orra project.
1. Use the foliage master material of Batch_007 (`UNREAL_IMPORT.md`, section 4b). Without it the leaves look flat and one-sided.
2. Import `ORRA-1661`, `ORRA-2161` and `ORRA-2663` first. Check scale (figure 1.75 m), leaf shading from both sides, wind.
3. Find the direction of the fixed sun and turn local +X of all wind trees (`1661` to `1679`) to it. Remember that a yaw in Unreal has the opposite sign of the Blender angle in the notes.
4. Put `ORRA-2161` on a straight bank: bank edge under the pivot line (y = 0), water on the Blender -Y side, which is +Y in Unreal.
5. Place `ORRA-2162` once and measure frame time with Nanite and Preserve Area on.

**Checked.** Every FBX was re-imported into an empty Blender scene and measured; the direction of all solid surfaces was tested. See `validation/`.

**Not checked.** Anything in Unreal: Nanite cost of loose leaves, wind, translucency, collision. Weak points are listed at the end of `README.md`.
