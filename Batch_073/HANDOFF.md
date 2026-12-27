# Handoff: Orra / Bellmouth, Batch_073 (water works)

**What this is.** 23 companion pieces after the concept pictures: sea base, outfall pipes and stack for the pump hall (Batch_023), a suspension bridge of 48 m with the water main (beside the short one of Batch_027), a platform at the spring (joins Batch_033). They add no catalogue rows.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the material notes in `README.md`. Batches 023 and 033 are needed for the full pictures.
1. Build the layouts `hall`, `bridge` and `spring` from `validation/scenes/<name>/placements.csv` (Unreal values).
2. Hall: look along the water line at high and low water. Do the base and the arched bays read as one building?
3. Bridge: walk from anchor to anchor. Report where the character sticks, and look at hangers and wires from 60 m for shimmer.
4. Bridge: check that the main runs through both towers and into the ground pieces without a step.
5. Spring: walk from the landing to the start bay and down the three steps.

**Checked.** Every FBX was re-imported into an empty Blender scene; results per piece are in `validation/`. Joints, walking and collision results are in `README.md`.

**Not checked.** Anything in Unreal: Nanite, collision, walking, light, the look of the materials, moving water. No LODs were made by hand.

**Known weak points** are listed at the end of `README.md`.
