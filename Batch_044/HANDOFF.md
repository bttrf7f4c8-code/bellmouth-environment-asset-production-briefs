# Handoff: Orra / Bellmouth, Batch_044 (town architecture: quayside, hillside, repaired)

**What this is.** 60 original environment assets, catalog rows ORRA-1501 to 1520 (quayside), 2001 to 2020 (hillside) and 2501 to 2520 (repaired legacy): further versions of Batch_005 and 019.
One mesh per row; row 2016 is a stepped terrace in three pieces.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the material notes in `README.md`.
1. Put 1501, 1505 and 1502 round a corner on a quay at z = -0.90, then 2504 + 2501, 2505 and 2502 on a street at z = -0.15. Report every joint that shows a gap or a step.
2. Place 2008, 2009 and 2012 on a real terrace of the map and compare the two ground heights with the README table. If your terrace has another height, tell me the number: the buildings are rebuilt from a file in `specs/`.
3. Set two or three middle pieces of 2016 on a street that rises 0.95 m per 5.4 m.
4. Walk through the porches of 1508, 1509 and 1513, up the stairs of 2018 and over the platform of 1520. Report where the character sticks.
5. Measure the pieces above 100,000 triangles with Nanite on (list in the README).

**Heights matter.** z = 0 is always the ground **floor**, never the street. The street height of every piece is in the README table.

**Direction matters.** The sunny side is the front right. Do not turn a building by 180 degrees. Bare party walls: both sides of 1507, 2007, 2507; west side of the stair towers; the shared sides of 2016.

**Checked.** Every FBX was re-imported into an empty Blender scene; the result per piece is in `validation/`.

**Not checked.** Anything in Unreal: Nanite, collision, walking, light, the look of the materials. No LODs were made by hand.

**Known weak points** are listed at the end of `README.md`.
