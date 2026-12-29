# Batch_003 - Water, shore and wet ground

Catalog rows **ORRA-0141 to ORRA-0160** (variant V1, `P1_Map_Core`). 16 of 20 primary assets passed the file checks. With companions and one alternate there
are 37 FBX files (33 passed, 1,514,935 triangles in total). Companions and alternates carry the same ID and are **not** extra rows.

Staging only. Nothing here touches the live Orra project, and nothing has been opened in Unreal.

## How the kit works

* **Solid and water are separate FBX files.** Nanite does not support translucent or Single Layer Water materials. Beds and structures are meant for
  Nanite; `_WaterSurface` files are ordinary meshes. Place both at the same transform. Leave the water file out for a dry version.
* **z = 0 is bank or ground grade.** Channels are cut below it, so the landscape needs a hole or a lowered strip under them.
* Flow runs along +X, except the weir and the spring, which flow towards -Y.
* **Stream family:** 0141 (straight), 0142 (45 degree bend, 6 m centre-line radius), 0154 (ford) and the top of the 0158 cliff share one 3 m wide end
  section and one water level (-0.18 m). Chain them at the `connections` in the manifest. Exit of the bend: (4.2426, 1.7574), heading 45 degrees.
* 0148 is laid out on 0149: use the same transform for both.
* Do not scale the stream, canal, ditch or millrace pieces on one axis; the masonry and the joints would no longer match.

## Assets

Sizes in metres, x / y / z. "Water" is the water level in local z.

