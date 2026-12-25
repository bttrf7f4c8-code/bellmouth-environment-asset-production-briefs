# Handoff: Orra / Bellmouth, Batch_003 (water, shore and wet ground)

**What this is.** 20 original environment assets, catalog rows ORRA-0141 to ORRA-0160, in 37 meshes. Most water pieces come as two
meshes with the same origin: the solid bed and its `_WaterSurface`. Place both at the same transform.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Test the 1 m cube first
(`meshes/ORRA_REF_Cube1m.fbx` must measure 100 x 100 x 100 units). Follow `UNREAL_IMPORT.md`, and `README.md` for the water material.
Then report scale, orientation, collision, how the water looks, and frame cost. Say which pieces Bellmouth already has.

**Checked.** Every FBX was re-imported into an empty Blender scene and measured. The straight stream, the bend, the ford and the
waterfall inlet join within 0.06 mm.

**Not checked.** Anything in Unreal. The water in the previews is a Blender stand-in; the real look depends on the Unreal material.

**Known weak points.** The waterfall (0158) has blocky side ledges and open sides and back, so it needs rocks around it. The weir
(0160) looks fairly regular. The flooded path slabs (0150) are plain. Harbor waves (0146) are part of the mesh and do not move.

**Update 1, 2026-12-25.** Please import `ORRA-0153_SpringSurround` again. Its earth bank was turned inside out, so Unreal would have shown a hole there.
Shape, size, pivot and collision are the same. Nothing else changed.
