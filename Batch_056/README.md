# Batch_056 - Lighting and street furniture: sheltered, rain-exposed and repaired versions

Catalog rows **ORRA-1761 to 1780** (variant V4, sheltered plaza arrangement), **ORRA-2261 to 2280** (V5, rain-exposed weathered arrangement) and **ORRA-2761 to 2780** (V6, repaired historic
street installation): 60 assets and 2 companion pieces, 62 meshes. They continue the street set `ORRA-0261` to `0280` (Batch_009) and its lane and square versions (Batch_026).

None is a recoloured copy. The three groups answer three different questions:
* **V4, dry places** (arcades, halls, glass roofs): fine glass, tiles, dyed yarn, painted panels, lamps without a stone foot, things that would not survive a storm.
* **V5, open places** (quay, headland, open road): stone, slate, copper hoods, drip lips, drain slots, louvres. Paint has lifted, timber is grey, moss sits on the wet sides.
* **V6, old pieces kept in use:** sleeves, cramps set in lead, iron shoes, splints, wire staples, new boards and tiles beside old ones. Every repair answers a break that can be seen.

The set follows the project owner's concept pictures: green cast iron with glass, copper roofs and gutters, pale stone with moss, yellow and blue striped cloth, brass taps.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Where the pivot is
* **Standing pieces:** on the ground, z = 0. The front looks to -Y in Blender (Unreal: +Y).
* **Against a wall:** back at y = 0. `1768` settle and `1773` half tub stand on the ground; the others need a fixing height:

| Piece | Height of the pivot |
|---|---|
| `1766` tile shield, `2766` old shield | 1.55 m |
| `2266` quarter hood | 1.6 m |
| `2264` goose neck | 2.7 m or higher |

* **Under a ceiling or a hook:** `1763`, `1764`, `2263`, `2763`, `2764`. They hang below the pivot; leave 2.2 m clear under the lowest point where people walk.
* **On a table or a sill:** `1765`, `1767`, `2265`, `2267`, `2765`, `2767`: centre of the base.
* **Lines:** `1777` and `2777` start at the foot of the first post and run along +X; `2277` is a triangle round its middle.

## Pieces that go together
* **Bells:** put `StormBell_Bell` on the `bell` point of `StormBell_LouvreTurret`, and `OldPier_Bell` on the `bell` point of `OldPier_IronBellFrame`. Both swing round local X.
* **Benches 2269:** the S-shaped bench has the points `end a` and `end b`; several in a row make a wave along a sea front.
* **Bench 2769** has the arc of the other round benches of the set: the centre is 2.03 m in front of the pivot.
* **Rain:** `2270` has a `drain`, `2273` and `2278` a `spill` point. That is where a water effect or a gutter piece of Batch_054 can start. `2272` needs a pipe at `water_in`.

## Light
Flames are emissive (`M_BM_LampGlow`), and every lamp has one or more `light` points in the manifest (`snap.connections`) for a warm point light. The milk glass of `1764`, `2764` and others
(`M_BM_OpalGlass`) glows weakly by itself (emissive about 1.1), so that it does not look dead by day. Flames do not flicker by themselves.

