# Handoff: Orra / Bellmouth, Batch_057 (kitchen, bakery and dining: in use, washed, worn)

**What this is.** 60 original environment assets, catalog rows ORRA-1781 to 1800, 2281 to 2300 and 2781 to 2800. They extend the kitchen sets of Batch_010 and Batch_028.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the notes in `README.md`.
1. Set up the glass material and one emissive parameter for fire and embers.
2. Furnish one small room three times, once with each group (range, worktop, larder, table, sink) and report which group reads best in warm window light.
3. Stand in front of the lit range `1781` and the hearth `1783` at player height: are the pots, breads and tools too small to read, or is there too much of them?
4. Walk around the tables `1799` and `2799` and the corner pieces `1785` and `1797`. Report where the character gets stuck.
5. Look at the heavy pieces named at the end of `README.md` in the profiler before you use them more than once in a room.

**Checked.** Every FBX was re-imported into an empty Blender scene; the result per piece is in `validation/`.

**Not checked.** Anything in Unreal: Nanite, collision, walking, light, the look of the materials. No LODs were made by hand.

Known weak points are at the end of `README.md`.
