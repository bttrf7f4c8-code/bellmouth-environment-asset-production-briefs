# Handoff: Orra / Bellmouth, Batch_014 (containers, resources, inventory props)

**What this is.** 20 original asset families, catalog rows ORRA-0381 to 0400. No companion meshes.

**What you are asked to do.** Import into a sandbox project, not the live Orra project.
1. Import 0381, 0382 and 0386. Stack three 0381 on each other: they must stand without a gap and without sinking in.
2. Drop a small physics object into 0383 and 0387. It must stay inside. If it does not, the collision hulls were merged on import (see `UNREAL_IMPORT.md`, collision).
3. Check the glass of 0397: translucent slot, no Nanite on that part.
4. Decide which pieces the player may open or carry. All of them are fixed scenery now; a version with a separate lid is extra work.

**Checked.** Every FBX was re-imported into an empty Blender scene and measured, the direction of all surfaces was tested, and rays from player eye height were used to look for surfaces
seen from behind. See `validation/`.

**Not checked.** Anything in Unreal. Weak points are listed at the end of `README.md`.
