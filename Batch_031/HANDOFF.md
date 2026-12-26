# Handoff: Orra / Bellmouth, Batch_031 (understory, young and full-grown forms)

**What this is.** 40 original plants and ground covers, catalog rows ORRA-0681 to 0700 and ORRA-1181 to 1200. They extend the ground-cover set of Batch_007 and use the same leaf atlas and wind data.

**What you are asked to do.** Import into a sandbox project, not the live Orra project.
1. Use the foliage master material of Batch_007 (`UNREAL_IMPORT.md`, section 4b). If it is not built yet, build it first: without it the leaves look flat and one-sided.
2. Import `ORRA-0685`, `ORRA-1186` and `ORRA-1200` first. Check scale (figure 1.75 m), leaf shading from both sides, wind, and that the wall fern sits with its root in the wall.
3. Place ten `ORRA-1200` side by side, overlapping by a third, and measure frame time with Nanite and Preserve Area on.
4. Put `ORRA-1186` three times in a row at 2 m distance and look for a visible seam.

**Checked.** Every FBX was re-imported into an empty Blender scene and measured; the direction of all solid surfaces was tested. See `validation/`.

**Not checked.** Anything in Unreal: Nanite cost of loose leaves, wind, translucency, collision. Weak points are listed at the end of `README.md`.
