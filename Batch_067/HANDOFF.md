# Handoff: Orra / Bellmouth, Batch_067 (ruins by the sea, in the wood and under care)

**What this is.** 60 original environment assets with 3 companion pieces: catalog rows ORRA-1941 to 1960 (weathered by the sea), ORRA-2441 to 2460 (overgrown) and ORRA-2941 to 2960 (repaired or protected). They extend the ruins of Batch_017 and Batch_041.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the notes in `README.md`.
1. Import `ORRA-2454_SignalTower_IvyTower` first: it is the heaviest piece. Report import time, Nanite size and frame cost.
2. Walk into every piece that `README.md` lists as open, and up the stairs `1958`, `2458` and `2958`. Report every place where the character sticks or falls. `1950` needs a crouching character.
3. Put `1950`, `1955`, `2450`, `2455` and `2950` into a bank and `1945` on a terrain step of 1.7 m. Report whether raw backs or gaps show.
4. Set up the glass of `2459` and `2949` (`README.md`, materials) and look through it towards the sun.
5. Place one V4, one V5 and one V6 piece of the same row side by side. Tell us whether the three fates are readable at 15 m.
6. Decide about the signs. They are proposals, not canon.

**Checked.** Every FBX was re-imported into an empty Blender scene; the result per piece is in `validation/`. A player-sized body was walked through the enterable pieces.

**Not checked.** Anything in Unreal: Nanite, collision, frame cost, wind on the leaves, the look of glass and water. No LODs were made by hand.

**Known weak points** are at the end of `README.md`.