| Name | Role | Size | Snap module | Water | Triangles | Nanite | Hulls | File check | Pivot |
|---|---|---|---|---|---|---|---|---|---|
| ORRA-0141_StreamBedStraight | primary | 4 x 3 x 0.63 | 4 x 0 x 0 | -0.18 | 75,521 | yes | 3 | PASS | upstream end on the channel centre line, z = 0 at bank grade; flow is +X |
| ORRA-0141_StreamBed_WaterSurface | companion | 4 x 2.25 x 0.01 | 4 x 0 x 0 | -0.18 | 4,604 | no | 0 | WARN | same origin as ORRA-0141_StreamBedStraight |
| ORRA-0142_RiverBend45 | primary | 5.3 x 4.32 x 0.71 | one-off | -0.18 | 99,675 | yes | 15 | PASS | upstream end on the centre line, z = 0 at bank grade; flow enters along +X and leaves turned 45 degrees left (+Y) |
| ORRA-0142_RiverBend45_WaterSurface | companion | 5.04 x 3.88 x 0.01 | one-off | -0.18 | 5,468 | no | 0 | WARN | same origin as ORRA-0142_RiverBend45 |
| ORRA-0143_RockLinedDitch | primary | 4 x 2.12 x 1 | 4 x 0 x 0 | -0.64 | 58,886 | yes | 3 | PASS | start of the run on the centre line, z = 0 at field grade; flow is +X |
| ORRA-0143_Ditch_WaterSurface | companion | 4 x 0.68 x 0 | 4 x 0 x 0 | -0.64 | 2,560 | no | 0 | WARN | same origin as ORRA-0143_RockLinedDitch |
| ORRA-0144_OrnamentalPondBasin | primary | 3.77 x 3.76 x 1.13 | one-off | +0.22 | 85,125 | yes | 30 | PASS | centre of the basin, z = 0 at paving grade |
| ORRA-0144_Pond_WaterSurface | companion | 3.22 x 3.22 x 0 | one-off | +0.22 | 4,480 | no | 0 | WARN | same origin as ORRA-0144_OrnamentalPondBasin |
| ORRA-0145_CisternPoolSurface | primary | 3.95 x 2.55 x 0.45 | 4 x 2.6 x 0 | -0.35 | 7,958 | no | 0 | PASS | centre of the cistern, z = 0 at paving grade; the sheet sits at z = -0.35 |
| ORRA-0145_CisternBasin | companion | 4.72 x 3.4 x 1.94 | one-off | -0.35 | 130,700 | yes | 12 | PASS | centre of the cistern, z = 0 at paving grade |
| ORRA-0146_HarborWaterEdge | primary | 8 x 8 x 0.15 | 8 x 8 x 0 | +0.00 | 8,192 | no | 0 | PASS | centre of the 8 x 8 m tile, z = 0 = mean water level (place at the harbour water height) |
| ORRA-0146_HarborWaterOpen | alternate | 8 x 8 x 0.15 | 8 x 8 x 0 | +0.00 | 8,192 | no | 0 | PASS | centre of the 8 x 8 m tile, z = 0 = mean water level (place at the harbour water height) |
| ORRA-0147_TidalPoolRim | primary | 3.76 x 3.71 x 0.88 | one-off | +0.05 | 66,957 | yes | 13 | PASS | centre of the pool, z = 0 at the surrounding rock-shelf grade; the skirt dips to -0.35 m |
| ORRA-0147_TidalPool_WaterSurface | companion | 2.15 x 2.26 x 0 | one-off | +0.05 | 8,156 | no | 0 | WARN | same origin as ORRA-0147_TidalPoolRim |
| ORRA-0148_FoamEdgeDecalCard | primary | 4 x 1.32 x 0.1 | 4 x 0 x 0 | -0.30 | 2,560 | no | 0 | WARN | same origin as ORRA-0149_WetShoreSand (centre of its 4 x 4 m strip) |
| ORRA-0149_WetShoreSand | primary | 4 x 4 x 0.56 | 4 x 0 x 0 | -0.30 | 43,369 | yes | 3 | PASS | centre of the 4 x 4 m strip, z = 0 at the landward edge (y = +2); sea on -Y |
| ORRA-0149_WetShoreSand_WaterSurface | companion | 4 x 1.9 x 0.02 | 4 x 0 x 0 | -0.30 | 7,308 | no | 0 | WARN | same origin as ORRA-0149_WetShoreSand |
| ORRA-0150_FloodedPath | primary | 4 x 4 x 0.33 | 4 x 0 x 0 | -0.04 | 46,666 | yes | 1 | PASS | centre of the 4 x 4 m patch, z = 0 at both verges (y = +-2); path runs along X |
| ORRA-0150_FloodedPath_WaterSurface | companion | 4 x 2.39 x 0 | 4 x 0 x 0 | -0.04 | 4,920 | no | 0 | WARN | same origin as ORRA-0150_FloodedPath |
| ORRA-0151_PuddleRipplePlane | primary | 2.5 x 1.47 x 0.01 | one-off | +0.00 | 9,520 | no | 0 | PASS | centre of the puddle; z = 0 on the ground, the sheet floats 1 mm above it |
| ORRA-0152_RunoffChute | primary | 4 x 1.6 x 1.19 | 4 x 0 x -0.8 | -0.09 | 43,535 | yes | 3 | PASS | top of the run on the centre line, z = 0 at grade; water runs down +X |
| ORRA-0152_RunoffChute_WaterSurface | companion | 4 x 0.64 x 0.8 | 4 x 0 x -0.8 | -0.09 | 1,320 | no | 0 | WARN | same origin as ORRA-0152_RunoffChute |
| ORRA-0153_SpringSurround | primary | 4.82 x 3.61 x 1.99 | one-off | -0.06 | 82,481 | yes | 13 | PASS | centre of the half-round basin front, z = 0 at paving grade; opens towards -Y, mound on +Y |
| ORRA-0153_SpringSurround_WaterSurface | companion | 2.4 x 2.8 x 0.56 | one-off | -0.06 | 2,268 | no | 0 | PASS | same origin as ORRA-0153_SpringSurround |
| ORRA-0154_RiverFordStones | primary | 4 x 3 x 0.58 | 4 x 0 x 0 | -0.18 | 76,066 | yes | 7 | PASS | upstream end on the channel centre line, z = 0 at bank grade; flow is +X, walk along Y at x = 2 |
| ORRA-0154_RiverFord_WaterSurface | companion | 4 x 2.35 x 0.02 | 4 x 0 x 0 | -0.18 | 6,912 | no | 0 | WARN | same origin as ORRA-0154_RiverFordStones |
| ORRA-0155_ReedMarshEdge | primary | 4 x 4.1 x 2.07 | 4 x 0 x 0 | -0.16 | 57,510 | yes | 3 | PASS | centre of the 4 x 4 m strip, z = 0 at the dry edge (y = +2); open water on -Y |
| ORRA-0155_ReedMarsh_WaterSurface | companion | 4 x 2.65 x 0 | 4 x 0 x 0 | -0.16 | 8,198 | no | 0 | WARN | same origin as ORRA-0155_ReedMarshEdge |
| ORRA-0156_StreamGravelBed | primary | 4 x 4 x 0.28 | 4 x 4 x 0 | - | 150,806 | yes | 1 | WARN | centre of the 4 x 4 m tile, z = 0 = mean bed height; place it at the river floor |
| ORRA-0157_CanalEdge | primary | 4 x 2.4 x 1.93 | 4 x 0 x 0 | -0.50 | 76,525 | yes | 4 | PASS | start of the run at the coping face line (y = 0), z = 0 at the towpath; canal on -Y, land on +Y |
| ORRA-0157_CanalEdge_WaterSurface | companion | 4 x 2.02 x 0.01 | 4 x 0 x 0 | -0.50 | 4,096 | no | 0 | WARN | same origin as ORRA-0157_CanalEdge |
| ORRA-0158_WaterfallSpill | primary | 4.2 x 4.2 x 3.57 | one-off | -0.18 | 13,076 | no | 0 | WARN | stream inlet on the centre line, z = 0 at bank grade (same origin as ORRA-0158_CliffRock) |
| ORRA-0158_CliffRock | companion | 4.2 x 5.2 x 4.51 | one-off | -0.18 | 104,093 | yes | 4 | PASS | stream inlet on the centre line, z = 0 at bank grade; flow is +X, fall at x about 1.1 |
| ORRA-0159_MillraceSection | primary | 4 x 1.68 x 2.67 | 4 x 0 x 0 | -0.20 | 89,160 | yes | 11 | PASS | upstream end on the channel centre line, z = 0 at the coping; flow is +X |
| ORRA-0159_Millrace_WaterSurface | companion | 4 x 0.91 x 0.46 | 4 x 0 x 0 | -0.20 | 2,560 | no | 0 | WARN | same origin as ORRA-0159_MillraceSection |
| ORRA-0160_WeirCrest | primary | 4 x 4.8 x 1.33 | 4 x 0 x 0 | -0.18 | 106,008 | yes | 6 | WARN | start of the crest line (x = 0, y = 0), z = 0 at bank grade; water flows towards -Y |
| ORRA-0160_WeirCrest_WaterSurface | companion | 4 x 4.8 x 0.95 | 4 x 0 x 0 | -0.18 | 9,504 | no | 0 | WARN | same origin as ORRA-0160_WeirCrest |

