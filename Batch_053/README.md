# Batch_053 - Understory: wet-shade, wind-swept and dormant forms

Catalog rows **ORRA-1681 to ORRA-1700** (variant V4, wet shaded growth), **ORRA-2181 to ORRA-2200** (V5, sunward and wind-exposed) and **ORRA-2681 to ORRA-2700** (V6, dormant or naturally wilted):
60 plants and ground covers. They complete the ground-cover family: the normal forms are in Batch_007 (`0181` to `0200`), the young and the old ones in Batch_031 (`0681` to `0700`, `1181` to `1200`).

Every piece has its own build. The same grass hangs over a dripping ledge, streams away behind a stone, or lies on the ground as a straw star; none of them is a scaled or recoloured copy of another.
All leaves use the shared atlas of Batch_007, so the sets mix without a visible seam.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Rules for this set
* **One wind for the whole map.** In all windy pieces (`2181` to `2200`) local +X points downwind, which on this coast is also towards the fixed sun. Keep them parallel, with about 15 degrees of freedom. Wrongly turned pieces are
  easy to see. Exception: `2197` hangs on a rail; its shoots stream to local -Y (Unreal: +Y).
* **Light from one side.** `1683`, `1692`, `1693`, `1694` lean or flower towards +X, `2184` stands edge-on to it, `2187`, `2192`, `2193` are red or in flower on that side.
* **Edges.** `1681`, `1687`, `1689` belong on the front edge of a wet ledge, `1685` and `1696` under an overhang, `2196` on a wall top. For these z = 0 is the edge and the plant hangs down on the -Y side (Unreal: +Y).
  `2696` stands against a wall with its face at y = 0.
* **Rails.** `1697`, `2197` and `2697` are 2 m modules for a round rail of up to 6 cm at 0.95 m height. The rail is not included.
* **Water.** `1682`, `1686`, `1691`, `2186` and `2686` have z = 0 at the water or mud line. `1700` needs a water plane at about z = 0.02.
* **Wind in the material** is stored in the second UV set (`Wind`: U = how far a part may move, V = phase) as in Batch_007. The material recipe is in `UNREAL_IMPORT.md`.
* **Collision** only where a body would really be stopped: the stones of `1683`, `1688`, `2181` and `2190`, the shrubs `1695`, `2195`, `2695`, the sheaves of `2686`. `2183` has one round hull and may roll.

## Where they belong
| Place | Wet shade (V4) | Sun and wind (V5) | At rest (V6) |
|---|---|---|---|
| Ledges, walls, rails | `1681`, `1685`, `1687`, `1689`, `1696`, `1697` | `2185`, `2187`, `2196`, `2197` | `2687`, `2696`, `2697` |
| Rock and stone | `1688` creeper on a stone, `1690` leafy lichen | `2189` cracked moss, `2190` bird stone | `2689` rolled-back moss, `2690` ghost rings |
| Shade, ravine, wood | `1684`, `1692`, `1693`, `1694`, `1695`, `1699` | | `2684`, `2685`, `2698`, `2699` |
| Water and bank | `1682`, `1686`, `1691`, `1700` | `2182`, `2186`, `2199` | `2682`, `2686` |
| Open slope, cliff top | `1683` | `2181`, `2183`, `2184`, `2188`, `2191` to `2195`, `2200` | `2681`, `2683`, `2688`, `2691` to `2695`, `2700` |
| Paving, gutters | `1698` leaf dam | `2198` leaf ripples | |

