# Handoff: Orra / Bellmouth, Batch_070 (landmarks of the concept pictures)

**What this is.** 25 companion pieces for four places of the concept pictures: horned clock tower, iron arch bridge with stone towers, open shipyard hall, airfield. They add no catalogue rows.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the material notes in `README.md`.
1. Build the four layouts from `validation/scenes/<name>/placements.csv` (Unreal values). Report gaps or steps at the joints.
2. Clock tower: turn `HandHour` and `HandMinute` round their local Y and look whether the hands clear the dial. Tell us how Orra counts its hours; the dial has twelve strokes.
3. Bridge: walk from one land arch to the other, on the road and on both footways. Report where the character sticks. Look at the lattice railing from 30 m for shimmer.
4. Shipyard hall: check the frame time with four bays. The glass is translucent and there is a lot of it; report the cost.
5. Hangar: slide the door leaves along local X. Walk in.
6. Runway: roll and walk across the joints and over `SlabCracked`.

**Checked.** Every FBX was re-imported into an empty Blender scene; results per piece are in `validation/`. Joints, walking and collision results are in `README.md`.

**Not checked.** Anything in Unreal: Nanite, collision, walking, light, translucency, the look of the materials. No LODs were made by hand.

**Known weak points** are listed at the end of `README.md`.
