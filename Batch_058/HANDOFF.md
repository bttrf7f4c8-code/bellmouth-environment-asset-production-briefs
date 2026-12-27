# Handoff: Orra / Bellmouth, Batch_058 (homes and interiors: softer, in daily use, repaired)

**What this is.** 60 original environment assets with 9 companion pieces, catalog rows ORRA-1801 to 1820, 2301 to 2320 and 2801 to 2820. They extend the home sets of Batch_012 and Batch_035.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the notes in `README.md`.
1. Set up mirror, lamp glass and one two-sided cloth material.
2. Put the six beds together from bed and bedding (point `bedding`) and check that no cloth sinks into the wood.
3. Furnish one small room three times, once with each group, and report which group reads best in warm window light.
4. Hang the three moving doors (`1812`, `2306`, `2806`) and open them. In Unreal the yaw has the opposite sign of the angles in the notes.
5. Walk through the doorways with `1815`, `2315` and `2815`. Decide there which door cloth should stop the player.
6. Look at the heavy pieces named at the end of `README.md` in the profiler before you use them more than once in a room.

**Checked.** Every FBX was re-imported into an empty Blender scene; the result per piece is in `validation/`.

**Not checked.** Anything in Unreal: Nanite, collision, walking, light, the look of the materials. No LODs were made by hand.

Known weak points are at the end of `README.md`.