* **ORRA-0141_StreamBedStraight** - Stream family section: 3.0 m wide, 0.44 m deep. Water level z = -0.18. Ends are identical on 0141, 0142, 0154 and the 0158 inlet, stones included.
* **ORRA-0142_RiverBend45** - Centre-line radius 6.0 m, 45 degrees: exit at (4.2426, 1.7574), two bends turn 90 degrees on a 6 x 6 m footprint. Cut bank with roots outside, gravel point bar inside. For a right-hand turn rotate 180 degrees and reverse the flow direction in the water material.
* **ORRA-0143_RockLinedDitch** - Trapezoid ditch 2.0 m wide, 0.75 m deep, 0.36 m invert, hand-pitched rubble. Water level z = -0.64 (0.10 m deep); dry version = leave the water sheet out.
* **ORRA-0144_OrnamentalPondBasin** - Quatrefoil basin, 3.8 m overall, coping top 0.385 m, floor -0.25 m, water level +0.22 m. Four ball finials on the cusps, dry pedestal bowl in the middle.
* **ORRA-0145_CisternPoolSurface** - Primary = the pool surface, 3.95 x 2.55 m, a thin jet from the inlet pipe and ripples spreading from (-1.4, 0.6), cut out over the two dry steps. R = depth over 1.25 m here. Needs the _CisternBasin companion around it.
* **ORRA-0146_HarborWaterEdge** - Edge tile: put y = +4 against the quay. G holds the wall foam, R the depth tint; T_BM_HarborEdgeMask_M carries the same mask at texture resolution (sample with UV0 / 8). Edge and open tiles share one periodic surface, so any mix tiles in X and Y without rotation. No collision: use a water volume. If a UE Water body or a single large plane is used for the harbour, keep only the mask setup.
* **ORRA-0146_HarborWaterOpen** - Open-water tile (alternate): same wave heights, no foam. Edge and open tiles share one periodic surface, so any mix tiles in X and Y without rotation. No collision: use a water volume. If a UE Water body or a single large plane is used for the harbour, keep only the mask setup.
* **ORRA-0147_TidalPoolRim** - Free-standing ring, about 4 m across, crest 0.1-0.5 m, pool floor -0.36 m, water level +0.05 m with an overflow notch. Rotate and scale freely; sink the skirt into the shelf.
* **ORRA-0148_FoamEdgeDecalCard** - Decal proxy: 4.0 x 1.2 m card draped 7 mm above the 0149 sand and waterline, UV 0..1 across (V = 1 landward), tileable in X. On other terrain use the same textures as a Deferred Decal (4.0 x 1.2 m) instead of this card.
* **ORRA-0149_WetShoreSand** - Swash strip: dry berm and wrack line at the top, rippled wet sand below. Falls 0.55 m over 4 m; waterline at z = -0.30, y about -0.46. ORRA-0148 drops in at the same transform.
* **ORRA-0150_FloodedPath** - Rutted earth path with standing water at z = -0.045 (up to about 0.1 m deep) and six half-sunk slabs to step on. Ends match copies of itself, not the dry path ORRA-0105.
* **ORRA-0151_PuddleRipplePlane** - Free-form puddle, about 2.5 x 1.5 m, with four frozen raindrop rings. For this mesh G is the EDGE mask (1 at the rim): use 1 - G as opacity, not as foam. No collision. Drop it into a dip or accept a 1 mm film on flat ground.
* **ORRA-0152_RunoffChute** - Slope chute: 4 m run, 0.80 m drop (1:5), eight 0.10 m steps to slow the water, 0.62 m clear width, 1.6 m overall. Next module starts at (4, 0, -0.8). Water film about 15 mm over each tread; the notes value is the level at the inlet.
* **ORRA-0153_SpringSurround** - Half-round rubble niche, 2.4 m clear, 1.5 m high, water leaves a rock cleft at z = 0.40 and spills over a sill into a basin (level -0.06 m), then out through a 0.5 m channel. The earth mound hides the wall back; sink it into a slope.
* **ORRA-0154_RiverFordStones** - Four stepping stones, tops 0.04-0.10 m below bank grade and 0.08-0.14 m above the water. Same end section as 0141/0142.
* **ORRA-0155_ReedMarshEdge** - Hummocky mud with 13 reed clumps of folded-ribbon blades (own two-sided slot M_BM_ReedBlade; put wind only on that slot). Dry edge at y = +2, bed -0.46 m at y = -2, water level z = -0.16. Reeds are part of this mesh; standalone reeds are ORRA-0186.
* **ORRA-0156_StreamGravelBed** - Bed tile for rivers wider than the 3 m stream: cobble clusters, gravel and sand lenses, one waterlogged branch. Tiles on all four sides without rotation. No own water sheet: it goes under a Water body or the harbour plane, or stays dry as a gravel bar.
* **ORRA-0157_CanalEdge** - 1.9 m wall with rounded coping, iron cramps, two timber rubbing posts, a land drain and a 0.65 m sett strip. Canal water level z = -0.50, bed about -1.7 m. Only 1.2 m of canal bed is included.
* **ORRA-0158_WaterfallSpill** - Primary = the spill: inlet sheet, one main fall and five offset strands with ragged edges, plunge pool with a foam boil. U runs down the fall in metres, G rises to 1 at the foot. Drop 3.5 m, 2.0 m wide. Add mist and spray with Niagara in Unreal.
* **ORRA-0159_MillraceSection** - No wheel included. Clear width 0.90 m, head water -0.20, tail water -0.62. Bearings take an axle of 0.06 m radius at (2.7, z = 0.45), wheel up to 2.4 m diameter and 0.80 m wide (5 cm clearance over the curved breast). Floor drops from -0.55 to -0.80, so two of these do not chain directly; masonry courses do line up. Gate is one mesh with the frame: split it if it should move.
* **ORRA-0160_WeirCrest** - 4 m of crest, 4.8 m along the flow. Crest -0.30, head water -0.18 (stream level), four rough courses down to tail water -1.12, rock toe. Chain in X for any river width; close the ends with banks or walls.

