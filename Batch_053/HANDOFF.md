# Handoff: Orra / Bellmouth, Batch_053 (understory: wet-shade, wind-swept and dormant forms)

**What this is.** 60 original plants and ground covers, catalog rows ORRA-1681 to 1700, 2181 to 2200 and 2681 to 2700. They complete the ground-cover family of Batch_007 and Batch_031 and use the same leaf atlas and wind data.

**What you are asked to do.** Import into a sandbox project, not the live Orra project.
1. Use the foliage master material of Batch_007 (`UNREAL_IMPORT.md`, section 4b). If it is not built yet, build it first: without it the leaves look flat and one-sided.
2. Import `ORRA-1685`, `ORRA-2181`, `ORRA-2197` and `ORRA-2683` first. Check scale (figure 1.75 m), leaf shading from both sides, wind, and that `2181` streams away from the sea wind.
3. Put `ORRA-1697`, `ORRA-2197` and `ORRA-2697` on a 6 cm rail at 0.95 m, three times in a row at 2 m distance, and look for a visible seam.
4. Place ten `ORRA-1695` and four `ORRA-2700` side by side and measure frame time with Nanite and Preserve Area on.

**Checked.** Every FBX was re-imported into an empty Blender scene and measured; the direction of all solid surfaces was tested. See `validation/`.

**Not checked.** Anything in Unreal: Nanite cost of loose leaves, wind, translucency, collision, the rolling hull of `2183`. Weak points are listed at the end of `README.md`.
