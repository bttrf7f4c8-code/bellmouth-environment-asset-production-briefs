# Handoff: Orra / Bellmouth, Batch_020 (roofs, rainwater, balconies, galleries, stairs, narrow and wide)

**What this is.** 40 original environment assets, catalog rows ORRA-0521 to 0540 (narrow) and ORRA-1021 to 1040 (wide), with 27 companion pieces. They complete the two row houses
ORRA-0507 and ORRA-1007 of Batch_019 with an upper floor and a roof, or with a roof terrace.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the material notes in `README.md`.
1. Build ORRA-0507 with wall ring, four steep bays and two stepped gables, and ORRA-1007 with wall ring, dormer roof and the gable ends of ORRA-0021. Positions are in the README. Report every gap.
2. Put `TerraceHood` on a second ORRA-0507 and walk up the stair, through the door of the hood and around it.
3. Walk all four stairs (0539, 0540, 1039, 1040) up and down. Report where the character sticks. The winding stair is the critical one.
4. Set two bays of 1037 and three of 0537 side by side with their ends. Mirror the right-hand ends (scale X = -1).
5. Slide the leaf of 1038 and fold the leaves of 0538, if they are to move in the game.

**Direction matters.** Sawtooth glazing (0524, 1024) faces -X, away from the fixed sun. Do not turn it by 180 degrees.

**Checked.** Every FBX was re-imported into an empty Blender scene; the result per piece is in `validation/`. A player-sized body climbs all four stairs in a grid test.

**Not checked.** Anything in Unreal: Nanite, collision, walking, light, the look of the materials. No LODs were made by hand.

**Known weak points** are listed at the end of `README.md`.
