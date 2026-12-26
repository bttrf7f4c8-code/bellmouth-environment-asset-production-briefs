# Handoff: Orra / Bellmouth, Batch_013 (school, clinic, community, market, food)

**What this is.** 40 original asset families, catalog rows ORRA-0341 to 0380, plus one companion mesh (the hall bench 0358 folded flat).

**What you are asked to do.** Import into a sandbox project, not the live Orra project.
1. Import 0341 and 0342. Put two chairs at one desk. The seats must fit under the desk edge and leave room to walk behind them.
2. Hang 0346, 0354, 0356 and 0359 on a wall. The wall plane is y = 0 and nothing may sink into it.
3. Build one market corner from 0361, 0363, 0364, 0366, 0368, 0374, 0376 and 0377 and measure the frame time on the target card. These are the densest pieces so far.
4. Look at 0361, 0362, 0375 and 0359 at mip levels further back. Their textures are atlases; report bleeding between neighbours.
5. Decide what the globe 0349 may show. Its picture is a free drawing, not a map of the game world.

**Checked.** Every FBX was re-imported into an empty Blender scene and measured, the direction of all surfaces was tested, and rays from player eye height were used to look for surfaces
seen from behind. See `validation/`.

**Not checked.** Anything in Unreal. Weak points are listed at the end of `README.md`.
