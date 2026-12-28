# Handoff: Orra / Bellmouth, Batch_077 (near pieces of the concept pictures)

**What this is.** 38 companion pieces for the near view: trawler with its loose parts, balcony door, boiler range, copper wall pipes, ship's lamp, cypresses, plane bough, wisteria, baskets, fenders, searchlight. They add no catalogue rows.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the notes in `README.md`.
1. Build the scenes from `validation/scenes/<name>/placements.csv` (Unreal values): `quay`, `kitchen`, `garden`, `terrace`. They need pieces of earlier batches; the file names them.
2. `quay`: walk from the quay over the plank through the gate onto the deck, round the winch, over the step to the foredeck and into the wheelhouse. Report where the character sticks.
3. `kitchen`: open both leaves of the balcony door and both doors of the range. Look at the ember bed with the fire door shut: the glow should come through its small panes.
4. `garden`: look along the wall where two wisteria runs meet, and at the cypresses from 2 m and from 30 m (shimmer, colour in low sun).
5. `terrace`: walk under the wisteria and look up.

**Checked.** Every FBX was re-imported into an empty Blender scene; results per piece are in `validation/`. Joints, walking, moving parts and collision results are in `README.md`.

**Not checked.** Anything in Unreal: Nanite, collision, walking, light, glow, wind, the look of the materials. No LODs were made by hand. The boat does not float or steer; doors do not move by themselves.

**Known weak points** are listed at the end of `README.md`.