## Materials

Tile size in metres. BC is sRGB; N is DirectX (sRGB off, Normalmap); ORM is AO / Roughness / Metallic (sRGB off, Masks); `_M` files are linear masks.

| Slot | Kind | Tile | Textures |
|---|---|---|---|
| M_BM_BasaltSett | surface | 1.0 | T_BM_BasaltSett_BC.png, T_BM_BasaltSett_N.png, T_BM_BasaltSett_ORM.png |
| M_BM_CastIron | surface | 1.0 | T_BM_CastIron_BC.png, T_BM_CastIron_N.png, T_BM_CastIron_ORM.png |
| M_BM_EarthPacked | surface | 2.0 | T_BM_EarthPacked_BC.png, T_BM_EarthPacked_N.png, T_BM_EarthPacked_ORM.png |
| M_BM_FoamEdge | masked | 4.0 | T_BM_FoamEdge_BC.png, T_BM_FoamEdge_N.png, T_BM_FoamEdge_ORM.png |
| M_BM_JointGrit | surface | 1.0 | T_BM_JointGrit_BC.png, T_BM_JointGrit_N.png, T_BM_JointGrit_ORM.png |
| M_BM_LimestoneWeathered | surface | 2.0 | T_BM_LimestoneWeathered_BC.png, T_BM_LimestoneWeathered_N.png, T_BM_LimestoneWeathered_ORM.png |
| M_BM_Moss | surface | 1.0 | T_BM_Moss_BC.png, T_BM_Moss_N.png, T_BM_Moss_ORM.png |
| M_BM_PuddleFilm | water | 1.0 | T_BM_WaterRipple_N.png |
| M_BM_ReedBlade | surface | 0.5 | T_BM_ReedBlade_BC.png, T_BM_ReedBlade_N.png, T_BM_ReedBlade_ORM.png |
| M_BM_RiverPebbles | surface | 2.0 | T_BM_RiverPebbles_BC.png, T_BM_RiverPebbles_N.png, T_BM_RiverPebbles_ORM.png |
| M_BM_RiverStone | surface | 1.0 | T_BM_RiverStone_BC.png, T_BM_RiverStone_N.png, T_BM_RiverStone_ORM.png |
| M_BM_ShoreRock | surface | 2.0 | T_BM_ShoreRock_BC.png, T_BM_ShoreRock_N.png, T_BM_ShoreRock_ORM.png |
| M_BM_SiltDark | surface | 1.0 | T_BM_SiltDark_BC.png, T_BM_SiltDark_N.png, T_BM_SiltDark_ORM.png |
| M_BM_TimberWeathered | surface | 2.0 | T_BM_TimberWeathered_BC.png, T_BM_TimberWeathered_N.png, T_BM_TimberWeathered_ORM.png |
| M_BM_WaterSurface | water | 1.0 | T_BM_WaterRipple_N.png, T_BM_WaterFoam_M.png, T_BM_HarborEdgeMask_M.png |
| M_BM_WaterfallSheet | water | 2.0 | T_BM_WaterRipple_N.png, T_BM_WaterfallStreaks_M.png |
| M_BM_WetSand | surface | 2.0 | T_BM_WetSand_BC.png, T_BM_WetSand_N.png, T_BM_WetSand_ORM.png |

