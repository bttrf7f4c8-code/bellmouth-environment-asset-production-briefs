# Handoff: Orra / Bellmouth, Batch_005 (modular town architecture)

**What this is.** 20 original environment assets, catalog rows ORRA-0001 to ORRA-0020: four wall panels, two corners, an arcade bay, an archway, a stair
tower and eleven buildings or shells. One mesh per row.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the three material notes in `README.md`.
1. Build the short street from `previews/_assembly_street.png` with the connection points in `manifest.json`. Report every joint that shows a gap or a step.
2. Walk into 0008, 0009, 0011, 0013 and 0016, up the stairs and back out. Report where the character sticks, jumps or hits its head.
3. Try the winding stair in 0019 and the steps of 0014. The gap in front of the 0014 door is 0.38 m, on purpose.
4. Look at the interiors in your own light. They have no lamps and are very dark with the low sun alone.
5. Measure 0009, 0012, 0013, 0016 and 0020 with Nanite on. Each has more than 100,000 triangles.

**Heights matter.** z = 0 is the ground **floor**. The street lies at z = -0.15 for most pieces, lower for 0010, 0014 and 0015. The README lists it.

**Direction matters.** The sunny side is the front right. Do not turn a shell by 180 degrees.

**Checked.** Every FBX was re-imported into an empty Blender scene; the result per piece is in `validation/`. All faces point outward. A player-sized body
reaches every floor of all ten enterable pieces. On the shells, door and
passage openings are free of triangles and collision hulls.

**Not checked.** Anything in Unreal: Nanite, collision, walking, light, the look of the materials. No LODs were made by hand.

**Known weak points**
* 0002: the bare patches repeat every 4 m. 0001 next to a shell: single stones against a rubble texture, the difference shows up close.
* 0004: the footing is meant to be buried.
* 0006: facade only, open at the back.
* 0007: ground floor only, no roof. Roof bays come with Batch_008 and have not been tried on it yet. Do not stack two copies.
* 0012: cannot be entered.
* 0019: needs a building on its blind west side.
* 0008 to 0013 share window, shutter and gutter designs. A street of only these will look uniform.
* All doors are fixed, most of them open. Rooms are bare.
