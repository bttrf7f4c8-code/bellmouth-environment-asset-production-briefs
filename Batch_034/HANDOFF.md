# Handoff: Orra / Bellmouth, Batch_034 (construction kit, half-bay and double-width pieces)

**What this is.** 40 original kit pieces, catalog rows ORRA-0721 to 0740 (1 m wide) and ORRA-1221 to 1240 (4 to 8 m wide). They extend the 2 m kit of Batch_018 and use its grid, joints and materials.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. `KIT_IN_UNREAL.md` has the settings.
1. Import the kit pieces of Batch_018 (`ORRA-0221` to `0240`) as well; corners and roof ends come from there.
2. Rebuild `previews/_assembly_cottage.png` with a snap of 100 cm: 2 + 2 + 1 m. Look at the joints between old and new pieces.
3. Rebuild the front of `previews/_assembly_works_house.png` and slide both leaves of `ORRA-1228`.
4. Walk up two `ORRA-1233` flights (wide stair, with `StairModule_WideBase` under the second) to the gallery `ORRA-1234`. Try `ORRA-0733`, the steep stair: a standard character will probably need a ladder volume there.
5. Set two `ORRA-1238` side by side, close the ends with `WorkspaceBay_HallVerge`, and push the trolley from one bay into the other.
6. Set the glass of `ORRA-1227` and `ORRA-1230` up as see-through.

**Checked.** Every FBX was re-imported into an empty Blender scene and measured. Moving parts were turned through their range, and the buildings of the assembly pictures were tested as a whole for joints, flicker, light leaks
and walking routes. See `validation/kit_report.json` and the test section of `README.md`.

**Not checked.** Anything in Unreal: Nanite, collision against the real player capsule, moving parts, glass, light and frame cost.