The dormant forms are meant as a minority: one in five to one in ten between living plants. A whole slope of them tells the player that something is wrong with the water.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1681_DrapedGrass_LedgeEdge | primary | 1.54 x 0.65 x 0.83 | one-off | 5,103 | 0 | front edge of the wet ledge: the drop is on the -Y side (Unreal: +Y), z = 0 is the top of the ledge, x = 0 the middle |
| ORRA-1682_FloatingGrass_StreamTails | primary | 2.8 x 1.26 x 1.14 | one-off | 5,132 | 0 | root of the plant at the waterline, current runs towards +X; the stems go 0.28 m below the water |
| ORRA-1683_LightSeekingTuft_RockFoot | primary | 1.21 x 0.94 x 0.67 | one-off | 4,270 | 1 | ground beside the stone, 0.1 m on the +X side of its middle |
| ORRA-1684_WhorlPlant_ThreeStoreys | primary | 0.88 x 0.92 x 0.78 | one-off | 4,947 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-1685_FernCurtain_Overhang | primary | 1.59 x 0.73 x 1.09 | one-off | 24,194 | 0 | lip of the overhang: rock behind it on the +Y side, the fronds hang down on the -Y side (Unreal: +Y); z = 0 is the lip |
| ORRA-1686_JointedReeds_ShadePool | primary | 1.05 x 0.85 x 1.29 | one-off | 15,375 | 0 | middle of the stand at the water or mud line; stems go 0.15 m below it |
| ORRA-1687_PearlStrings_WetLedge | primary | 0.87 x 0.22 x 0.61 | one-off | 20,044 | 0 | front edge of the wet ledge: the drop is on the -Y side (Unreal: +Y), z = 0 is the top of the ledge, x = 0 the middle |
| ORRA-1688_CreeperOverStone_LargeLeaves | primary | 1.01 x 0.79 x 0.46 | one-off | 17,035 | 1 | middle of the stone at ground level; the stone goes 8 cm deeper |
| ORRA-1689_MossBeard_DrippingLip | primary | 1.2 x 0.36 x 0.73 | one-off | 19,010 | 0 | front edge of the wet ledge: the drop is on the -Y side (Unreal: +Y), z = 0 is the top of the ledge, x = 0 the middle |
| ORRA-1690_LeafLichen_Trumpets | primary | 1.13 x 0.84 x 0.3 | one-off | 34,695 | 0 | centre at ground level; the rim goes 6 cm below it |
| ORRA-1691_WaterDock_UprightLeaves | primary | 0.97 x 1.03 x 1.76 | one-off | 10,047 | 0 | middle of the plant at the water line; the stems go 0.22 m below it |
| ORRA-1692_RedTrumpets_OneSided | primary | 0.52 x 0.6 x 0.88 | one-off | 4,899 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-1693_CreamBells_ArchedStems | primary | 0.79 x 0.82 x 0.78 | one-off | 6,316 | 0 | middle of the root line at ground level; the stems lean towards +X |
| ORRA-1694_VioletCarpet_MossyRoot | primary | 1.15 x 0.97 x 0.23 | one-off | 12,523 | 0 | centre of the patch at ground level |
| ORRA-1695_SpinyEvergreen_LeggyShrub | primary | 1.48 x 1.43 x 2.15 | one-off | 44,844 | 1 | centre of the plant at ground level (z = 0) |
| ORRA-1696_IvyRootCurtain_2m | primary | 1.38 x 0.33 x 2.1 | one-off | 16,759 | 0 | edge it hangs from: wall or rock face is y = 0 facing -Y (Unreal: +Y), z = 0 the edge, x = 0 the middle; the longest roots end 2 m below |
| ORRA-1697_MossRail_HangingLeaves_2m | primary | 2.01 x 0.31 x 0.35 | 2 x 0 x 0 | 19,097 | 0 | start of the rail at ground level; rail axis is y = 0, z = 0.95 |
| ORRA-1698_SoakedLeafDam_Gutter | primary | 1.4 x 0.58 x 0.17 | one-off | 14,333 | 0 | middle of the gutter floor; water comes from -X, the stick that started the dam lies across at x = 0.2 |
| ORRA-1699_MossedTwigs_RedCups | primary | 1.26 x 1.13 x 0.11 | one-off | 16,706 | 0 | centre of the patch at ground level |
| ORRA-1700_CottonFen_ThreePools | primary | 3.04 x 2.4 x 0.74 | one-off | 18,866 | 0 | centre of the patch at ground level; the rim dives 9 cm below it, the pool floors lie 9 to 13 cm below the moss |
| ORRA-2181_ShelterTail_BehindStone | primary | 2 x 0.69 x 0.52 | one-off | 9,871 | 1 | ground level, stone at x = -0.62; the tail points to +X |
| ORRA-2182_FlagPlumes_2m | primary | 3.09 x 1.62 x 1.74 | 2 x 0 x 0 | 18,614 | 0 | start of the 2 m row at ground level; wind along the row, +X = downwind |
| ORRA-2183_TumbleBall_DryGrass | primary | 0.73 x 0.75 x 0.6 | one-off | 13,266 | 1 | on the ground under the middle of the ball |
| ORRA-2184_CompassFan_EdgeToSun | primary | 0.74 x 0.44 x 0.73 | one-off | 2,496 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-2185_CliffFern_CrackRow | primary | 1.04 x 0.33 x 0.27 | one-off | 15,167 | 0 | middle of the rock crack at the surface, crack along X |
| ORRA-2186_LodgedReeds_AfterGale | primary | 3.24 x 2.15 x 2.22 | one-off | 15,008 | 0 | middle of the patch at the waterline; stems go 0.3 m below it, +X = downwind |
| ORRA-2187_CandleSucculent_NineColumns | primary | 0.6 x 0.54 x 0.51 | one-off | 35,024 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-2188_CrescentMat_LeeFlowers | primary | 1.01 x 1.23 x 0.09 | one-off | 30,524 | 0 | middle of the mat at ground level; bare side to the wind (-X), flowers to the lee (+X) |
| ORRA-2189_CrackedMoss_27Plates | primary | 1.15 x 0.94 x 0.08 | one-off | 15,036 | 0 | centre of the patch at ground level; the plates go 1 cm below it |
| ORRA-2190_BirdStone_OchreCrust | primary | 0.85 x 0.65 x 0.73 | one-off | 18,166 | 1 | centre of the stone at ground level; the shell goes about 0.13 m below it |
| ORRA-2191_BowedDock_TornLeaves | primary | 0.68 x 0.53 x 0.81 | one-off | 4,675 | 0 | root at ground level, +X = downwind |
| ORRA-2192_RedDome_StemlessCushion | primary | 0.55 x 0.51 x 0.23 | one-off | 23,072 | 0 | centre of the cushion at ground level; the skin goes 3 cm below it |
| ORRA-2193_SilverMat_PaperyHeads | primary | 0.8 x 0.67 x 0.2 | one-off | 38,512 | 0 | centre of the mat at ground level |
| ORRA-2194_SweptSpikes_HalfShrub | primary | 0.63 x 0.67 x 0.47 | one-off | 21,789 | 0 | root at ground level; the bush streams towards +X |
| ORRA-2195_ThornWedge_2m | primary | 2.08 x 1.27 x 1.14 | one-off | 54,003 | 2 | ground level under the middle; low end to the wind (-X), high end +X |
| ORRA-2196_TreeIvy_WallTop | primary | 1.6 x 0.78 x 1.65 | one-off | 31,626 | 0 | front edge of the wall top: wall face is y = 0 facing -Y (Unreal: +Y), z = 0 = wall top; old stems run 1 m down the face |
| ORRA-2197_StreamingVine_Railing_2m | primary | 2.1 x 0.96 x 0.37 | 2 x 0 x 0 | 12,218 | 0 | start of the rail at ground level; rail axis is y = 0, z = 0.95; the wind comes from +Y (Unreal: -Y) and the shoots stream to -Y (Unreal: +Y) |
| ORRA-2198_LeafRipples_FiveBars | primary | 1.97 x 1.27 x 0.1 | one-off | 17,391 | 0 | centre of the patch at ground level; the bars lie across the wind, steep side to +X |
| ORRA-2199_StrandLine_BleachedSticks_3m | primary | 3.34 x 0.64 x 0.13 | one-off | 12,504 | 0 | middle of the line at ground level, line along X; the sea is on the -Y side |
| ORRA-2200_CliffTurf_WindBars | primary | 3.33 x 2.66 x 0.21 | one-off | 30,498 | 0 | centre of the patch at ground level; bars across the wind, +X = downwind |
| ORRA-2681_StrawStar_NewGreenHeart | primary | 0.76 x 0.82 x 0.17 | one-off | 3,085 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-2682_DeadCanes_BrokenStand | primary | 1.55 x 1.45 x 1.89 | one-off | 11,282 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-2683_ThatchHat_DroughtTuft | primary | 1 x 0.99 x 0.68 | one-off | 10,436 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-2684_LimpLeaves_ShutUmbrellas | primary | 0.69 x 0.64 x 0.39 | one-off | 3,903 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-2685_BrownFern_NewCoils | primary | 1.28 x 1.28 x 0.33 | one-off | 12,271 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-2686_CutReeds_TwoSheaves | primary | 2.57 x 1.63 x 0.52 | one-off | 16,280 | 1 | middle of the stubble at the mud line; stubble goes 0.2 m below it |
| ORRA-2687_ClosedRosettes_DrySeason | primary | 0.44 x 0.41 x 0.29 | one-off | 15,367 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-2688_BareRunners_RedBuds | primary | 1.16 x 1.13 x 0.07 | one-off | 17,366 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-2689_PeeledMoss_RolledBack | primary | 1.16 x 0.72 x 0.16 | one-off | 6,924 | 0 | centre of the lying part at ground level |
| ORRA-2690_LichenGhostRings_Flakes | primary | 1.21 x 0.95 x 0.23 | one-off | 13,190 | 0 | centre at ground level; the rim goes about 6 cm below it |
| ORRA-2691_DockSkeleton_FiveStalks | primary | 0.63 x 0.61 x 1.21 | one-off | 11,765 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-2692_SeedUrns_WinterRosette | primary | 0.39 x 0.4 x 0.47 | one-off | 3,876 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-2693_UmbelNests_DryStems | primary | 0.96 x 1.03 x 0.98 | one-off | 23,878 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-2694_HollowHeather_RustBells | primary | 1.25 x 1.06 x 0.47 | one-off | 32,672 | 0 | centre of the plant at ground level (z = 0) |
| ORRA-2695_BareThorn_BirdNest | primary | 1.22 x 1.34 x 1.52 | one-off | 20,284 | 1 | centre of the plant at ground level (z = 0) |
| ORRA-2696_DeadIvyNet_LooseFlap | primary | 1.57 x 0.5 x 2.03 | one-off | 21,990 | 0 | wall face is y = 0 facing -Y (Unreal: +Y); z = 0 is the ground at the wall foot, x = 0 the middle |
| ORRA-2697_PrunedVine_Railing_2m | primary | 2 x 0.13 x 0.21 | 2 x 0 x 0 | 9,433 | 0 | start of the rail at ground level; rail axis is y = 0, z = 0.95; the stem lies on top of the rail, a little to +Y |
| ORRA-2698_LeafMould_Skeletons | primary | 1.23 x 1.01 x 0.14 | one-off | 10,673 | 0 | centre of the patch at ground level; the rim dives 5 cm below it |
| ORRA-2699_WiltedBranch_DryLeaves | primary | 2.16 x 1.19 x 0.47 | one-off | 22,783 | 0 | middle of the branch at ground level, broken end at -X |
| ORRA-2700_MownMeadow_ThreeSwaths | primary | 3.31 x 2.55 x 0.24 | one-off | 40,644 | 0 | centre of the patch at ground level, swaths along X |

