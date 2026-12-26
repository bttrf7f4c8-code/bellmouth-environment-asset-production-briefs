# Handoff: Orra / Bellmouth, Batch_030 (trees, young and old forms)

**What this is.** 40 original plants, catalog rows ORRA-0661 to 0680 and ORRA-1161 to 1180. They extend Batch_007 and use the same bark, leaf atlas and wind data.

**What you are asked to do.** Import into a sandbox project, not the live Orra project.
1. Use the foliage master material of Batch_007 (`UNREAL_IMPORT.md`, section 4b). If it is not built yet, build it first: without it the leaves look flat and one-sided.
2. Import `ORRA-0663`, `ORRA-0667` and `ORRA-1161` first. Check scale (figure 1.75 m), leaf shading from both sides, wind.
3. Place `ORRA-1162` once and measure frame time with Nanite and Preserve Area on. Then ten young trees.
4. Turn local +X of `0661`, `0674`, `1161`, `1164` and `1174` towards the fixed sun.

**Checked.** Every FBX was re-imported into an empty Blender scene and measured; the direction of all solid surfaces was tested. See `validation/`.

**Not checked.** Anything in Unreal: Nanite cost of loose leaves, wind, translucency, collision. Weak points are listed at the end of `README.md`.