## Sizes
| Row | Sheltered (V4) | Rain-exposed (V5) | Repaired (V6) |
|---|---|---|---|
| 61 Street lamp | two baskets on three feet, 2.56 m | four legs, copper hat, 3.5 m | sleeved old post, new crook, 3.45 m |
| 62 Low light | iron lattice, 0.89 m | stone rings, 0.93 m | cracked stone, new brass head, 0.98 m |
| 63 Hanging lantern | three on an oak bar | under a copper bell | tin and amber panes, on a rope |
| 64 Glass lamp | milk-glass bowl on chains | goose neck with glazed hat | leaded panes, no two alike |
| 65 Oil lamp | pleated linen shade | heavy foot, guard wires | new tin tank, wired glass |
| 66 Wall light | tiled shield, two glasses | quarter-round copper hood | riveted copper, new arm |
| 67 Candle | mirror between turned posts | small clay house | saucer held with staples |
| 68 Bench | settle with panels, 2.42 m | split log on stones, 2.07 m | one iron end, one oak end, 1.86 m |
| 69 Round bench | half ring with a back, 4.45 m | S of stone slabs, 5.8 m | cramped slabs, brick leg, 3.05 m |
| 70 Shelter | glass roof, both sides, 3.9 x 2.5 m | stone hut, 3.0 x 1.7 m | old frame, new feet and tiles, 3.5 x 1.8 m |
| 71 Table | round, four curved benches | slate on stone feet | new boards on old trestles |
| 72 Drinking water | glazed urn, two taps | hutch with its own gutter | old hand pump, split bowl |
| 73 Planter | half tub with tiles, ferns | rain garden with a spout | trough with an oak end |
| 74 Tall pot | footed urn, hanging ivy | three salt-glazed rings | jar with staples and a band |
| 75 Notices | folding screen | glazed case, stone posts | old board in iron shoes |
| 76 Signs | ring with six tablets | stone pillar, copper arrows | splinted post, four odd arms |
| 77 Washing | winch line, 3.8 m | triangle of driftwood posts | spliced ropes, new foot, 4.2 m |
| 78 Shade | cloth that slides on wires | copper funnel on one column | patched sail on four masts |
| 79 Drying | dyed yarn | kelp on crossed poles | herbs on an old cart wheel |
| 80 Clock and bell | two dials on a column | storm bell in a louvred shaft | bell on the stump of a gate pier |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1761_ArcadeLamp_TwoBaskets | primary | 0.84 x 0.6 x 2.56 | one-off | 11,540 | 4 | centre between the three feet, on the ground |
| ORRA-1762_BollardLight_IronLattice | primary | 0.38 x 0.38 x 0.89 | one-off | 5,258 | 3 | centre on the ground |
| ORRA-1763_PorchLanterns_ThreeOnYoke | primary | 0.92 x 0.18 x 1.02 | one-off | 9,566 | 1 | on the ceiling or under the crown of an arch; everything hangs below |
| ORRA-1764_BowlLamp_MilkGlass | primary | 0.62 x 0.63 x 0.97 | one-off | 16,556 | 2 | on the ceiling; the lamp hangs down |
| ORRA-1765_TeaLamp_PleatedShade | primary | 0.27 x 0.27 x 0.4 | one-off | 6,384 | 2 | centre of the base |
| ORRA-1766_TileShield_TwoGlasses | primary | 0.33 x 0.17 x 0.47 | one-off | 3,076 | 2 | on the wall face (y = 0), street side to -Y, middle of the lower edge; fix it at 1.55 m |
| ORRA-1767_MirrorCandle_TurnedPosts | primary | 0.26 x 0.17 x 0.29 | one-off | 3,024 | 3 | centre of the base; the mirror looks to -Y |
| ORRA-1768_ArcadeSettle_PanelBack | primary | 2.53 x 0.59 x 1.37 | one-off | 9,960 | 4 | on the ground at the wall, middle; the front looks to -Y |
| ORRA-1769_HalfRing_HighBack | primary | 4.65 x 2.25 x 1.03 | one-off | 19,340 | 20 | centre of the half ring on the ground; it opens to -Y |
| ORRA-1770_GlassStop_BothSides | primary | 3.94 x 2.55 x 3.05 | one-off | 56,032 | 8 | centre on the ground; people sit on both sides |
| ORRA-1771_RingTable_FourBenches | primary | 2.46 x 2.46 x 0.76 | one-off | 9,840 | 15 | centre of the table on the ground |
| ORRA-1772_UrnStand_CupRail | primary | 0.86 x 0.86 x 1.65 | one-off | 14,828 | 5 | centre on the ground; the taps look to -Y |
| ORRA-1773_HalfTub_TiledFerns | primary | 1.19 x 0.65 x 0.89 | one-off | 35,375 | 1 | on the ground at the wall or pier, middle of the flat side; the round side looks to -Y |
| ORRA-1774_FootedUrn_HangingIvy | primary | 0.96 x 0.84 x 1.43 | one-off | 26,787 | 5 | centre on the ground |
| ORRA-1775_FoldingBoard_ThreeLeaves | primary | 2.03 x 0.33 x 1.67 | one-off | 10,626 | 3 | centre on the ground; the front looks to -Y |
| ORRA-1776_RingPost_SixTablets | primary | 1.31 x 1.32 x 3.13 | one-off | 12,152 | 4 | centre on the ground |
| ORRA-1777_CrankLine_CastPosts | primary | 4.17 x 1.06 x 2.44 | one-off | 25,512 | 7 | foot of the first post on the ground; the lines run along +X, 3.8 m |
| ORRA-1778_WaveCanopy_SlidingCloth | primary | 4.59 x 3.39 x 3.09 | one-off | 20,478 | 10 | centre on the ground |
| ORRA-1779_YarnRack_DyedHanks | primary | 2.5 x 0.91 x 1.96 | one-off | 91,316 | 1 | centre on the ground; the poles run along X |
| ORRA-1780_PillarClock_TwoFaces | primary | 0.84 x 0.84 x 4.06 | one-off | 12,348 | 6 | centre on the ground; the dials look to -Y and +Y |
| ORRA-2261_RainHatLamp_FourLegs | primary | 0.92 x 0.92 x 3.65 | one-off | 7,072 | 7 | centre of the stone on the ground |
| ORRA-2262_LouvreBollard_Stone | primary | 0.43 x 0.43 x 1.09 | one-off | 4,480 | 3 | centre on the ground |
| ORRA-2263_StormLantern_BellHood | primary | 0.34 x 0.34 x 0.74 | one-off | 7,780 | 3 | on the hook; the lantern hangs down |
| ORRA-2264_GooseNeck_ReflectorHat | primary | 0.45 x 0.96 x 0.45 | one-off | 6,808 | 4 | on the wall face (y = 0), street side to -Y, middle of the wall plate; fix it at 2.7 m or higher |
| ORRA-2265_DeckLantern_Weighted | primary | 0.23 x 0.23 x 0.42 | one-off | 4,632 | 3 | centre of the base |
| ORRA-2266_QuarterHood_DripLip | primary | 0.35 x 0.24 x 0.54 | one-off | 2,120 | 2 | on the wall face (y = 0), street side to -Y, middle of the lower edge of the plate; fix it at 1.6 m |
| ORRA-2267_SillHouse_OutdoorCandle | primary | 0.17 x 0.17 x 0.29 | one-off | 3,320 | 3 | centre of the base on the sill; the opening looks to -Y |
| ORRA-2268_LogBench_DrainCut | primary | 2.07 x 0.55 x 0.56 | one-off | 4,498 | 3 | centre on the ground; people sit to both sides, the low rim is at +Y |
| ORRA-2269_SerpentineBench_DrainSlots | primary | 5.74 x 2.24 x 0.61 | one-off | 15,864 | 29 | middle of the S on the ground |
| ORRA-2270_WaitingHut_StoneSlate | primary | 3.34 x 2.47 x 3.2 | one-off | 52,420 | 7 | centre on the ground; the open side looks to -Y, the road |
| ORRA-2271_StoneTable_SlateTop | primary | 1.9 x 1.99 x 0.81 | one-off | 11,124 | 11 | centre of the table on the ground |
| ORRA-2272_CupHutch_DripGutter | primary | 0.98 x 0.79 x 2.11 | one-off | 13,880 | 7 | centre of the stone on the ground; the tap looks to -Y |
| ORRA-2273_RainPlanter_SpillSpout | primary | 2.01 x 1.41 x 1.46 | one-off | 13,356 | 5 | centre on the ground; the spout looks to -Y |
| ORRA-2274_TowerPot_SaltGlaze | primary | 0.73 x 0.68 x 1.52 | one-off | 16,012 | 4 | centre on the ground |
| ORRA-2275_NoticeCase_CopperHood | primary | 2 x 0.62 x 2.43 | one-off | 9,384 | 7 | centre on the ground; the glass looks to -Y |
| ORRA-2276_StonePillar_CopperArrows | primary | 1.46 x 1.09 x 2.9 | one-off | 11,384 | 11 | centre on the ground |
| ORRA-2277_SilverPosts_TriangleLine | primary | 3.4 x 2.98 x 2.41 | one-off | 18,294 | 6 | middle of the triangle on the ground |
| ORRA-2278_FunnelCanopy_RainColumn | primary | 3.25 x 3.25 x 3.12 | one-off | 16,804 | 6 | centre of the column on the ground; the spout looks to -Y |
| ORRA-2279_KelpRack_Trestles | primary | 2.76 x 1.74 x 1.69 | one-off | 49,746 | 6 | centre on the ground; the bars run along X |
| ORRA-2280_StormBell_LouvreTurret | primary | 1.2 x 1.2 x 4.51 | one-off | 22,008 | 3 | centre on the ground; the rope hangs at -Y |
| ORRA-2280_StormBell_Bell | companion | 0.35 x 0.35 x 0.32 | one-off | 5,248 | 1 | bearing of the bell; swing it about the X axis |
| ORRA-2761_OldLamp_SleevedPost | primary | 1.13 x 0.84 x 3.6 | one-off | 7,248 | 5 | centre of the stone on the ground; the crook reaches to +X |
| ORRA-2762_OldBollard_NewHead | primary | 0.42 x 0.44 x 1.11 | one-off | 5,556 | 2 | centre on the ground |
| ORRA-2763_PatchedLantern_TinPane | primary | 0.19 x 0.19 x 0.57 | one-off | 6,220 | 3 | on the hook; the lantern hangs down |
| ORRA-2764_LeadedPendant_MixedPanes | primary | 0.39 x 0.39 x 0.78 | one-off | 6,124 | 2 | on the ceiling hook; the lamp hangs down |
| ORRA-2765_MendedLamp_NewTank | primary | 0.16 x 0.15 x 0.34 | one-off | 6,020 | 4 | centre of the base |
| ORRA-2766_RivetedShield_NewArm | primary | 0.31 x 0.22 x 0.5 | one-off | 2,080 | 2 | on the wall face (y = 0), street side to -Y, middle near the lower tip; fix it at 1.55 m |
| ORRA-2767_StapledSaucer_Candle | primary | 0.2 x 0.16 x 0.12 | one-off | 2,382 | 3 | centre of the base |
| ORRA-2768_SlatBench_OddEnds | primary | 1.86 x 0.63 x 0.85 | one-off | 8,172 | 4 | on the ground, middle of the seat length; the front looks to -Y |
| ORRA-2769_CrampedArc_BrickLeg | primary | 3 x 0.92 x 0.56 | one-off | 7,884 | 9 | middle of the bench on the ground, on its centre line; people look to -Y, where the centre of the arc is 2.03 m away |
| ORRA-2770_OldShelter_PartNewTiles | primary | 3.7 x 1.97 x 3.12 | one-off | 36,404 | 15 | centre on the ground; the open side looks to -Y |
| ORRA-2771_OldTrestles_NewBoards | primary | 2.12 x 1.73 x 0.77 | one-off | 7,128 | 7 | centre of the table on the ground |
| ORRA-2772_PumpStand_CrampedBowl | primary | 1.37 x 0.87 x 1.57 | one-off | 8,888 | 6 | centre of the stone slab on the ground; pump on the left |
| ORRA-2773_StrappedTrough_OakEnd | primary | 1.5 x 0.62 x 0.84 | one-off | 15,422 | 3 | centre on the ground; the long side looks to -Y |
| ORRA-2774_StapledJar_CopperBand | primary | 0.62 x 0.62 x 1.4 | one-off | 19,814 | 4 | centre on the ground |
| ORRA-2775_NoticeFrame_ShoedPosts | primary | 1.89 x 0.96 x 2.32 | one-off | 13,618 | 6 | centre on the ground; the sheets look to -Y |
| ORRA-2776_SplintedPost_MixedArms | primary | 1.41 x 1.27 x 2.9 | one-off | 6,730 | 7 | centre of the post on the ground |
| ORRA-2777_OldPosts_SplicedRope | primary | 5.41 x 0.8 x 2.33 | one-off | 24,492 | 5 | foot of the first post on the ground; the lines run along +X, 4.2 m |
| ORRA-2778_PatchedSail_OldMasts | primary | 5.28 x 4.12 x 3.4 | one-off | 17,948 | 12 | centre on the ground |
| ORRA-2779_CartwheelRack_Hanging | primary | 1.57 x 1.13 x 2.51 | one-off | 17,278 | 4 | foot of the post on the ground; the arm reaches to +X |
| ORRA-2780_OldPier_IronBellFrame | primary | 0.96 x 0.72 x 3.08 | one-off | 20,148 | 5 | centre of the pier on the ground; the rope hangs at -Y |
| ORRA-2780_OldPier_Bell | companion | 0.3 x 0.3 x 0.36 | one-off | 5,336 | 1 | bearing of the bell; swing it about the X axis |

