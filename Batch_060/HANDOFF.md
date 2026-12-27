# Handoff: Orra / Bellmouth, Batch_060 (farms, orchards and gardens: in use, wet weather, harvested or repaired)

**What this is.** 60 catalog rows: ORRA-1701 to 1720 (V4, maturing crop or in use), ORRA-2201 to 2220 (V5, wet weather) and ORRA-2701 to 2720 (V6, harvested, maintained or repaired): beds, field strips, crop rows, trees,
channels, watering places, fences, gates, seed houses, compost, tool stores, baskets and hay. 80 meshes: 60 primary, 20 companions. V1 of the same subjects is in Batch_009, V2 and V3 in Batch_025.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the tables in `README.md`.
1. Lay `ORRA-0203_FurrowedField`, `ORRA-1703`, `ORRA-2203` with its water and `ORRA-2703` in a row along X. Lower the landscape by 10 cm, under 2203 by 20 cm. Look for steps at the joints.
2. Lay these side by side, from -Y to +Y: `ORRA-0204_StubbleField`, `ORRA-2704`, `ORRA-2204` with its water, `ORRA-1704`. Put the plough into the open furrow of 2704.
3. Chain two `ORRA-0211_LogFlume` with `ORRA-2711` between them, then two pieces each of 1711 and 2211. Every piece starts on the `end` point of the one before; nothing is pitched.
4. Put the door and gate leaves on their points and turn them through the ranges of the table "Moving parts". Mind the sign: +30 degrees in Blender is -30 degrees of yaw in Unreal.
5. Walk into 1716, 2216 and 2218 and through 2215 and 2715 with the real player capsule. Climb the stile 1713.
6. Set up the leaf material with wind, water, glass and the tinted instances. Compare colours with the pictures.
7. Profile a field of several strips and the heavy pieces named at the end of `README.md` with Nanite on.
8. Compare with `previews/_assembly_*.png`: harvest_garden, rain_garden, harvest_field, seedhouse_yard, orchard, water_strips.

**Checked.** In Blender only: every FBX was read back and compared with the manifest, surfaces face outwards, the joints of field strips and channels were measured, also to Batch_009, doors and gates were turned, a body of player size
was moved through the houses, the shelter and the gateways. See `validation/` and the end of `README.md`.

**Not checked.** Anything in Unreal: Nanite, collision, wind, wetness, water, glass, light and frame cost.
