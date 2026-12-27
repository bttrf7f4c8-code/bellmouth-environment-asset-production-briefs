# Handoff: Orra / Bellmouth, Batch_072 (street and shore pieces of the concept pictures)

**What this is.** 37 companion pieces: overhead line for the tram, bicycles, salt works, iron conservatory, bracket clock, long timber footbridge, headland bell. They add no catalogue rows.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the material notes in `README.md`.
1. Build the layouts from `validation/scenes/<name>/placements.csv` (Unreal values): `street`, `line_end`, `salt`, `headland`, `garden`, `footbridge`.
2. Street: drive or slide the tram `ORRA-1418` along the track and watch whether its bow stays on the wire. Look at the wires from 30 m for flicker, with and without their shadows.
3. Footbridge: walk from landing to landing and round the lookout bay. Report where the character sticks.
4. Conservatory: up the steps, through the door, along the terrace under the iron arch of the end wall. Check how the glass sorts from inside and outside.
5. Salt works: walk on the walkways between the pans; check that the brine looks like water at a low sun.
6. Headland: put the bell where players see it from the harbour, and look along local Y so that both horns show.

**Checked.** Every FBX was re-imported into an empty Blender scene; results per piece are in `validation/`. Joints, walking and collision results are in `README.md`.

**Not checked.** Anything in Unreal: Nanite, collision, walking, light, the look of the materials. No LODs were made by hand. Wires, bell, doors and wheels do not move by themselves.

**Known weak points** are listed at the end of `README.md`.