### Notes per asset

* **ORRA-1761_ArcadeLamp_TwoBaskets**: Movable wrought lamp for arcades and halls from 3 m clear height: three forged feet without a stone, twisted stem, two lanterns standing in iron baskets, 2.56 m high, 0.83 m across. It has no weight below, so keep it out of the wind; outside take ORRA-0261 or 2261.
* **ORRA-1762_BollardLight_IronLattice**: Cast bollard light in green iron for the edge of an arcade or a lawn, 0.89 m high, 0.38 m wide: the light falls through a riveted lattice and draws a pattern on the paving. Stands in rows, 2 to 3 m apart. The stone bollard for open ground is ORRA-0262.
* **ORRA-1763_PorchLanterns_ThreeOnYoke**: Three small lanterns at different heights on an oak bar, hung from one hook with two ropes: 0.95 m wide, 1.02 m from the hook to the lowest point. For arcade bays and porches of 3 m and more. Single lanterns for the hand are ORRA-0263.
* **ORRA-1764_BowlLamp_MilkGlass**: Open bowl of milky glass on three brass chains, 0.62 m wide, 0.98 m high in all. Lights the ceiling and sends soft light down, for halls, libraries and covered markets. Hang it so that the bowl stays 2.2 m or more above the floor. `M_BM_OpalGlass` is a weakly glowing opaque slot (emissive about 1.1, warm); put the point light above the bowl at `light`.
* **ORRA-1765_TeaLamp_PleatedShade**: Table lamp for tea tables under an arcade, 0.40 m high: brass foot and oil tank, glass chimney, pleated linen shade of 0.26 m. The shade throws the light on the table. It would not survive wind or rain; outside use ORRA-0265 or 2265.
* **ORRA-1766_TileShield_TwoGlasses**: Wall light for passages with plastered walls: a shield of slate-blue and white glazed tiles in a green iron arch, 0.33 x 0.47 m, two candles in glass cups on a forged arm. Tiles wipe clean and throw the light back. Reaches 0.17 m into the way.
* **ORRA-1767_MirrorCandle_TurnedPosts**: Candle in front of a small round mirror, turned oak, 0.29 m high, base 0.26 x 0.17 m. The mirror tilts between two posts and doubles the light, for a window that looks into an arcade. `M_BM_MirrorSilvered` is a metallic slot with low roughness; it only reflects what the renderer offers (reflection capture or Lumen).
* **ORRA-1768_ArcadeSettle_PanelBack**: High-backed settle for a covered walk, 2.42 m long, 0.57 m deep, back 1.37 m high with six painted panels, seat 0.45 m high for four people. The back is flat and goes against the wall. Painted joinery needs a dry place; `M_BM_PaintedTimber_DeepGreen` shows bare wood where the paint is worn.
* **ORRA-1769_HalfRing_HighBack**: Half ring of stone seat with a back that keeps the wind off, 4.45 m across, seat 0.455 m high and 0.42 m deep, back 1.03 m. Ends in two piers with stone knobs. Seats about ten round a fire bowl, a well or a story teller; the low open quarter ring is ORRA-0269.
* **ORRA-1770_GlassStop_BothSides**: Waiting stand for the middle of a square or between two tram tracks: green iron posts and brackets, curved glass roof of 3.9 x 2.5 m, two benches back to back with a glazed wind screen between them, seats for ten. Front edge of the roof 2.37 m above the ground, underside of the two lanterns 2.0 m. Copper gutters run along both sides. The glass needs the translucent material. The boarded shelter for a roadside is ORRA-0270.
* **ORRA-1771_RingTable_FourBenches**: Round courtyard table with four curved benches on one cast frame, 2.5 m across the benches, table 1.32 m wide and 0.755 m high, seats 0.456 m. Seats eight; the gaps of 0.35 m between the benches let people step in. For a dry court under a tree or a glass roof; the plank table with straight benches is ORRA-0271.
* **ORRA-1772_UrnStand_CupRail**: Drinking water from a glazed urn on a stone stand, 1.57 m high, two brass taps at 0.98 m, nine cups on a rail, drip grate round the foot of the urn. The urn is filled by hand, so it needs no pipe and may stand in the middle of a covered square. For piped water take ORRA-0272.
* **ORRA-1773_HalfTub_TiledFerns**: Half-round planter for the foot of a wall or a pier, 1.19 x 0.6 m, 0.50 m high: slate-blue and white glazed tiles between stone rims, planted with ferns, ivy and leafy plants that do without sun. The flat back goes against the wall. For open places take the stone trough ORRA-0273.
* **ORRA-1774_FootedUrn_HangingIvy**: Footed urn with ribs and two handles in leaf-green glaze, on two square stones, rim at 0.97 m, planted with a fern and hanging ivy to about 1.45 m. For arcades and stair halls where nothing knocks against it: the foot is only 0.15 m thick. The straight jar for open streets is ORRA-0274.
* **ORRA-1775_FoldingBoard_ThreeLeaves**: Folding notice screen in three leaves, 2.0 m long as it stands, 0.31 m deep, 1.67 m high, sheets on both sides. Moved about in a covered walk or a hall; the zigzag keeps it upright. No readable text: replace `M_BM_NoticePaper` for real notices. For the street take the roofed board ORRA-0275.
* **ORRA-1776_RingPost_SixTablets**: Signpost for the middle of a covered square: cast post with an iron ring of 1.26 m, from which six pointed tablets hang on chains, 3.03 m high, underside of the tablets 2.27 m. The point of each tablet shows left or right along the ring; turn the whole post, or swap the picture plates, to fit the place. Pictures only, no words. The post with fixed boards is ORRA-0276.
* **ORRA-1777_CrankLine_CastPosts**: Washing lines for a paved court: two green cast posts 3.8 m apart, two ropes over brass wheels to a small winch with ratchet, so the line can be let down to hang the cloths and wound up again. Line at 2.17 m, cloths end above 0.9 m. Cloth does not move and has no collision. Oak posts for a garden are ORRA-0277.
* **ORRA-1778_WaveCanopy_SlidingCloth**: Courtyard shade that slides: striped cloth hung in waves on rods, with brass rings on three wires between green iron posts, 4.2 x 3.0 m, 3.0 m high, lowest point of the cloth 2.57 m. A cord on one post draws it open or shut; here it covers three quarters. Not for windy or rainy places: it holds water in the waves. Four posts, open on all sides. The fixed sail is ORRA-0278, the rain canopy 2278.
* **ORRA-1779_YarnRack_DyedHanks**: Drying rack of a dye works or a weaver, kept under an arcade because sun and rain spoil the colours: three poles on two oak trestles, 39 hanks of yarn in red clay, ochre, slate blue, moss green and undyed, one length of cloth and a tub, 2.5 x 0.93 m, 1.94 m high. The whole rack is one solid block for collision. The rack for herbs and food is ORRA-0279.
* **ORRA-1780_PillarClock_TwoFaces**: Street clock on a green cast column, two dials of 0.63 m, copper hood, small lantern on top, 3.94 m high; underside of the clock 2.65 m. For the crossing of two arcades or a tram stand. The hands are part of the mesh and stand at twelve past ten; the dial has twelve strokes and no figures. The bell for shift changes is ORRA-0280.
* **ORRA-2261_RainHatLamp_FourLegs**: Street lamp for open quays and rainy squares: four splayed iron legs on a stone, a lantern under a copper hat 0.85 m wide that keeps rain off the glass, 3.51 m high. The green paint has lifted and rust shows (`M_BM_IronPaintRusted`). Body height below the hat is clear. The sheltered lamp is ORRA-1761.
* **ORRA-2262_LouvreBollard_Stone**: Bollard light of stone rings for wet ground, 0.93 m high, 0.43 m wide at the foot: light comes out between five sloping rings that shed rain, amber glass behind them. Moss on the cap and foot, an iron hoop round the shaft. Collision is a solid column. The iron one for dry places is ORRA-1762.
* **ORRA-2263_StormLantern_BellHood**: Hanging lantern for the rain: the glass sits deep inside a bell of brown copper 0.34 m wide, guard wires round it, 0.74 m from the hook. For ship sides, gate arches and lanes. Swing it in the game by turning it round the pivot. For dry porches take ORRA-1763.
* **ORRA-2264_GooseNeck_ReflectorHat**: Goose-neck lamp on a wall for loading doors and quays: bent iron arm, green glazed hat of 0.44 m, white inside so that it throws the light down, glass globe behind guard wires. Reaches 0.96 m from the wall, lowest point 0.22 m below the plate. The bowl for halls is ORRA-1764.
* **ORRA-2265_DeckLantern_Weighted**: Squat lantern with a heavy cast foot for tables and steps in the open, 0.42 m high with the handle up, foot 0.23 m wide: it does not tip in wind. Amber glass behind guard wires, double copper cap that lets smoke out and keeps rain off. For the covered tea table take ORRA-1765.
* **ORRA-2266_QuarterHood_DripLip**: Wall light for house fronts that face the rain: quarter-round copper hood with a drip lip, 0.36 m wide, a glass lamp under it on a small bracket, 0.54 m high, 0.26 m deep. The hood keeps drops off the hot glass and off the wall. The tiled one for passages is ORRA-1766.
* **ORRA-2267_SillHouse_OutdoorCandle**: Candle in a small stoneware house for the outer window sill, 0.21 x 0.17 m, 0.29 m high: roof and three walls keep the flame dry, the smoke leaves through the little chimney. The arched opening looks to the lane. For the dry side of the window take ORRA-1767.
* **ORRA-2268_LogBench_DrainCut**: Bench from one split log on two stones for the open shore, 2.07 m long, seat 0.46 m high and 0.46 m deep. Two grooves in the top lead the rain to the ends, iron straps hold the log against storm waves. No paint; the wood is grey from salt. The painted settle for arcades is ORRA-1768.
* **ORRA-2269_SerpentineBench_DrainSlots**: Bench of stone slabs in an S for an open square or a sea front, 5.8 m long over all, seat 0.465 m high and 0.52 m deep, no back: people look both ways. Lead-lined slots over the supports let rain run off. Set several in a row; the ends are plain. The sheltered half ring is ORRA-1769.
* **ORRA-2270_WaitingHut_StoneSlate**: Waiting hut for an exposed road: walls of stone 0.34 m thick on three sides, slate roof with lead ridge, copper gutter and rain pipe, a window to the back, bench for four, 3.0 x 1.7 m, ridge 3.10 m. Way in 2.32 m wide, 2.14 m clear under the beam. Rain drains to the front right (`drain`). The glass stop for squares is ORRA-1770.
* **ORRA-2271_StoneTable_SlateTop**: Table for a rainy court: slate slabs on two stone feet, each half falling 12 mm to its side so that water runs off, 1.90 x 0.86 m, 0.765 m high. Two stone benches with timber slats, 1.62 m, seat 0.426 m. Everything is too heavy to move. The wooden one for dry courts is ORRA-1771.
* **ORRA-2272_CupHutch_DripGutter**: Water stand in a small hutch: tap over a drained stone, five brass cups upside down on a shelf, copper roof with its own gutter, 0.94 m wide, 2.02 m high. The hutch keeps rain and leaves out of the cups. Tap 1.25 m, stone 1.0 m high. It needs a pipe from below. The open urn stand for arcades is ORRA-1772.
* **ORRA-2273_RainPlanter_SpillSpout**: Rain garden in stone slabs, 1.80 x 0.80 m, rim 0.52 m: take the water of a rain pipe into it, plants and gravel hold it back, the rest leaves by the lead spout onto a splash stone. Planted with reeds, river grass, dock and creeping leaves; the planting stands up to 1.35 m. Water is not part of the mesh; `spill` is the place for a drip effect. The dry-side planter is ORRA-1773.
* **ORRA-2274_TowerPot_SaltGlaze**: Square planter tower of three salt-glazed clay rings on a stone, 0.51 m wide, rim at 0.97 m, drain spouts at the foot, a raised wave line on each ring. Frost and spray do not hurt this glaze; it stands in the open. Planted low against wind, about 1.45 m with leaves. The rings are separate shapes, but one mesh. The footed urn for sheltered places is ORRA-1774.
* **ORRA-2275_NoticeCase_CopperHood**: Notice case for the open street: glazed doors in front of the sheets, stone posts instead of wood in the ground, copper hood that throws the rain to front and back, 2.0 m wide over the hood, 2.26 m high. The doors are fixed in the mesh. The folding board for halls is ORRA-1775.
* **ORRA-2276_StonePillar_CopperArrows**: Signpost of stone drums for open headlands and quays, 2.79 m high, with five copper arrows at 1.92 m and above, pictures raised on both sides, no words. Iron hoops hold the arrows, so they can point anywhere: turn the whole post or edit the arrow angles in the generator. It needs no paint. The hanging tablets for covered squares are ORRA-1776.
* **ORRA-2277_SilverPosts_TriangleLine**: Washing place on the open shore: three driftwood posts set between stones, a rope from post to post, 3.0 m apart, 2.17 m high, line at 1.98 m. The cloths lean with the wind to the inside or outside of the triangle; they do not move and have no collision. In a windy place this stands better than one long line. The winch line for courts is ORRA-1777.
* **ORRA-2278_FunnelCanopy_RainColumn**: Rain canopy on one column, 3.2 x 3.2 m: the copper roof slopes inwards like a funnel, the hollow iron column is the rain pipe and pours onto a splash stone (`spill`). Eaves 2.92 m, lowest ribs near the column 2.3 m, two small lanterns under the roof. Put several side by side for a rainy market. The sliding cloth for courts is ORRA-1778.
* **ORRA-2279_KelpRack_Trestles**: Drying rack for kelp on the open beach: three pairs of crossed poles, tied with rope and held by beach stones, five bars, 110 blades of brown weed, 2.76 x 1.6 m, 1.63 m high. The poles stand by their spread, no post is dug in, so it can be moved with the tide line. The yarn rack for arcades is ORRA-1779.
* **ORRA-2280_StormBell_LouvreTurret**: Storm bell in a stone shaft for quays and headlands: louvres on all four sides let the sound out and keep spray off the bell, copper roof, rope to 1.15 m, 4.39 m high, 0.92 m square at the foot. The bell is its own mesh (ORRA-2280 bell) and hangs at `bell`, 3.02 m above the ground. The clock for arcades is ORRA-1780.
* **ORRA-2280_StormBell_Bell**: Bell of the storm turret ORRA-2280, attach it at `bell`. A swing of 25 degrees to each side stays clear of the louvres.
* **ORRA-2761_OldLamp_SleevedPost**: Old cast lamp post, broken at 1.6 m and mended: two iron half shells bolted over the break, a new upper shaft and a new green crook with one hanging lantern, 3.45 m high, 0.70 m reach. The foot keeps its lifted paint and two hoops over a crack. For old lanes; whole posts are ORRA-0261 and 0761.
* **ORRA-2762_OldBollard_NewHead**: Old stone bollard, worn round and cracked, held by two iron hoops and two cramps set in lead; the lantern head on it is new brass with a copper roof, one pane is amber because no clear one was at hand. 0.98 m high, 0.42 m wide. Good at gate corners in old courts. The new iron one is ORRA-1762.
* **ORRA-2763_PatchedLantern_TinPane**: Small lantern that has been mended for years: one pane replaced by punched tin (front, light comes through the holes), one by amber glass, a new wooden floor tied on with wire, a rope in place of the chain; 0.57 m from the hook. `M_BM_LampGlow` in the holes is emissive. The trio of new lanterns is ORRA-1763.
* **ORRA-2764_LeadedPendant_MixedPanes**: Hanging lamp of leaded panes, 0.42 m wide, 0.79 m from the ceiling. Over the years clear panes were replaced with what was there: amber, milky white, two with sheet iron. Two wires hold the drum together. No two sides are the same, so turn copies to show different ones. The milk-glass bowl is ORRA-1764.
* **ORRA-2765_MendedLamp_NewTank**: Oil lamp with an old brass foot, a new tank soldered from a tin can, a cracked glass held with copper wire and a tin mirror behind the flame, 0.345 m high. For work benches, stalls and stairs. The whole one is ORRA-0265, the one with the shade ORRA-1765.
* **ORRA-2766_RivetedShield_NewArm**: Old copper wall light, 0.31 x 0.50 m: the torn corner has a riveted patch, the lost arm was replaced by a plain iron one, the glass is an open shell from another lamp. Reaches 0.23 m into the way. The tiled shield is ORRA-1766, the rain hood 2266.
* **ORRA-2767_StapledSaucer_Candle**: Night candle for a window sill: a glazed saucer broken in three and held with wire staples, a wire rim with a finger loop, a tin holder soldered from scrap. 0.20 m with the loop, 0.125 m high with the flame. The mirror stand is ORRA-1767, the house for outside 2267.
* **ORRA-2768_SlatBench_OddEnds**: Park bench that lost one iron end: the left end is the old cast one with a strap over a crack, the right end is a new oak frame, one seat slat and half a back slat are new. 1.86 m long, seat 0.45 m, back 0.80 m high. The cracks of the wood run through grey slats only. Whole benches are ORRA-0268 and 1768.
* **ORRA-2769_CrampedArc_BrickLeg**: Old stone bench on an arc, 3.05 m long, seat 0.45 m high and 0.46 m deep: one slab is broken in two and cramped with lead-set iron, one is new and paler, one leg was rebuilt in brick with a slate on top. Same arc as a quarter of a 4 m round square. Whole ones are ORRA-0269 and 1769.
* **ORRA-2770_OldShelter_PartNewTiles**: Old roadside shelter kept standing: posts cut above the rot and set on new oak feet, one rafter, some battens and a third of the clay tiles are new, one board of the back is missing, the bench rests on stone and brick. 3.5 x 1.8 m under the roof, 2.08 m clear under the front beam. The stone hut is ORRA-2270, the glass stop 1770.
* **ORRA-2771_OldTrestles_NewBoards**: Yard table that kept its grey trestles and got four new oak boards; the fifth is old. A long bench on mended legs stands in front (one new leg), three sawn logs as stools behind. Table 2.1 x 0.78 m, 0.745 m high, seats 0.42 to 0.46 m. One mesh. The round table is ORRA-1771, the slate one 2271.
* **ORRA-2772_PumpStand_CrampedBowl**: Old hand pump beside a drinking bowl: the pump pipe has a bolted strap and two hoops over a crack, the handle a new grip, the split bowl is held by two iron cramps set in lead, a tin cup hangs on a chain. 1.36 m wide, 1.49 m high, bowl rim 0.71 m. The handle is fixed in the mesh. The urn stand is ORRA-1772.
* **ORRA-2773_StrappedTrough_OakEnd**: Old water trough used as a planter: the right end broke off and was replaced by three oak boards, pulled tight by four iron rods along the sides; a crack in front is cramped. 1.5 x 0.57 m, rim 0.51 m, planted with leafy plants up to 0.75 m. For farm courts and side lanes. The tiled planter is ORRA-1773, the rain garden 2273.
* **ORRA-2774_StapledJar_CopperBand**: Tall clay jar that was too good to throw away: wire staples along a crack, a lost piece filled with grey clay, a copper band under the neck, one handle gone. 1.07 m to the rim, 0.57 m wide, planted with a small shrub to about 1.4 m. Mended side to -Y. The square tower is ORRA-2274, the footed urn 1774.
* **ORRA-2775_NoticeFrame_ShoedPosts**: Old notice board with new feet: the posts were rotten at the ground, now they stand in iron shoes on two stones, 0.13 m clear of the wet. Three new boards, a batten across the back, hoops round a split post, new shakes on the right third of the little roof. 1.9 m wide over the roof, 2.24 m high. The sheets carry no readable text (`M_BM_NoticePaper`). The case with glass is ORRA-2275.
* **ORRA-2776_SplintedPost_MixedArms**: Old signpost, broken at 1.1 m and splinted with two oak planks, bolts and rope; stones wedge the foot. The four arms come from different years: one plain and strapped, one new, one grey with a round end, one painted cream. Pictures instead of words, on both sides, 2.79 m high, lowest arm at 1.92 m. For path forks near farms. The stone pillar is ORRA-2276.
* **ORRA-2777_OldPosts_SplicedRope**: Old washing place that was mended instead of replaced: the far post has a new foot, the near one a prop with a stone, one cross arm is new, both ropes are spliced from two pieces, a forked pole lifts the middle. Posts 4.2 m apart, lines at about 2.0 m. Cloths do not move and have no collision. The winch line is ORRA-1777.
* **ORRA-2778_PatchedSail_OldMasts**: Shade from a worn sail with five sewn patches, on four spars that do not match (one new, one from a painted boat), stayed with ropes to pegs. 3.6 x 2.8 m between the masts, 5.6 x 4.6 m with the pegs, lowest point of the sail 2.48 m. The ropes at the corners are a tripping place, keep paths clear of them. No collision on the cloth. The sliding canopy is ORRA-1778.
* **ORRA-2779_CartwheelRack_Hanging**: Drying rack from an old cart wheel: hung flat on three ropes from a new oak arm, eleven bunches of herbs and grass tied to the rim. One spoke is missing, one is new. 1.43 m from the post to the rim edge, 2.42 m high, wheel 1.05 m wide at 1.62 m, bunches down to 1.15 m. The wheel is fixed in the mesh. The kelp rack is ORRA-2279, the yarn rack 1779.
* **ORRA-2780_OldPier_IronBellFrame**: Shift bell on the stump of an old gate pier: the pier is mended with brick at one corner and with cramps, half of its cap stone is new; a riveted iron frame with an oak beam and a small copper cap carries the bell. 2.98 m high, 0.96 m wide, rope to 1.0 m. The bell is its own mesh (ORRA-2780 bell) and hangs at `bell`, 2.60 m above the ground. The storm turret is ORRA-2280.
* **ORRA-2780_OldPier_Bell**: Bell of the mended pier ORRA-2780, 0.29 m wide, with a hairline crack at the mouth. Attach it at `bell`. A swing of 25 degrees to each side stays clear of the frame.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_AmberGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_AwningStriped | 1.0 | 1024 px |  |
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CandleWax | 0.25 | 256 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile_Replaced | 1.0 | 1024 px | 1.28 x 0.98 x 0.82, everywhere |
| M_BM_ClothStriped | 1.0 | 1024 px |  |
| M_BM_CopperPipe | 0.5 | 512 px |  |
| M_BM_CopperPipe_SheetBrown | 0.5 | 512 px | 0.8 x 0.68 x 0.62, everywhere |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GlazedCeramic_LeafGreen | 0.5 | 1024 px | 0.8 x 1.02 x 0.58, everywhere |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_HarborCopperPatina | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen_Black | 1.0 | 1024 px | 0.52 x 0.4 x 0.42, everywhere |
| M_BM_IronPaintRusted | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeadSheet | 1.0 | 1024 px |  |
| M_BM_LeatherTan_Kelp | 0.5 | 1024 px | 0.62 x 0.62 x 0.34, everywhere |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LimestoneWeathered_Replaced | 2.0 | 2048 px | 1.2 x 1.14 x 1.04, everywhere |
| M_BM_LinenClay | 1.0 | 1024 px |  |
| M_BM_MirrorSilvered | 1.0 | 512 px |  |
| M_BM_NoticePaper | 0.6 | 1024 px |  |
| M_BM_OpalGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_OvenBrick | 0.5 | 1024 px |  |
| M_BM_PaintBoneWhite | 1.0 | 1024 px |  |
| M_BM_PaintHullBlack | 1.0 | 1024 px |  |
| M_BM_PaintHullGreen | 1.0 | 1024 px |  |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.095 x 0.15 x 0.118, painted area only (ORM blue) |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_PineRaw | 1.0 | 1024 px |  |
| M_BM_RoofSlate | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_RopeFibre_DyedBlue | 0.125 | 512 px | 0.3 x 0.46 x 0.62, everywhere |
| M_BM_RopeFibre_DyedGreen | 0.125 | 512 px | 0.46 x 0.62 x 0.36, everywhere |
| M_BM_RopeFibre_DyedOchre | 0.125 | 512 px | 1.3 x 0.82 x 0.3, everywhere |
| M_BM_RopeFibre_DyedRed | 0.125 | 512 px | 1.05 x 0.3 x 0.22, everywhere |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SailTanned | 1.0 | 1024 px |  |
| M_BM_SoilTilled | 1.0 | 1024 px |  |
| M_BM_SteelWorn | 0.25 | 512 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_Replaced | 2.0 | 2048 px | 1.62 x 1.34 x 0.98, everywhere |
| M_BM_TimberWeathered_Silver | 2.0 | 2048 px | 1.55 x 1.62 x 1.72, everywhere |
| M_BM_WaxedCanvas | 1.0 | 1024 px |  |
| M_BM_WetClay | 0.5 | 1024 px |  |
| M_BM_WillowRod | 0.25 | 512 px |  |
| M_BM_WoolBlanket | 1.0 | 1024 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 46 passed clean, 16 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1763_PorchLanterns_ThreeOnYoke: texel_density: M_BM_RopeFibre: 3.03x the density its 0.125 m tile implies
* ORRA-1776_RingPost_SixTablets: uv_area: 72 of 12152 triangles (0.59%) have no UV area
* ORRA-1777_CrankLine_CastPosts: texel_density: M_BM_RopeFibre: 3.4x the density its 0.125 m tile implies
* ORRA-1778_WaveCanopy_SlidingCloth: texel_density: M_BM_RopeFibre: 3.44x the density its 0.125 m tile implies
* ORRA-1779_YarnRack_DyedHanks: texel_density: M_BM_RopeFibre: 2.76x the density its 0.125 m tile implies
* ORRA-2277_SilverPosts_TriangleLine: texel_density: M_BM_RopeFibre: 3.23x the density its 0.125 m tile implies
* ORRA-2279_KelpRack_Trestles: texel_density: M_BM_RopeFibre: 3.43x the density its 0.125 m tile implies
* ORRA-2280_StormBell_LouvreTurret: texel_density: M_BM_RopeFibre: 2.83x the density its 0.125 m tile implies
* ORRA-2763_PatchedLantern_TinPane: texel_density: M_BM_RopeFibre: 2.97x the density its 0.125 m tile implies
* ORRA-2763_PatchedLantern_TinPane: degenerate_triangles: 4 of 6220 triangles have (near) zero area
* ORRA-2764_LeadedPendant_MixedPanes: uv_area: 192 of 6124 triangles (3.14%) have no UV area
* ORRA-2775_NoticeFrame_ShoedPosts: texel_density: M_BM_BrassAged: 0.485x the density its 0.5 m tile implies
* ORRA-2776_SplintedPost_MixedArms: texel_density: M_BM_RopeFibre: 2.93x the density its 0.125 m tile implies
* ORRA-2777_OldPosts_SplicedRope: texel_density: M_BM_RopeFibre: 3.17x the density its 0.125 m tile implies
* ORRA-2778_PatchedSail_OldMasts: texel_density: M_BM_RopeFibre: 2.9x the density its 0.125 m tile implies
* ORRA-2779_CartwheelRack_Hanging: texel_density: M_BM_RopeFibre: 3.17x the density its 0.125 m tile implies
* ORRA-2780_OldPier_IronBellFrame: texel_density: M_BM_RopeFibre: 2.9x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* **Glass** slots (`M_BM_LampGlass`, `M_BM_PaneGlass`, `M_BM_AmberGlass` and similar, 23 meshes) have no texture and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* **Mirror** (`M_BM_MirrorSilvered` on `1767`): metallic with low roughness. It shows only what the renderer offers (reflection capture or Lumen).
* **Glow:** `M_BM_LampGlow` (flames, holes of the tin pane) and `M_BM_OpalGlass` are emissive. Drive both with one parameter, so that lamps can be switched.
* **Plants** use the shared leaf atlas `M_BM_FoliageAtlas`: Opaque, Two Sided Foliage (the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed). The vertex colours carry the wind data as in Batch_009: see `UNREAL_IMPORT.md`.
* **Paper** on the notice boards has pen strokes only. Replace the texture for real notices.
* Slots ending in `_Replaced` are the same textures in a lighter tint; they are the new boards, stones and tiles. To age a repair, give the slot the plain material.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes;
paving, plain walls, posts, ground and sea are stand-ins and not part of the delivery. Two of them have a dimmed sun, to show the lamps.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Files:** every FBX was imported again into an empty Blender scene: 62 files, no failure; 16 files carry a notice (texture finer or coarser than the nominal tile on a small part (14), uv area (2), degenerate triangles (1)). Results per piece are in `validation/`.
* **Direction of the faces:** 62 of 62 (`validation/orientation_report.json`).
* **Walking:** the three shelters (`1770`, `2270`, `2770`) and the three canopies (`1778`, `2278`, `2778`) were tested and all six can be entered and crossed. This is a geometric check with a stand-in for the character (0.36 m radius, 1.92 m tall), not a walk in Unreal.

