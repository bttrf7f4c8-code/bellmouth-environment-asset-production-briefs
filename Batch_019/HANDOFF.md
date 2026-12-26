# Handoff: Orra / Bellmouth, Batch_019 (town architecture, narrow and wide)

**What this is.** 40 original environment assets, catalog rows ORRA-0501 to 0520 (narrow) and ORRA-1001 to 1020 (wide): the narrow and wide sisters of Batch_005.
One mesh per row, plus an end pier for the column arcade 0517.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the material notes in `README.md`.
1. Set 0501 (2 m), 0001 (4 m) and 1001 (8 m) in one row, then 0517, 0017 and 1017. Report every joint that shows a gap or a step.
2. Walk into 0508, 0510, 0516 and 1009, up the stairs and back out. These four failed my first walking test and were changed. Report where the character sticks or hits its head.
3. Walk the steep stairs in 0508 and 0510. If they feel wrong in the engine, tell me the tread you want; the houses are rebuilt from a file in `specs/`.
4. Put 0510 and 1010 on a real slope of the map. The ground heights front and back are in the README table.
5. Measure the pieces above 100,000 triangles with Nanite on (list in the README).

**Heights matter.** z = 0 is the ground **floor**. The street lies at z = -0.15 for most pieces, lower for 0510, 0511, 0514, 0515, 1010, 1011, 1014 and 1015.

**Direction matters.** The sunny side is the front right. Do not turn a shell by 180 degrees. Bare party walls: west side of 0509, 0513, 0516, 0519 and 1019; both sides of 0507 and 1007.

**Checked.** Every FBX was re-imported into an empty Blender scene; the result per piece is in `validation/`. A player-sized body reaches every floor of all twenty
enterable pieces in a grid test.

**Not checked.** Anything in Unreal: Nanite, collision, walking, light, the look of the materials. No LODs were made by hand.

**Known weak points** are listed at the end of `README.md`.