**Solid meshes, vertex colour `Col`:** R = wetness, G = moss, B = grime, A = random value per stone. Wetness should darken the base colour and lower
roughness. `M_BM_ReedBlade` must be two-sided. Use Two Sided Foliage shading, and put wind only on that slot.

**Water sheets, vertex colour `Col`:** R = depth (0 at the shoreline, 1 = deep), G = foam or edge mask, B = flow speed, A = unused.
UV0 is in metres with U along the current, so panning along U follows the bends.

## Unreal water recipe (not tested in the engine)

One master material with static switches, or two. Suggested split for an RTX 5070:

| Use | Shading model | Why |
|---|---|---|
| Stream, bend, ford, canal, weir pools, millrace, marsh, harbour | **Single Layer Water** | Real depth absorption, writes depth, one layer of cost. Good default for anything deeper than about 5 cm. |
| Waterfall and weir faces (`M_BM_WaterfallSheet`) | Translucent, Surface TranslucencyVolume; or Masked with dithering | Several sheets overlap. Masked is cheaper if the fall fills the screen. |
| Puddle (`M_BM_PuddleFilm`), foam card (`M_BM_FoamEdge`) | Translucent, or a Deferred Decal | Millimetre-thin film. For many puddles, a wetness mask in the ground material is cheaper than meshes. |

