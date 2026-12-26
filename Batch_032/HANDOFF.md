# Handoff: Orra / Bellmouth, Batch_032 (terrain, compact and broad forms)

**What this is.** 40 original terrain pieces, catalog rows ORRA-0621 to 0640 and ORRA-1121 to 1140. They extend Batch_002 and use the same materials.

**What you are asked to do.** Import into a sandbox project, not the live Orra project.
1. Import `ORRA-0621`, `ORRA-0628` and `ORRA-1121` together with `ORRA-0121` of Batch_002. Check scale (figure 1.75 m) and that the 6 m cliffs join without a visible step at x = 0, 8 and 24 m.
2. Put `ORRA-1130` and `ORRA-1139` side by side and walk the zigzag path from the bottom to the top.
3. Walk through the gap of `ORRA-1123` and into both mouths of `ORRA-1128`.
4. Measure frame time with Nanite on for `ORRA-1121` and `ORRA-1128`.

**Checked.** Every FBX was re-imported into an empty Blender scene and measured; surfaces and walking routes were tested there. See `validation/` and the test section of `README.md`.

**Not checked.** Anything in Unreal: Nanite, landscape blending, collision against the real player capsule. Weak points are listed at the end of `README.md`.
