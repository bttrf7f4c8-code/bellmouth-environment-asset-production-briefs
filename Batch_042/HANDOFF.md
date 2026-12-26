# Handoff: Orra / Bellmouth, Batch_042 (tileable surfaces and decals, fine and coarse)

**What this is.** 32 tileable materials and 8 decals, catalog rows ORRA-0961 to 0980 (fine) and ORRA-1461 to 1480 (coarse). The product is the texture sets in `textures/`; the meshes are sample panels.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the setups in `README.md`.
1. Build one coarse ground first: `FarmLaneRuts` with Nanite tessellation. Compare its depth with the raised sample panel and report the frame cost.
2. Put `LimestoneTooled` as a near layer on a wall that uses `M_BM_LimestoneBlock`. Report whether it still shows at 3 m and whether it flickers from far.
3. Put `DecalMossBlanket` on a wall edge and `DecalDampRising` at a wall foot. Report whether the edges look cut.
4. Tile `CobbleArcsWet`, `PlasterLostFields` and `CliffThickBeds` over 20 m. Report which marks repeat too clearly.

**Checked.** Every texture tiles in both directions (measured, see `README.md`); every FBX was re-imported into an empty Blender scene.

**Not checked.** Anything in Unreal: displacement, decal blending, texture streaming, frame cost.

**Known weak points** are at the end of `README.md`.
