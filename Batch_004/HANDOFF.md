# Handoff: Orra / Bellmouth, Batch_004 (harbor and coastal structures)

**What this is.** 20 original environment assets, catalog rows ORRA-0081 to ORRA-0100, plus 3 companion meshes: 23 meshes.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md`.
1. Build one corner: quay wall, wharf deck, two pile bents, gangway, pontoon, two mooring posts (see `previews/_assembly_harbor.png`).
2. Walk quay, gangway, pontoon and back. Report where the character sticks or jumps.
3. Set `M_BM_HarborWeed` to Two Sided and give `M_BM_HarborGlass` a translucent material.
4. Say which pieces Bellmouth already has, and the real water level and depth of the harbor.

**Heights matter.** z = 0 is the quay surface, mean water is -1.6. The weed and wet bands are placed for that.

**Checked.** Every FBX was re-imported into an empty Blender scene: 17 pass, 6 pass with a warning, 0 fail. All surfaces face outward.
Joints line up, and a 0.6 m wide test body got through 13 walking routes.

**Not checked.** Anything in Unreal. No LODs were made by hand.

**Known weak points**
* Breakwater (0098): repetition shows after three segments. Bury or cover its free ends.
* Pontoon (0088): 73,336 triangles, the heaviest piece.
* Net rack (0091): the thin net may flicker at distance, and its collision blocks walking through.
* Crane (0093) cannot turn. Shed (0094) and shelter (0095) doors are fixed open.
* Quay wall (0082) and staircase (0087) end at -4 m, which is too short for deep water.
* The timber looks too clean close up.
