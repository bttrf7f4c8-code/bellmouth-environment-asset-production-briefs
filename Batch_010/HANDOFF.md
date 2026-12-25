# Handoff: Orra / Bellmouth, Batch_010 (water, energy, utilities, kitchen, bakery)

**What this is.** 40 original asset families, catalog rows ORRA-0241 to 0260 and ORRA-0281 to 0300, plus four companion meshes (pump lever, gutter outlet, two rotors).

**What you are asked to do.** Import into a sandbox project, not the live Orra project.
1. Import `ORRA-0247_CopperPipe_Straight2m`, `ORRA-0248_CopperPipe_Elbow90` and `ORRA-0249_PipeValve` first and join them. The flange faces must meet without a gap.
2. Put `ORRA-0253_WindHouse_Sails` on the `rotor` point of `ORRA-0253_WindHouse` and turn it round local X at 12 to 18 turns a minute.
3. Build one kitchen: 0281, 0285, 0300 along a wall, 0289 above, 0299 in the room. Check heights against the player character.
4. Build the glass, water and glow materials from `UNREAL_IMPORT.md`, section 4c, before judging lamps, jars and basins.

**Checked.** Every FBX was re-imported into an empty Blender scene and measured, the direction of all surfaces was tested, and rays from player eye height were used to look for surfaces
seen from behind. See `validation/`.

**Not checked.** Anything in Unreal. Weak points are listed at the end of `README.md`.
