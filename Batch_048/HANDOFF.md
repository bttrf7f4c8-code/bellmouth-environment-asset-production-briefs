# Handoff: Orra / Bellmouth, Batch_048 (roads, stairs and bridges: wet coast, hillside, mended)

**What this is.** 60 catalog rows: ORRA-1601 to 1620 (V4, wet coastal drainage), ORRA-2101 to 2120 (V5, sloped / hillside) and ORRA-2601 to 2620 (V6, worn and repaired): roads, footpaths, crossings, kerbs,
channels, grates, culverts, walls, boardwalks, bridges, hairpins and stairs. 83 meshes: 47 primary, 13 alternate, 23 companions. The 13 alternates are second versions of rows that Batch_006 and Batch_011
already fill; do not count these rows again. V1 of the same subjects is in Batch_001 and 006, V2 and V3 in Batch_011 and 027.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the joint tables in `README.md`.
1. Lay `ORRA-0101_CobbleRoad_Calm`, `ORRA-1601_SeaRoad_DiagonalGutter`, `ORRA-0101` and `ORRA-2601_CobbleRoad_TrenchAndPatch` in a row. Check the joints and walk over the gutter.
2. Build the climbing road: `SlopeRoad_Foot2m`, two `BendRoad_R6_Left`, two `ORRA-2101_PitchRoad_1m` pitched by 4.57 degrees, `SlopeCrossing_LevelTable`, `SlopeRoad_Crest2m`. Every piece goes on the `end` point of
   the one before. Only the PitchRoad pieces are pitched. Mind the sign: +30 degrees in Blender is -30 degrees of yaw in Unreal.
3. Walk these with the real player capsule and look for snags: 1606, 1620, 2106, 2116, 2118, 2120, 2606 and 2620 (stairs), 1619, 2119 and 2619 (hairpins), 1615, 2115 and 2615 (boardwalks), 1616, 1617, 2117, 2616 and
   2617 (bridges), 2105 and 2605 (paths).
4. Put `ORRA-1612_Outfall_TideFlap_Flap` and `..._Chain` on the point `flap hinge` of the headwall. Turn the flap from 0 to 75 degrees with the chain hidden.
5. Set up the wetness function and the leaf material. Compare V4 pieces with the pictures: the wet look comes from the vertex colour alone.
6. Profile the big pieces (2116, 2616, 2120, 2619, 1619, 1616: 85,000 to 95,000 triangles) with Nanite on.
7. Compare with `previews/_assembly_*.png`: hill, harbour, gorge, stair, mended, stream.

**Checked.** In Blender only: every FBX was read back and compared with the manifest, surfaces face outwards, joints between the pieces and to Batches 001, 006 and 027 were measured, a body of player size was
moved over the walkable pieces. See `validation/` and the end of `README.md`.

**Not checked.** Anything in Unreal: Nanite, collision, wetness, plants, water, light and frame cost.
