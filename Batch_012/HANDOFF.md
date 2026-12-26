# Handoff: Orra / Bellmouth, Batch_012 (homes, textiles, workshop, trades)

**What this is.** 40 original asset families, catalog rows ORRA-0301 to 0340, plus two companion meshes (the mattresses of 0301 and 0302).

**What you are asked to do.** Import into a sandbox project, not the live Orra project.
1. Import `ORRA-0301_SingleBedFrame` and `ORRA-0301_SingleBed_Mattress`. Place the mattress on the `mattress` point. It must lie on the slats without a gap.
2. Furnish one room of a house from Batch_005 (for example 0008) with 0302, 0306, 0307, 0312, 0316 and 0319. Report anything that does not fit through the door or blocks the stairs.
3. Hang 0314, 0315, 0318, 0319, 0323 and 0340 on a wall. The wall plane is y = 0 and nothing may sink into it.
4. Look at 0312, 0335 and 0316 at mip levels further back. Their textures are atlases or single images; report bleeding between colours.

**Checked.** Every FBX was re-imported into an empty Blender scene and measured, the direction of all surfaces was tested, and rays from player eye height were used to look for surfaces
seen from behind. See `validation/`.

**Not checked.** Anything in Unreal. Weak points are listed at the end of `README.md`.
