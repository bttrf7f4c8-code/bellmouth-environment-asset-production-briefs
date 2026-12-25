# Handoff: Orra / Bellmouth, Batch_007 (trees and ground cover)

**What this is.** 40 original plants, catalog rows ORRA-0161 to ORRA-0200, plus two loose sticks.

**What you are asked to do.** Import into a sandbox project, not the live Orra project.
1. Build the foliage master material from `UNREAL_IMPORT.md`, section 4b. Without it the leaves look flat and one-sided.
2. Import `ORRA-0181_CoastalGrass`, `ORRA-0185_WoodlandFern` and `ORRA-0161_WindShapedOak` first. Check scale, leaf shading from both sides, and wind.
3. Then place twenty `ORRA-0174_SunwardTree` and measure frame time with Nanite and Preserve Area on.
4. Turn local +X of every tree towards the fixed sun.

**Checked.** Every FBX was re-imported into an empty Blender scene and measured; surface direction of all solid parts was tested. See `validation/`.

**Not checked.** Anything in Unreal: Nanite cost of loose leaves, wind, translucency, collision. Weak points are listed at the end of `README.md`.
