# Handoff: Orra / Bellmouth, Batch_071 (ship, shipyard, aeroplane)

**What this is.** 16 companion pieces after the concept pictures: cargo steamer with lifeboat, timber hull on the stocks with scaffolding, high-wing aeroplane and a cockpit front. They add no catalogue rows.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the material notes in `README.md`. Batch_070 is needed for hall and hangar.
1. Build the layouts from `validation/scenes/<name>/placements.csv` (Unreal values).
2. Steamer: go aboard over the plank at the port gate and walk round the main deck. Report where the character sticks. Check rails and rigging from 50 m for shimmer.
3. Scaffold: climb both flights of `Scaffold_StairBay`, turn on the next bay, walk along the second floor.
4. Aeroplane: attach wings and propeller to the body, then turn each wing by 90 degrees round Z and look whether the struts swing with it.
5. Cockpit: attach `Plane_CockpitFront` to a camera with a field of view of 75 to 90 degrees. Report whether the board covers too much of the view and whether the near clip plane cuts it.

**Checked.** Every FBX was re-imported into an empty Blender scene; results per piece are in `validation/`. Joints, walking and collision results are in `README.md`.

**Not checked.** Anything in Unreal: Nanite, collision, walking, light, the look of the materials. No LODs were made by hand. Nothing here floats, sails or flies by itself.

**Known weak points** are listed at the end of `README.md`.
