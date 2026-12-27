# Handoff: Orra / Bellmouth, Batch_054 (water and town utilities: roofed, coastal, repaired)

**What this is.** 60 original utility pieces, catalog rows ORRA-1741 to 1760, 2241 to 2260 and 2741 to 2760. They show the pieces of Batch_010 as roofed, coastal and repaired installations.

**What you are asked to do.** Import into a sandbox project, not the live Orra project.
1. Join `ORRA-0247` (Batch_010), `1747`, `1749`, `2247`, `2249`, `2747`, `2749` in one line and check that the flanges meet. The feet have different heights, see `README.md`.
2. Put each moving mesh on its seat (table in `README.md`) and turn it by hand about the axis given there.
3. Walk under the porch of `ORRA-1745`, along the verandah of `ORRA-1760` and into the alcove of `ORRA-1741`.
4. Set up the glass, glow and falling-water materials listed in `README.md`.
5. Measure frame time with Nanite on for the pieces named under "Heavy pieces".

**Checked.** Every FBX was re-imported into an empty Blender scene and measured; surfaces, joints and walking routes were tested there. See `validation/` and the test section of `README.md`.

**Not checked.** Anything in Unreal: Nanite, translucent glass, collision against the real player capsule. Weak points are listed at the end of `README.md`.