## Decisions for the project
* **Clock faces** have twelve strokes and no figures, and all clocks show the same fixed time. The planet always shows the same side to its sun, so how people there divide the day is a story decision.
* **Signs** show pictures (water, leaf, house, fish, bell, bread) and no words. No place names were invented and no piece carries an emblem.

## Known weak points
* Nothing here has been seen in Unreal.
* **Everything is static.** Bells are separate meshes; clock hands, doors, pump handle, winch, wheel and cloth do not move.
* **Contents are part of the mesh:** cups, washing, yarn, kelp, herbs and plants cannot be taken away one by one.
* **Cloth, ropes and glass panes in frames:** cloth and ropes have no collision. Keep the guy ropes of `2778` out of the walking line.
* **Heavy pieces:** `1779_YarnRack_DyedHanks` has 91,316 triangles, `1770_GlassStop_BothSides` 56,032 and `2270_WaitingHut_StoneSlate` 52,420. They count on Nanite; plants and cloth do not need it at a distance.
* Thin parts (chains, wires, ropes, lantern bars) may shimmer in the distance.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `2280_StormBell_LouvreTurret`: the roof now has four sides like the tower below it; before, it had six and stood askew, and one saw into it from below.
* `2267_SillHouse_OutdoorCandle`, `2762_OldBollard_NewHead`, `2763_PatchedLantern_TinPane` and `2776_SplintedPost_MixedArms`: foot, plate, hood and cap now have four sides like the square part they sit on; before, they had six. `2280` becomes 1.20 m wide instead of 1.64 m, `2267` 17 x 17 cm instead of 23 x 20 cm, `2762` 42 x 44 cm instead of 49 x 49 cm, `2763` 19 x 19 cm instead of 26 x 26 cm. Origin, height, connection points, collision and material names are unchanged.
