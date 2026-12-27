# Handoff: Orra / Bellmouth, Batch_064 (tileable surfaces and decals: damp, aged, patched)

**What this is.** 48 tileable materials and 12 decals, catalog rows ORRA-1961 to 1980 (damp), ORRA-2461 to 2480 (aged) and ORRA-2961 to 2980 (patched or kept clean). The product is the texture sets in `textures/`; the meshes are sample panels.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the setups in `README.md`.
1. Put `LimestoneRainWet`, `LimestoneHoneycomb` and `LimestoneRepointed` side by side on three 4 m walls in the low amber sun. Tell us whether the three states can be told apart at 10 m.
2. Lay `CobblesRainPooled` and `SoilRainPuddled` level, look at them against the sun, and report whether the water reads as water or as plastic.
3. Turn the master material's wetness off on all damp maps and report whether they still look too dark in the shade.
4. Put `DecalLimewashOverDamp` at a wall foot and `DecalCrackWeeping` below a real crack. Report whether the edges look cut.
5. Tile `PlanksReplacedBoards`, `PlasterPatchedFields` and `CliffStabilised` over 12 m. Report which marks repeat too clearly.

**Checked.** Every texture was compared at its opposite edges (see `README.md`); every FBX was re-imported into an empty Blender scene.

**Not checked.** Anything in Unreal: displacement, decal blending, texture streaming, frame cost.

**Known weak points** are at the end of `README.md`.
