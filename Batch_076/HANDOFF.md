# Handoff: Orra / Bellmouth, Batch_076 (the town in the distance)

**What this is.** 30 light far views after the concept pictures: a harbour town on a hill, harbour works, ships, landmarks, bridges, farm land, hills and smoke. They add no catalogue rows and have no collision.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the material notes in `README.md`.
1. Build the layouts `harbour`, `valley` and `window` from `validation/scenes/<name>/placements.csv` (Unreal values). Batches 002, 004, 069 and 074 supply the near pieces.
2. Set `M_BM_FarSmoke` to translucent and two-sided, `M_BM_LampGlow` to emissive.
3. Switch on your fog and look at the town from the quay, 150 m away. Does it hold? From which distance on do the window pictures look flat?
4. Look for shimmer on crane lattices, rigging, bridge hangers and window bars while the camera moves.
5. Change over from `FarLandmark_ClockTower` to the near clock tower of Batch_070 at 120 m. Report whether the change is visible.

**Checked.** Every FBX was re-imported into an empty Blender scene; results per piece are in `validation/`. Placement results are in `README.md`.

**Not checked.** Anything in Unreal: Nanite, fog, light, the look of the materials, performance, moving smoke. No LODs were made by hand.

**Known weak points** are listed at the end of `README.md`.