### Notes per asset

* **ORRA-1681_DrapedGrass_LedgeEdge**: Coastal grass on a seeping ledge: nine tufts whose long soft blades have given up standing and hang over the edge like wet hair, up to 0.6 m down, 1.55 m wide, with three hanging seed stalks and moss at the root. Wet cliff steps, the shaded side of quay walls, spring basins.
* **ORRA-1682_FloatingGrass_StreamTails**: River grass in the shade of a slow stream: 86 leaves lie on the surface and trail up to 2.1 m downstream, nine thin flowering stems stand 0.6 to 0.9 m out of the water. Turn +X with the current. Place it so that z = 0 is the water level; the leaves lie 3 to 6 mm above it. For moving water let the material sway the leaves sideways, not up.
* **ORRA-1683_LightSeekingTuft_RockFoot**: The dry-slope grass where it gets too little sun: a thin pale tuft at the foot of a mossy stone, every blade and all eleven seed stalks bent the same way, towards the light at +X. Stone 0.7 x 0.6 m, 0.37 m high, included. North foot of rocks and walls.
* **ORRA-1684_WhorlPlant_ThreeStoreys**: Broadleaf plant of deep wet shade, built in storeys: seven upright stems carry two or three flat wheels of ribbed leaves, so each leaf gets a little light; the tall ones end in red berries. 0.75 m high, 1.0 m wide. Ravine floors, below 1184. The usual low clump is ORRA-0184.
* **ORRA-1685_FernCurtain_Overhang**: Curtain of long hanging fern over a dripping rock lip: 17 fronds 0.65 to 1.2 m long hang almost straight down, short young ones above, a cushion of moss along the root line, bare roots between. 1.4 m wide. For the seep cliffs of Batch_050 (1621, 1629) and cave mouths; a lip of rock must be behind it. The small wall fern is ORRA-0685.
* **ORRA-1686_JointedReeds_ShadePool**: Reed of shaded pools with jointed stems: 30 stems 0.45 to 1.15 m high, a dark collar at every joint, 24 of them with wheels of thin green branches, six bare ones with a brown cone. 1.1 m wide. Fills the dark back of ponds where the tall reed (ORRA-0186) does not grow.
* **ORRA-1687_PearlStrings_WetLedge**: Fleshy plant that has slipped off a wet ledge: 21 red strings with 594 round, pea-sized leaves hang up to 0.65 m down, small rosettes and moss on the ledge itself. 0.85 m wide. The leaves are swollen instead of tight and red-edged as in the spray (ORRA-0187, 0687, 1187). Shaded quay walls, cistern edges, window sills.
* **ORRA-1688_CreeperOverStone_LargeLeaves**: Flowering creeper in deep shade: it has climbed over a stone 0.9 x 0.7 m and closed it with large heart-shaped leaves, twice the size of those in the sun, and only 19 cream flowers. 0.36 m high. Path edges in the ravine, between the roots of 0677 and 1177. Stone included; the flat mat is ORRA-0188.
* **ORRA-1689_MossBeard_DrippingLip**: Moss under steady dripping: one thick skin folded over the lip of a ledge, 1.2 m wide, with 120 soaked beards hanging up to 0.5 m below the edge, spore stalks and two small ferns on top. Springs, aqueduct channels, the seep pieces of Batch_050. The skin is a single surface: keep rock behind and below it. Dry cushions are ORRA-0189.
* **ORRA-1690_LeafLichen_Trumpets**: Rock cap for damp, shaded stone, 1.1 x 0.85 m, 0.2 m high: about 30 leafy lichens with ruffled rims up to 17 cm across stand off the rock, 76 little trumpets with red beads in nine groups, moss between them. Dry flat crusts are ORRA-0190 and 1190. Press it onto rocks beside water; keep it within 25 degrees of level.
* **ORRA-1691_WaterDock_UprightLeaves**: Dock with its feet in water: 13 narrow, stiffly upright leaves up to 1.1 m, folded along the middle like gutters, a ring of floating ones at the foot and four rust-brown seed towers up to 1.55 m. Reads as a dark vertical group at the waterline, quite unlike the low rosette of ORRA-0191. Ditches, pond edges, the pool rows of 1637.
* **ORRA-1692_RedTrumpets_OneSided**: Red wildflower of the ravine: five unbranched stems up to 0.8 m from a rosette of large dark leaves, 57 hanging trumpet flowers, all on the +X side because light only comes from there. Turn +X to the gap in the trees. The open flowers of the sunny bank are ORRA-0192.
* **ORRA-1693_CreamBells_ArchedStems**: Cream meadow flower where it grows in shade: six stems arch over side by side towards the light (+X), two rows of dark leaves held flat above, 78 cream bells in a row below. 0.76 m high, 1.0 m long. Wood edges, north side of garden walls. The flat meadow heads are ORRA-0193.
* **ORRA-1694_VioletCarpet_MossyRoot**: Hill flower gone low in the shade: a carpet of heart-shaped leaves 1.1 x 0.9 m, 8 to 17 cm high, with 46 nodding purple flowers looking towards the light, grown over a mossy surface root. Under old trees, beside ravine steps. The upright spikes of the open slope are ORRA-0194.
* **ORRA-1695_SpinyEvergreen_LeggyShrub**: The thorn bush of wet shade: no tangle but three thin mossy stems up to 1.95 m with flat storeys of dark, spine-edged evergreen leaves turned to the light, 70 red berries close to the stems. 1.55 x 1.8 m wide; one can see through below. Understorey of the ravine, along the wood path. The thorny outline of the open slope is ORRA-0195.
* **ORRA-1696_IvyRootCurtain_2m**: Ivy in dark, dripping places: 187 very large leaves stay in the top half metre where a little light falls, below them 26 bare, mossy aerial roots hang 0.7 to 2 m down like a bead curtain. 1.65 m wide. One can walk through it. Mouth of cellars and culverts, under bridge arches, hollow ways. The leafy hanging strand is ORRA-0196.
* **ORRA-1697_MossRail_HangingLeaves_2m**: Rail that never dries: a sleeve of moss, thick on top and dripping below, nine tufts of small fern, and one thin vine with 27 large hanging leaves. 2 m module: sleeve and vine stem meet at both ends. For a round rail up to 6 cm thick at 0.95 m; the rail is not included. Follows ORRA-0197 only with a gap or a post between them.
* **ORRA-1698_SoakedLeafDam_Gutter**: Leaves that rain has washed together: soaked, flat and shingled behind a stick that jams across a gutter 0.5 m wide. The heap is 0.8 m long and up to 9 cm high, steep downstream, with a thin tail of single leaves up to 1 m upstream. For the drainage channels of Batches 006, 011 and 048. Dry curled leaves are ORRA-0198. Red vertex colour marks the wet leaves.
* **ORRA-1699_MossedTwigs_RedCups**: Fallen sticks that have lain in wet shade for years: six pieces up to 0.95 m, thickly mossed on top, 44 small red cup fungi along the flanks, 16 thin-stalked caps, a seedling fern. 1.2 x 0.9 m. Clean broken twigs are ORRA-0199. Too soft to be a physics prop; lay them by hand.
* **ORRA-1700_CottonFen_ThreePools**: Wet meadow that never dries: a skin of peat moss 2.9 x 2.5 m with three open hollows for water, 44 small sedge tufts on the ridges, 36 white cotton heads and red sundew-like rosettes at the pool rims. Put a water plane at about z = 0.02; the hollows then hold 5 to 10 cm. The mixed patches without ground are ORRA-0200 and 1200.
* **ORRA-2181_ShelterTail_BehindStone**: Coastal grass that could only live behind a stone: a combed ridge 1.6 m long and 0.35 m high in the lee, 0.44 m with the seed stalks, dying out to a point, all blades lying downwind. The stone (0.55 m) is included. Show the wind of the whole coast by setting every one the same way: +X = downwind.
* **ORRA-2182_FlagPlumes_2m**: Tall river grass on an open, windy bank: a row 2 m long, all stems leaning the same way and 25 plumes blown out to one side like flags, 1.7 m high, tips reach 1.0 m past the end. No matching edges: overlap rows by 0.3 m; do not turn single ones against the wind. The upright fountain is ORRA-1182.
* **ORRA-2183_TumbleBall_DryGrass**: Dry grass that the wind has torn out and rolled up: a loose hollow ball 0.6 m across with its broken root on the windward side (-X). Has one round hull, so it can roll as a light physics prop (about 0.3 kg); a few per open slope, never in the wet ravine. The rooted tuft is ORRA-0183.
* **ORRA-2184_CompassFan_EdgeToSun**: Broadleaf plant that has to stand full sun: 15 thick, stiff leaves in two ranks form one flat fan, all in the X-Z plane, so the low sun from +X only meets their edges; two flower stems, 0.7 m high. 0.75 m wide but only 0.15 m deep. Keep local +X towards the sun and all fans of a slope stand parallel. The soft shade plant is ORRA-0184.
* **ORRA-2185_CliffFern_CrackRow**: Fern on hot rock: a row of seven small stiff clumps out of a crack 0.9 m long, 0.25 m high, the leathery leaflets rolled in along the edges, stalks red-brown, bent to the lee (+X). Nothing like the wide soft fronds of ORRA-0185. Sunny cliffs (2121, 2137), wall tops, dry steps.
* **ORRA-2186_LodgedReeds_AfterGale**: Reeds after a gale: 128 stems broken over at knee height and laid down towards +X in one swirl, 0.3 to 0.7 m high, only the edges still half upright. 2 m wide at the root, tips reach 2.3 m downwind. Set it as a hole inside standing reeds (0186, 1186): it opens a view to the water. Passable in the game, but slow going would suit it.
* **ORRA-2187_CandleSucculent_NineColumns**: Succulent of the sun-baked cliff: nine thick columns shingled with short fleshy leaves, 0.12 to 0.47 m high, red on the side that always faces the sun (+X), cream flowers on the three tallest. 0.5 m wide. Stands upright where the spray form (ORRA-0187) creeps. Rock terraces, dry wall tops, roof gutters full of grit.
* **ORRA-2188_CrescentMat_LeeFlowers**: Creeping flower mat on an open headland: the wind keeps killing its front, so it wanders. A crescent 1.2 m wide with bare, silver runners on the windward side and a dense lip of tiny leaves with 64 cream flowers in the lee, 7 cm high. Stony ground, path edges on the ridge; all of them the same way round. The full mat is ORRA-0188.
* **ORRA-2189_CrackedMoss_27Plates**: Moss on a rock that never gets out of the sun: a dried crust 1.1 x 0.85 m, broken into 27 plates like mud, each with a curled, straw-coloured rim and a little dull green left in the middle, 2 to 5 cm high. Bare ground shows in the cracks. Sunny slabs, flat roofs, top of quay walls. The green cushions are ORRA-0189.
* **ORRA-2190_BirdStone_OchreCrust**: Upright stone where sea birds sit: 0.55 m high, crusted on top and on the sun side (+X) with 95 lichen patches, almost all ochre, a pelt of short orange-yellow tufts on the perch and pale streaks running down. Colour accent for sunny headlands and wall ends; open underneath. The grey-green rock cap is ORRA-0190.
* **ORRA-2191_BowedDock_TornLeaves**: Dock on the windy side: leaves torn into strips and blown over to one side, five red stalks bowed downwind (+X) with the seed only on the lee side, 0.75 m high, 0.72 m long. Ridge paths, harbour moles, along the quay. The upright plant is ORRA-0191.
* **ORRA-2192_RedDome_StemlessCushion**: Red wildflower of the windy ridge: a tight hard cushion 0.55 m across and 0.18 m high, no stems at all, with 110 small flowers sitting directly on it, most of them on the sun side (+X). Reads as a red stone from afar. Cliff turf, rock ledges, between 2193 and 2194. The tall loose group is ORRA-0192.
* **ORRA-2193_SilverMat_PaperyHeads**: Cream flower of the dry, windy slope: a mat of 58 felted, silver-grey rosettes, 0.9 x 0.7 m, with short woolly stems and 146 small papery everlasting heads turned to the sun (+X), 0.2 m high. The silver leaves catch the low light. The meadow plant with flat heads is ORRA-0193.
* **ORRA-2194_SweptSpikes_HalfShrub**: Purple hill flower as a grey-leaved half shrub, combed over by the wind: woody foot bare to the wind side, 75 narrow flower spikes all lying downwind (+X), 0.40 m high, 0.62 m long. In rows on terraces it gives a field of lines. Upright spikes are ORRA-0194, the round old cushion 1194.
* **ORRA-2195_ThornWedge_2m**: Thorn bush clipped by salt wind into a wedge: 2.1 m long, ankle-high at the windward end and 1 m at the lee end, a dense smooth slope of tiny leaves with bare grey twigs at the front, 46 red berries in the shelter. Two hulls follow the wedge; it can be used as low cover. Point the low end into the wind. The upright tangle is ORRA-0195.
* **ORRA-2196_TreeIvy_WallTop**: Ivy that has reached the light: four woody stems climb the last metre of a wall and turn into a free-standing bush on top, 1.55 m wide, 0.7 m high, with plain unlobed leaves and 18 round heads of dark berries. Garden walls, gate piers, ruins, on the sunny side. The wall must be at least 0.25 m thick. The stems end 1 m below the top: made for walls about 1 m high, or for a wall with a ledge there. The hanging strand is ORRA-0196.
* **ORRA-2197_StreamingVine_Railing_2m**: Vine on an open quay rail: two woody stems wind along the rail, the wind side is bare stubs, and 30 shoots stream out flat to the lee side, up to 0.85 m, like a row of flags. 2 m module, stems meet at both ends. For a round rail up to 6 cm at 0.95 m, not included; keep one side of the path free for the shoots. The hanging form is ORRA-0197.
* **ORRA-2198_LeafRipples_FiveBars**: Leaves on open paving, sorted by a steady wind into five curved bars 0.4 m apart, each about 1.2 m long and 5 cm high, bare floor between; 1066 curled leaves. 2 x 1.25 m. Squares, quays, long terraces; set all patches the same way (+X = downwind). Loose litter is ORRA-0198, the heap against a wall 1198.
* **ORRA-2199_StrandLine_BleachedSticks_3m**: Twigs brought by the waves and bleached by the sun: a curved line 3.4 m long with 38 smooth grey sticks up to 0.85 m, dry weed and nine half shells, 5 to 8 cm high. Top of beaches and slipways, about 0.3 m above high water. Lines overlap by 0.3 m. Forest twigs with bark are ORRA-0199.
* **ORRA-2200_CliffTurf_WindBars**: Meadow patch for the open cliff top: short turf, 3.1 x 2.6 m, that the wind has sorted into bars half a metre apart: combed grass 10 to 22 cm high with 56 purple heads, and bare troughs between with flat rosettes, stones and straw. No ground included. Overlap patches so that the bars run on. The wet meadow is ORRA-0200, the full one 1200.
* **ORRA-2681_StrawStar_NewGreenHeart**: Coastal grass in the dry rest season: last year's 210 blades lie flat on the ground like a straw star 0.85 m across, a few bent stalks, and in the middle a tuft of new green 5 to 13 cm high. The clump in growth is ORRA-0181; mix one in five.
* **ORRA-2682_DeadCanes_BrokenStand**: Tall river grass left standing after its season: 34 straw-coloured canes, twelve with the bare ribs of their plumes up to 1.9 m, the others snapped at different heights with the broken part hanging down, twisted dry leaves, green shoots at the foot. 1.5 m wide. Rattling thicket for the lean time of year; the green clump is ORRA-0182.
* **ORRA-2683_ThatchHat_DroughtTuft**: Dry-slope grass that has shut down for the drought: no blade stands any more, 900 of them hang down over each other like a thatched hat, 0.65 m wide and 0.32 m high (1.0 m with the loose blades around it, 0.58 m with the stalks), bleached grey outside, seven empty seed stalks on top. The plant survives in the shade under its own straw. The living tuft is ORRA-0183.
* **ORRA-2684_LimpLeaves_ShutUmbrellas**: Shade plant that has run out of water: seven stalks bent over, their round leaves hang folded like shut umbrellas, two already brown, three old ones flat on the ground, a new bud in the middle. 0.35 m high. Beside dry springs and empty cisterns; it tells the player that water is missing. Healthy form: ORRA-0184, 0684.
* **ORRA-2685_BrownFern_NewCoils**: Woodland fern in its resting time: 13 rust-brown, curled fronds and two that are still green have sunk to the ground around the stock, 1.3 m across, only 0.3 m high; in the middle nine tight, scaly young coils wait. The green fern is ORRA-0185. Colour accent for the ravine: a few among many green ones.
* **ORRA-2686_CutReeds_TwoSheaves**: Reed bed after the thatchers' winter cut: 120 slanting stubs in rows, first green points between them, and two tied sheaves 1.75 and 1.5 m long, ready to be carried to the roofs. 1.8 x 1.3 m, 2.6 x 1.7 m with the sheaves. Edge of a reed bed that people use; sheaves of the workshop set can stand beside it. The box covers the sheaves only. Growing reeds: ORRA-0186.
* **ORRA-2687_ClosedRosettes_DrySeason**: Salt succulent in the dry season: 13 rosettes have closed into tight, red-brown balls 4 to 9 cm across, dry outer leaves lie around them, two withered flower stalks with empty stars, 0.28 m high. 0.45 m wide. Harbour walls and rock ledges in a rainless time. In growth: ORRA-0187, 0687.
* **ORRA-2688_BareRunners_RedBuds**: Flowering creeper at rest: a wiry net of woody runners 1.25 x 1.1 m lies open on the ground, 90 red buds, 78 last red and brown leaves, 24 dry seed cups, fallen leaves between. 4 cm high, the ground shows through. Path edges and wall feet out of season. The green mat with flowers is ORRA-0188.
* **ORRA-2689_PeeledMoss_RolledBack**: Dried-out moss that no longer holds to its stone: a pad 0.9 x 0.7 m, and birds looking for insects have rolled back one third of it, so the brown, root-haired underside shows; three torn scraps lie beside it. 15 cm high at the roll. Flat rocks, roofs, steps after a dry spell. The living cushions are ORRA-0189.
* **ORRA-2690_LichenGhostRings_Flakes**: Rock cap whose lichens are dying back: 46 pale rings, open in the middle, some broken, with a small ochre second growth inside, and 13 thin stone flakes that have come off lie on and beside it. 1.0 x 0.75 m, 0.18 m high. Very old, dry rock: ruins, wind side of walls. The living crust is ORRA-0190. Keep within 25 degrees of level.
* **ORRA-2691_DockSkeleton_FiveStalks**: What is left of the dock when the season is over: five dark brown stalks up to 1.3 m with steep side branches, most seeds gone and only the thin wheels of stalks left, rolled dry leaves hanging, a small new rosette at the foot. A graphic outline against the low sun. In leaf: ORRA-0191.
* **ORRA-2692_SeedUrns_WinterRosette**: Red wildflower gone to seed: 13 dry stems with crowned seed urns, two of them nodding, seeds spilled on the ground, and next season's grey-green leaf rosette already flat below. 0.48 m high. Mix it into the flowering groups ORRA-0192 and 1192; a dried bunch can also hang in the houses.
* **ORRA-2693_UmbelNests_DryStems**: Cream meadow flower after its time: nine dry stems up to 1.0 m, 27 flower heads that have bent inwards and closed into little nests of ribs with the seeds inside, straw at the foot. 1.0 m wide. Meadow edges against the light. In flower: ORRA-0193, 1193.
* **ORRA-2694_HollowHeather_RustBells**: Purple hillside shrub, old and out of flower: 15 woody stems have fallen outwards like a crown and left a mossy hole in the middle, rust-brown dry bells with a last trace of purple on the twigs. 1.2 m across, 0.38 m high. On slopes together with the closed cushions of ORRA-1194; colour of the hill in the resting season.
* **ORRA-2695_BareThorn_BirdNest**: Spiny shrub without leaves: eleven grey stems and a cage of thorny twigs, 1.45 m high, 1.4 m wide, 21 shrivelled red hips and, now that the leaves are gone, last year's bird nest showing in the fork. Blocks the player like ORRA-0195 but lets the view through; good in front of the low sun.
* **ORRA-2696_DeadIvyNet_LooseFlap**: Ivy that has died on its wall: a net of six grey stems with 66 side shoots and rows of clinging rootlets, 1.8 m wide, up to 2 m high, about 180 brittle brown leaves; at the upper right a part has let go and leans 0.45 m out into the lane. Abandoned houses, repaired walls (cut at the foot). Living: ORRA-0196, 0696, 1196.
* **ORRA-2697_PrunedVine_Railing_2m**: Railing vine after the gardener has been: one thick old stem lies along the rail, 13 knobbly spurs cut back to two buds each, five fibre ties with hanging ends, a few dry tendrils, three first leaves. 2 m module, the stem meets at both ends. For a round rail of 6 cm at 0.95 m, not included. In leaf: ORRA-0197; ties sit on a rail 5 to 7 cm thick.
* **ORRA-2698_LeafMould_Skeletons**: Leaf litter one season later: a low dark bed of mould 1.3 x 0.95 m with crumbs of brown leaf, 17 leaf skeletons of which only the fine veins are left, eleven worm casts and eight tree seedlings. 4 cm high. Under old trees, in corners that nobody sweeps. Fresh leaves: ORRA-0198.
* **ORRA-2699_WiltedBranch_DryLeaves**: A branch that broke off in full leaf some weeks ago: 2.35 m long, torn at the thick end, with 13 side branches and about 650 rolled, hanging leaves, half brown, half still dull green. 0.35 m high, 1.2 m wide. Lies under ORRA-2168, 2664 and other storm trees or across a path. No collision; add a low box if it should slow the player. Bare twigs are ORRA-0199, bare storm wood 1199.
* **ORRA-2700_MownMeadow_ThreeSwaths**: Wet meadow on the day after mowing: stubble 4 to 8 cm high in tufts and three loose swaths of wilting hay, 0.78 m apart, up to 25 cm high, with limp red, cream and purple flowers in them. 3.3 x 2.55 m with the blades that hang over, swaths along X. No ground included. Patches in a row continue the swaths if they overlap by 0.2 m. Uncut: ORRA-0200, 1200; hay racks are in the farm sets.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BarkPale | 1.0 | 1024 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 44 passed clean, 16 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1681_DrapedGrass_LedgeEdge: normals: 0 zero-length/non-finite, 11.42% of corners oppose their face
* ORRA-1683_LightSeekingTuft_RockFoot: texel_density: M_BM_LimestoneWeathered: 2.03x the density its 2.0 m tile implies
* ORRA-1687_PearlStrings_WetLedge: texel_density: M_BM_Moss: 2.08x the density its 1.0 m tile implies
* ORRA-1688_CreeperOverStone_LargeLeaves: texel_density: M_BM_LimestoneWeathered: 2.06x the density its 2.0 m tile implies
* ORRA-1690_LeafLichen_Trumpets: texel_density: M_BM_Moss: 2.04x the density its 1.0 m tile implies
* ORRA-1697_MossRail_HangingLeaves_2m: pivot: origin is 0.757 m outside the bounds
* ORRA-2181_ShelterTail_BehindStone: texel_density: M_BM_LimestoneWeathered: 2.05x the density its 2.0 m tile implies
* ORRA-2190_BirdStone_OchreCrust: texel_density: M_BM_LimestoneWeathered: 2.02x the density its 2.0 m tile implies
* ORRA-2197_StreamingVine_Railing_2m: pivot: origin is 0.805 m outside the bounds
* ORRA-2200_CliffTurf_WindBars: texel_density: M_BM_Moss: 2.1x the density its 1.0 m tile implies
* ORRA-2681_StrawStar_NewGreenHeart: normals: 0 zero-length/non-finite, 5.19% of corners oppose their face
* ORRA-2682_DeadCanes_BrokenStand: normals: 0 zero-length/non-finite, 1.38% of corners oppose their face
* ORRA-2689_PeeledMoss_RolledBack: texel_density: M_BM_Moss: 2.19x the density its 1.0 m tile implies
* ORRA-2690_LichenGhostRings_Flakes: uv_area: 168 of 13190 triangles (1.27%) have no UV area
* ORRA-2690_LichenGhostRings_Flakes: texel_density: M_BM_LimestoneWeathered: 2.16x the density its 2.0 m tile implies
* ORRA-2695_BareThorn_BirdNest: degenerate_triangles: 36 of 20284 triangles have (near) zero area
* ORRA-2697_PrunedVine_Railing_2m: pivot: origin is 0.859 m outside the bounds

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Pictures
`previews/<name>.png` shows each plant, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures place the finished meshes together; ground, water, rock ledges,
walls, rails and paving are stand-ins, and some of the plants between them are from Batch_007 and Batch_031.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 60 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls, pivots and the wind UV set were compared with the manifest: 60 files, no failure; 16 files carry a notice (texture finer or coarser than the nominal tile on a small part (9), normals (3), pivot outside the body, on purpose (3), uv area (1), degenerate triangles (1)) (`validation/`).
* **Faces:** stems, stones and cushions were checked for surfaces that are turned inside out: 60 of 60. Leaves are single sheets on purpose and need the Two Sided Foliage shading model.
* **Heaviest piece:** `2195_ThornWedge_2m` with 54,003 triangles.

