# Handoff: Orra / Bellmouth, Batch_055 (construction kit: sloping site, coast, repaired)

**What this is.** 60 original kit rows, ORRA-1721 to 1740, 2221 to 2240 and 2721 to 2740. They extend the 2 m kit of Batch_018 and use its grid, joints and materials.

**What you are asked to do.** Import into a sandbox project, not the live Orra project.
1. Import the kit pieces of Batch_018 (`ORRA-0221` to `0240`) as well; corners, floors and roof panels come from there.
2. Rebuild `previews/_assembly_hillhouse.png` with a snap of 100 cm in plan and 50 cm in height. Look at the joints between old and new pieces.
3. Walk up `ORRA-1723` (4 m ramp), up the steps of `ORRA-1728` through the doorway, and over `ORRA-1734` to the bank.
4. Put three `ORRA-1736` and three `ORRA-1735` down a slope of 1 : 4, each 50 cm lower than the one before.
5. Put each loose mesh on its seat (table in `README.md`) and turn it by hand about the axis given there.
6. Set up the glass materials listed in `README.md`.

**Checked.** Every FBX was re-imported into an empty Blender scene and measured; surfaces, joints and walking routes were tested there. See `validation/` and the test section of `README.md`.

**Not checked.** Anything in Unreal: Nanite, translucent glass, collision against the real player capsule, frame cost. Weak points are listed at the end of `README.md`.