1. **Normals:** `T_BM_WaterRipple_N` twice: UV0 and UV0 x 0.43, panned along U at `Speed x VertexColor.B` and 0.6 of that. Blend with BlendAngleCorrectedNormals.
   Start at 0.6 strength for streams and 0.2 for still water.
2. **Colour (Single Layer Water):** start with Absorption around (0.35, 0.10, 0.08) per metre and a little Scattering for the stream; raise absorption in
   blue and green for the brown marsh and flooded path. Units and feel need tuning in the engine.
3. **Foam:** `T_BM_WaterFoam_M` (sample at UV0 x 0.5, 2 m tile) is a foam *height* with a flat histogram, and vertex G is the *coverage*:
   `Foam = smoothstep(1 - G, 1 - G + 0.22, M)`. Low G gives torn strands, high G gives closed foam. Lerp base colour to 0.7, roughness to 0.6 and opacity
   to 0.92 with it. Pan with the current. Falls: `T_BM_WaterfallStreaks_M` at UV0, softer edge (0.6), times 0.7, plus `0.18 x G` as a thin film; pan along
   +U at 3-6 m/s.
4. **Roughness** 0.03 to 0.08, **Specular** 0.255 (IOR 1.33).
5. Turn off shadow casting on water sheets. Use Lumen reflections; reserve ray-traced translucency for screenshots.
6. **Puddle:** G is an edge mask, not foam. Opacity = 1 - G.
7. **Harbour:** `T_BM_HarborEdgeMask_M` with UV0 / 8. If a UE Water body is used for the harbour, use only this mask and skip the mesh.

Splash, mist and spray are not included. Add them with Niagara at `pool_level` (0158) and at the weir toe.

## Checks

**Tool M** re-imported every FBX and compared it with the manifest. Remaining warnings:

| Check | Result | Files | Which | First message |
|---|---|---|---|---|
| `loose_geometry` | WARN | 1 | ORRA-0160_WeirCrest | 8 loose vertices, 0 loose edges |
| `pivot` | WARN | 16 | ORRA-0141_StreamBed_WaterSurface, ORRA-0142_RiverBend45_WaterSurface, ORRA-0143_Ditch_WaterSurface, ORRA-0144_Pond_WaterSurface, ORRA-0147_TidalPool_WaterSurface, ORRA-0148_FoamEdgeDecalCard, ORRA-0149_WetShoreSand_WaterSurface, ORRA-0150_FloodedPath_WaterSurface, ORRA-0152_RunoffChute_WaterSurface, ORRA-0154_RiverFord_WaterSurface, ORRA-0155_ReedMarsh_WaterSurface, ORRA-0157_CanalEdge_WaterSurface, ORRA-0158_WaterfallSpill, ORRA-0159_Millrace_WaterSurface, ORRA-0160_WeirCrest, ORRA-0160_WeirCrest_WaterSurface | origin is 0.176 m outside the bounds |
| `seam_y` | WARN | 1 | ORRA-0156_StreamGravelBed | all 188 open seam vertices lie within 1 mm of the opposite edge; 10 of 1107 capped seam vertices are more than 1 mm from the opposite edge (worst 4.9 mm): ends are closed |