## Decisions for the project
* **Plants that look like earth plants.** Ivy, thorn, heather-like shrubs and climbing vine are kept recognisable because the concept pictures show such climbers. If Orra's plants should look stranger, the atlas cells can change without touching a mesh.
* **Seasons.** On a planet with a fixed sun there are no seasons from the sun's height. The dormant forms are explained by dry spells and by leaf ageing. If the story needs true seasons, that is a decision for the project, not for this set.
* **`2696` dead ivy and `2697` pruned vine** suggest people who look after walls and rails. Use them where somebody lives.

## Known weak points
* **No plant has been seen in Unreal.** Loose leaves under Nanite are the largest cost risk: test ten of `1695` or `2700` side by side before filling a map.
* **Flowers and berries are simple.** They hold from about half a metre, not for a macro shot.
* **`1689`, `1690`, `2189`, `2689`, `2690` and `1700` are skins** that need rock or ground behind them. From below they are open.
* **`1698` fits a flat gutter floor about 0.46 m wide.** In a round channel its sides stand free.
* **`1682` does not react to water.** Its floating leaves are fixed at 3 to 6 mm above z = 0; on waves they will dip under.
* **The barks have no height map.** Close-ups rely on the normal map.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `1694_VioletCarpet_MossyRoot` and `2188_CrescentMat_LeeFlowers`: the open root ends are closed. Origin, size, connection points, collision and material names are unchanged.