The `pivot` warnings are expected: water sheets share the origin of their bed, which lies at bank grade above the water (0160: the origin is on the crest line).

Tool M skips the three water materials. They have no base colour or ORM map, so their maps are listed as `shader_maps` in the manifest and Tool L reports
those four files as unlisted. `HarborWaterOpen` is flagged as a repeated mesh: same waves on purpose, different vertex masks.

`validation/check_ford_and_hulls.py`: the ford passes (largest gap and height step are in `validation/ford_and_hulls.json`), and no collision hull fills a channel at the 17
points tested.

**Seams between different stream pieces** (`validation/check_stream_family.py`, measured on the exported FBX files):

| Outlet | Inlet | Worst gap (mm) | Worst mask difference | Result |
|---|---|---|---|---|
| ORRA-0141_StreamBedStraight | ORRA-0141_StreamBedStraight | 0.0516 | 0.0 | PASS |
| ORRA-0141_StreamBedStraight | ORRA-0142_RiverBend45 | 0.0516 | 0.008 | PASS |
| ORRA-0141_StreamBedStraight | ORRA-0154_RiverFordStones | 0.0516 | 0.0 | PASS |
| ORRA-0141_StreamBedStraight | ORRA-0158_CliffRock | 0.0516 | 0.0 | PASS |
| ORRA-0142_RiverBend45 | ORRA-0141_StreamBedStraight | 0.0515 | 0.008 | PASS |
| ORRA-0142_RiverBend45 | ORRA-0142_RiverBend45 | 0.0515 | 0.0 | PASS |
| ORRA-0142_RiverBend45 | ORRA-0154_RiverFordStones | 0.0515 | 0.008 | PASS |
| ORRA-0142_RiverBend45 | ORRA-0158_CliffRock | 0.0515 | 0.008 | PASS |
| ORRA-0154_RiverFordStones | ORRA-0141_StreamBedStraight | 0.0516 | 0.0 | PASS |
| ORRA-0154_RiverFordStones | ORRA-0142_RiverBend45 | 0.0516 | 0.008 | PASS |
| ORRA-0154_RiverFordStones | ORRA-0154_RiverFordStones | 0.0516 | 0.0 | PASS |
| ORRA-0154_RiverFordStones | ORRA-0158_CliffRock | 0.0516 | 0.0 | PASS |

**Looked at:** every primary was rendered beside the 1.75 m figure and 1 m cube and inspected. The Blender water shader is a stand-in, not the Unreal look.

## Known weak points

* 0156: large cobbles are cut open on the tile border. A lone tile shows hollow stones at its edge; it needs neighbours or a bank.
* 0157 and 0160: water sheets and beds end at the module edge. Close the open ends with other pieces.
* 0158: the cliff is only 5.2 m wide with open sides and back. Bury the sides in cliff modules. The fall is a frozen shape; motion must come from the material. Its side ledges still look blocky, and the
  water mesh has 13,000 triangles, above the 10,000 guide.
* 0157: the sloping grey planes in the preview are preview ground, not part of the asset.
* 0146: the wave shape is baked into the mesh. If the material adds its own waves, flatten it or use a plane.
* 0155: about 900 separate blades are real geometry. Fine for a few tiles; a long shoreline should use instanced foliage instead.
* 0143, 0150 and 0152 have no matching end section with other pieces, only with copies of themselves.

## Not verified

Unreal import, Nanite build, collision behaviour, water shading, frame cost, walkability of the ford with the real character, and how the pieces sit in the
actual Bellmouth landscape.

## Rebuild

    python generator.py --previews            # bpy 5.2 module
    python validation/check_stream_family.py  # cross-module seams
    python <tools>/M_fbx_validator/orra_validate.py .
    python validation/finalize_status.py      # marks passing files as validated
    python validation/make_readme.py

`generator.py` needs `orra_core.py` beside it (shared core 1.0.3, unmodified).

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0153_SpringSurround`: inside the spout niche, stone and mortar faces that lay in the same plane are now 4 mm apart. Origin, size, connection points, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: the limpets of `0147_TidalPoolRim` sit on the rock (9 to 22 mm). Origin, module size, connection points, collision and material names are unchanged.
