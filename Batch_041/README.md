# Batch_041 - Lore, ruins and old infrastructure: small fragments and broad exposed sections

Catalog rows **ORRA-0941 to ORRA-0960** (variant V2, small isolated fragment or partial module) and **ORRA-1441 to ORRA-1460** (variant V3, broad exposed section): 40 assets and 4 companion pieces.
They extend the ruins of Batch_017 (`ORRA-0441` to `0460`).

**None is a scaled copy.** Small means another piece of the same kind of building: a gable with its hearth, the slit wall of a sight hut, one collector, the foot of a stair. Broad means more building: a long house with a byre,
three bays of an arcade, a tunnel front with three mouths, a signal box with a long cabin.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## No story is told here
* The catalog asks for a Brotherhood plaque, a sky mosaic, a memorial and an inscription without fixing what they mean. **The signs are abstract drawings made for these files. They are proposals, not canon.** The characters have no sound, no meaning and no key. The figures show nobody in particular.
* The long mosaic `1442` shows a coast from the bright to the dark side and a low sun. It names no body and shows no number of bodies on purpose.
* Nothing carries readable text. Give the pieces their meaning in the story, not in the mesh.

## Pairs at a glance
| Row | Small fragment (V2) | Broad section (V3) |
|---|---|---|
| 41 Plaque | left half, propped on a stone | frieze of five slabs, 4 m |
| 42 Mosaic | wall stump with the low sun | sky picture, 4.8 x 1.8 m |
| 43 Meridian pillar | its head in the grass | two pillars with a paved strip |
| 44 Observation shelter | piece of wall with the slit | open sight court, 6.7 m |
| 45 House shell | gable with hearth | long house with byre, 12.6 m |
| 46 Rubble | heap, cornice piece, dressed corner | wall that toppled in one piece, 6 m; wall end with its core |
| 47 Arch | five stones that still hold together | arcade of three bays, 11 m |
| 48 Collectors | one, leaning | field with seven and a tank |
| 49 Instrument | dented housing in the grass | great instrument on a pier, 3.5 m |
| 50 Underground entrance | drain mouth 0.9 m wide | front with three mouths, 12 m |
| 51 Statue | hooded head and a hand | fallen figure, once 3.7 m tall |
| 52 Survey marker | mark set in the ground | pier with timber beacon, 5 m |
| 53 Dome | fallen sheet with three ribs | observatory with porch, 7.7 m |
| 54 Signal tower | burnt-out base; lattice signal post | signal box with a cabin 9.2 m long |
| 55 Sealed door | narrow, one leaf | four leaves, 5.8 m |
| 56 Inscription | corner of a slab | three slabs, 4.2 m |
| 57 Relics | half a bowl | store room with six jars |
| 58 Memorial stair | three steps and a cheek wall | two flights, 6.4 m wide |
| 59 Annex | instrument hut 2.7 m | house with pillar porch, 13.6 m |
| 60 Foundation | corner in a slope, 3 m | excavated ground plan, 11 x 8 m |

## Rules for the ruins
* **One stone for all:** `M_BM_OldLimestone`. The vertex colour drives moss (G), dirt (B) and damp (R).
* **What you can enter:** court `1444`, long house `1445`, arcade `1447`, middle passage of `1450` (3.4 m, blocked), observatory `1453`, signal box `1454` (stair, gallery, cabin), stair `1458`, open bay of `1459`.
* **What stays closed:** doors `0955` and `1455`, hut `0959`, left part of `1459`, stone bases of `0954` and `1454`. `0950` is a hiding place 1.5 m deep, no passage.
* **Raw backs:** `0950` and `1450` belong into a bank or a cliff. `0960`, `1457` and `1460` have a raw rim that belongs into the landscape.
* The slits of `0944` and `1444` look along +X, the direction of the low sun in the previews. Turn them to the sun of the map.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0941_ReliefPlaque_LeftHalf | primary | 1.5 x 1.12 x 0.45 | one-off | 55,108 | 2 | centre on the ground |
| ORRA-0942_SkyMosaic_Stump | primary | 2.27 x 1.51 x 1.22 | one-off | 43,992 | 4 | centre of the wall stump at ground level; the picture faces -Y (Unreal: +Y) |
| ORRA-0943_MeridianPillar_Head | primary | 1.91 x 1.27 x 0.78 | one-off | 27,344 | 1 | centre on the ground; the stone is sunk by a third |
| ORRA-0944_ObservationShelter_SlitWall | primary | 2.3 x 4.13 x 2.61 | one-off | 47,462 | 11 | centre of the former round floor; the slit looks along +X at the low sun |
| ORRA-0945_HouseShell_Gable | primary | 3.62 x 4.27 x 4.93 | one-off | 136,708 | 12 | middle of the gable wall at floor level; the hearth faces +X |
| ORRA-0946_RubbleKit_SmallHeap | primary | 1.76 x 1.49 x 0.52 | one-off | 16,140 | 2 | centre on the ground |
| ORRA-0947_BrokenArch_FallenRing | primary | 3.01 x 2.28 x 1.4 | one-off | 10,388 | 1 | centre on the ground; the ring is sunk 10 cm |
| ORRA-0948_SolarCollector_Loose | primary | 2.31 x 2.6 x 1.64 | one-off | 12,368 | 2 | centre at ground level; the collector faces -Y (Unreal: +Y) |
| ORRA-0949_InstrumentCasing_TubeInGrass | primary | 1.86 x 1.49 x 0.65 | one-off | 7,980 | 1 | centre on the ground |
| ORRA-0950_UndergroundEntrance_Crawl | primary | 3.05 x 2.74 x 2.22 | one-off | 51,670 | 8 | middle of the opening at ground level on the back plane of the front wall; the front faces -Y (Unreal: +Y) |
| ORRA-0951_FallenStatue_Head | primary | 1.25 x 1.07 x 0.47 | one-off | 53,608 | 2 | centre on the ground; the head is sunk 4 cm |
| ORRA-0952_SurveyMarker_GroundMark | primary | 1.13 x 0.86 x 0.48 | one-off | 38,036 | 2 | centre of the bronze disc at ground level |
| ORRA-0953_ObservatoryDome_Segment | primary | 3.07 x 2.83 x 0.62 | one-off | 6,448 | 3 | centre on the ground |
| ORRA-0954_SignalTower_BaseStump | primary | 4.37 x 4.32 x 3.74 | one-off | 139,302 | 11 | centre of the stone base at ground level; the door faces -Y (Unreal: +Y) |
| ORRA-0955_SealedDoor_Narrow | primary | 2.38 x 1.11 x 2.36 | one-off | 43,272 | 8 | centre of the back on the wall plane y = 0, at ground level; the front faces -Y (Unreal: +Y) |
| ORRA-0956_GlyphPanel_Corner | primary | 1.39 x 1.13 x 0.86 | one-off | 52,220 | 2 | centre on the ground |
| ORRA-0957_RelicFragments_HalfBowl | primary | 0.59 x 0.53 x 0.32 | one-off | 5,792 | 1 | centre on the ground |
| ORRA-0958_MemorialStair_Foot | primary | 3.2 x 2.15 x 0.98 | one-off | 51,714 | 5 | back edge of the third step, centre, at the lower ground level; you climb towards +Y (Unreal: -Y) |
| ORRA-0959_ResearchAnnex_InstrumentHut | primary | 3.73 x 3.3 x 3.4 | one-off | 146,620 | 3 | centre of the plan at ground level; the door faces -Y (Unreal: +Y) |
| ORRA-0960_BuriedFoundation_Corner | primary | 3 x 2.5 x 1 | one-off | 16,528 | 4 | centre at the level of the old floor; the bank rises towards +Y (Unreal: -Y). Its rim lies 5 cm below z = 0 |
| ORRA-1441_ReliefFrieze_4m | primary | 4.14 x 0.98 x 1.55 | one-off | 171,238 | 4 | centre of the back on the wall plane y = 0, at ground level; the front faces -Y (Unreal: +Y) |
| ORRA-1442_SkyMosaic_Long | primary | 5.16 x 0.11 x 2.16 | one-off | 48,160 | 1 | centre of the back on the wall plane y = 0, at ground level; the front faces -Y (Unreal: +Y) |
| ORRA-1443_MeridianPillar_Pair | primary | 5.57 x 2.52 x 3.53 | one-off | 149,440 | 8 | middle of the strip at ground level; the brass line runs along X |
| ORRA-1444_ObservationShelter_Court | primary | 7.45 x 8.7 x 2.86 | one-off | 265,324 | 23 | centre of the round floor; the door faces -Y (Unreal: +Y), the slit looks along +X at the low sun |
| ORRA-1445_HouseShell_Longhouse | primary | 14.05 x 6.9 x 4.04 | one-off | 492,538 | 36 | centre of the plan at floor level; both doors face -Y (Unreal: +Y) |
| ORRA-1446_RubbleKit_FallenWall | primary | 6.78 x 4.67 x 1.44 | one-off | 82,600 | 7 | middle of the standing stump at ground level; the wall fell towards -Y (Unreal: +Y) |
| ORRA-1447_BrokenArch_Arcade | primary | 11.44 x 2.55 x 5.03 | one-off | 177,978 | 23 | middle of the centre bay at ground level; you walk through along Y |
| ORRA-1448_SolarCollector_Field | primary | 8.98 x 5.64 x 2.14 | one-off | 124,846 | 8 | centre of the site at ground level; the collectors face -Y (Unreal: +Y) |
| ORRA-1449_InstrumentCasing_GreatTube | primary | 3.27 x 3.04 x 3.51 | one-off | 48,396 | 6 | centre of the stone pier at ground level |
| ORRA-1450_UndergroundEntrance_TripleGate | primary | 12.27 x 6.44 x 4.92 | one-off | 363,676 | 22 | middle of the great arch at ground level on the back plane of the front wall; the front faces -Y (Unreal: +Y) |
| ORRA-1451_FallenStatue_Colossus | primary | 6.58 x 2.39 x 1.32 | one-off | 119,498 | 5 | centre on the ground; the pieces are sunk up to 16 cm |
| ORRA-1452_SurveyMarker_Beacon | primary | 3.31 x 3.44 x 5.11 | one-off | 68,564 | 7 | centre of the pier at ground level |
| ORRA-1453_ObservatoryDome_Great | primary | 10.19 x 10.51 x 6.9 | one-off | 395,560 | 53 | centre of the round floor; the door faces -Y (Unreal: +Y) |
| ORRA-1454_SignalTower_LongCabin | primary | 13.5 x 5.73 x 6.79 | one-off | 644,406 | 28 | centre of the stone base at ground level; the front faces -Y (Unreal: +Y) |
| ORRA-1455_SealedArchiveDoor_FourLeaves | primary | 5.79 x 1.47 x 4.34 | one-off | 146,460 | 7 | centre of the back on the wall plane y = 0, at ground level; the front faces -Y (Unreal: +Y) |
| ORRA-1456_GlyphPanel_ThreeSlabs | primary | 5.23 x 1.5 x 1.98 | one-off | 290,178 | 6 | centre of the back at ground level; the front faces -Y (Unreal: +Y) |
| ORRA-1457_RelicFragments_StoreRow | primary | 5.5 x 3.1 x 1.11 | one-off | 60,170 | 11 | centre of the pit at the level of the old floor |
| ORRA-1458_MemorialStair_Wide | primary | 7.63 x 6.34 x 2.22 | one-off | 305,228 | 22 | top edge of the stair, centre, at the lower ground level; you climb towards +Y (Unreal: -Y) |
| ORRA-1459_ResearchAnnex_Portico | primary | 15.03 x 9.16 x 4.55 | one-off | 675,236 | 22 | centre of the plan at ground level; the front faces -Y (Unreal: +Y) |
| ORRA-1460_BuriedFoundation_Excavation | primary | 11 x 8 x 1.68 | one-off | 156,840 | 22 | centre at the level of the old floor; the slope rises towards +Y (Unreal: -Y). Its rim lies 5 cm below z = 0 |
| ORRA-0946_RubbleKit_CornicePiece | companion | 1.61 x 1.09 x 0.65 | one-off | 42,628 | 1 | centre on the ground |
| ORRA-0946_RubbleKit_DressedCorner | companion | 1.09 x 1.05 x 0.56 | one-off | 25,348 | 1 | centre on the ground |
| ORRA-0954_SignalPost_Lattice | companion | 2 x 1.34 x 5.81 | one-off | 33,236 | 3 | centre of the foot at ground level; the arms point to +X |
| ORRA-1446_RubbleKit_WallCore_2m | companion | 2.88 x 1.82 x 2.04 | one-off | 111,820 | 3 | middle of the wall at ground level |

### Notes per asset

* **ORRA-0941_ReliefPlaque_LeftHalf**: Left half of a wall plaque with one open ring, 0.7 m high, propped on a stone; a corner of the other half lies beside it. The sign is the abstract drawing of ORRA-0441: a proposal, not canon.
* **ORRA-0942_SkyMosaic_Stump**: Stump of a wall, 1.2 m high, that still carries the lower right corner of a sky picture: the low sun over the sea.
* **ORRA-0943_MeridianPillar_Head**: Head of a square meridian pillar in the grass, 1.3 m long, with a torn brass strip.
* **ORRA-0944_ObservationShelter_SlitWall**: Piece of the round wall of a sight hut, 2.6 m high, with the slit, a bit of the bench and the brass line in the floor.
* **ORRA-0945_HouseShell_Gable**: Gable of a small house with hearth, chimney and attic window, 3.9 m wide, 4.9 m high. Of the side walls only the first stones are left.
* **ORRA-0946_RubbleKit_SmallHeap**: Low heap of masonry for small gaps, 1.7 x 1.4 m, 0.4 m high.
* **ORRA-0947_BrokenArch_FallenRing**: Five arch stones that came down in one piece and still hold together, with three loose ones. 3.1 x 2.3 m, 1.3 m high.
* **ORRA-0948_SolarCollector_Loose**: Single water collector that leans against its broken stand, 1.5 m high. One pane is whole, the feed pipe is bent open.
* **ORRA-0949_InstrumentCasing_TubeInGrass**: Dented copper housing of a sky instrument without its fork, 1.7 m long; hatch and trunnion lie beside it.
* **ORRA-0950_UndergroundEntrance_Crawl**: Low mouth of an old drain, 0.9 x 1.1 m clear, in a stone front 2.9 m wide; the grille hangs from one hinge. 1.5 m deep and half full of earth: a hiding place, no passage. Put it into a bank, the back is raw.
* **ORRA-0951_FallenStatue_Head**: Hooded stone head on its side, 0.7 m long, and a hand with a piece of a disc. It shows nobody in particular.
* **ORRA-0952_SurveyMarker_GroundMark**: Survey mark set flush in the ground, with a bronze disc and the stump of a witness post.
* **ORRA-0953_ObservatoryDome_Segment**: Fallen piece of a copper dome, 2.6 m long: three iron ribs with two sheets still on them, one sheet curled up beside it.
* **ORRA-0954_SignalTower_BaseStump**: Stone base of a signal tower, 2.9 x 2.9 m, its timber room gone: charred joists, a stub of the gallery with rail and the barred door. 3.6 m high.
* **ORRA-0955_SealedDoor_Narrow**: Narrow sealed door with a round head, 1.4 x 2.3 m: one bronze leaf, an iron bar, a chain with a lead seal. Scenery: it does not open.
* **ORRA-0956_GlyphPanel_Corner**: Corner of an inscription slab, 0.8 m high, leaning on a stone. Nine invented characters without sound, meaning or key.
* **ORRA-0957_RelicFragments_HalfBowl**: Half a painted bowl on its side, 30 cm, with four sherds that fit it.
* **ORRA-0958_MemorialStair_Foot**: Foot of a memorial stair: three worn steps on one side of a carved cheek wall with its ball. The rest has broken away.
* **ORRA-0959_ResearchAnnex_InstrumentHut**: Small instrument hut 2.7 x 2.3 m, 3.3 m high, with a shuttered window, louvres and a tin roof lifted at one corner. Outside only.
* **ORRA-0960_BuriedFoundation_Corner**: Corner of a foundation that looks out of a slope, 3 x 2.5 m, with a floor slab and roots. Blend its rim into the landscape.
* **ORRA-1441_ReliefFrieze_4m**: Relief frieze 4 m long, 1.5 m high: five slabs between plinth and cornice; one is lost and shows the wall core, one is cracked. The signs are abstract drawings made for this file, a proposal and not canon.
* **ORRA-1442_SkyMosaic_Long**: Sky picture 4.8 x 1.8 m in a stone frame, the coast from the bright to the dark side. The lower left has come down.
* **ORRA-1443_MeridianPillar_Pair**: Paved strip 5.6 m long with a brass line between two square pillars. One still has its cap, 3.4 m high; the other lies broken across the strip.
* **ORRA-1444_ObservationShelter_Court**: Open sight court, 6.7 m wide: round wall with a door and two slits, a bench all round and a sighting table with a brass line. The roof is gone. You can walk in.
* **ORRA-1445_HouseShell_Longhouse**: Roofless long house 12.6 x 5.4 m: a living half with hearth, a byre with drain and stall slabs, a cross wall between them. You can walk in through both doors.
* **ORRA-1446_RubbleKit_FallenWall**: Wall 6 m long that toppled in one piece. Its courses lie on the grass, first in order, then scattered. 6.7 x 4.8 m, 1.5 m high.
* **ORRA-1447_BrokenArch_Arcade**: Ruined arcade of three bays, 11 m long, 4.8 m high, 2.4 m clear per bay. One arch is whole, one has lost its crown, of the third only the springers are left.
* **ORRA-1448_SolarCollector_Field**: Abandoned heating field 8.6 x 5.4 m: two iron stands, feed pipes on short posts and a copper tank with torn lagging on a stone base.
* **ORRA-1449_InstrumentCasing_GreatTube**: Great sky instrument, 3.5 m high: a tilted axle with a toothed circle carries a copper housing 2.5 m long. The lenses are gone.
* **ORRA-1450_UndergroundEntrance_TripleGate**: Stone front 12 m wide with three mouths. The arch in the middle, 2.7 m wide, still has a passage of 3.4 m that ends at a fall of earth; the left mouth was walled up, the right one has fallen in. Put it into a bank, the back is raw.
* **ORRA-1451_FallenStatue_Colossus**: Fallen figure, once 3.7 m tall, broken in four pieces over 6.6 m. It shows nobody in particular.
* **ORRA-1452_SurveyMarker_Beacon**: Survey station: a stone pier with a bronze plate under a timber beacon, 5 m high. One leg has rotted off and the beacon leans.
* **ORRA-1453_ObservatoryDome_Great**: Large observatory ruin 7.7 m wide, 6.7 m high: stone drum with a porch, iron ribs of the dome with a third of the copper sheets, a stone pier with a broken stair. You can walk in.
* **ORRA-1454_SignalTower_LongCabin**: Signal box for a wide junction, 9.2 x 3.4 m, 6.7 m high. Two thirds still carry the slate roof, the last third shows the lever frame. Stair, gallery and cabin can be walked; the base is closed.
* **ORRA-1455_SealedArchiveDoor_FourLeaves**: Great sealed front 5.8 m wide, 4.2 m high: four bronze leaves between pilasters, a grille above them, bars and lead seals. Scenery: it does not open.
* **ORRA-1456_GlyphPanel_ThreeSlabs**: Three inscription slabs on one foot, 4.2 m long, with 126 invented characters. They have no sound, no meaning and no key.
* **ORRA-1457_RelicFragments_StoreRow**: Dug-out store room with six storage jars, once 1.05 m high, still in their row in the earth: two whole, one with its stone lid, the others broken.
* **ORRA-1458_MemorialStair_Wide**: Memorial stair 6.4 m wide, 1.6 m high, in two flights of five steps with a landing; carved cheek walls and a middle wall with an empty fire bowl. One side has sunk.
* **ORRA-1459_ResearchAnnex_Portico**: Long measuring house 13.6 x 5.2 m, 4.4 m high, with a pillar porch. The left part is boarded up and closed; the right bay has burst open and can be entered over the rubble.
* **ORRA-1460_BuriedFoundation_Excavation**: Excavated ground plan of a large old house, 11 x 8 m: footings of four rooms, a drain, column stumps, a round hearth, steps. The dig is old itself: planks, pegs with cord and a spoil heap are still there. Blend its rim into the landscape.
* **ORRA-0946_RubbleKit_CornicePiece**: Broken length of cornice, 1.2 m, face up in the grass.
* **ORRA-0946_RubbleKit_DressedCorner**: Dressed corner stone, 0.6 m, with the iron pin of a hinge.
* **ORRA-0954_SignalPost_Lattice**: Signal post of riveted iron lattice, 5.7 m high, with two arms, a ladder and a winding wheel. Stands beside the track.
* **ORRA-1446_RubbleKit_WallCore_2m**: Broken end of a thick wall, 2 m long: dressed faces with the rubble core between them, falling from 1.75 to 0.5 m.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_CopperBrowned | 1.0 | 1024 px |  |
| M_BM_EarthPacked | 2.0 | 2048 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_GravelCompacted | 2.0 | 2048 px |  |
| M_BM_HarborCopperPatina | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_OldLimestone | 2.0 | 2048 px |  |
| M_BM_PaintRedClay | 1.0 | 1024 px |  |
| M_BM_PaintSlateBlue | 1.0 | 1024 px |  |
| M_BM_PaintedRelicWare | 0.9 | 1024 px |  |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SackJute | 0.4 | 1024 px |  |
| M_BM_SignPaintGreen | 1.0 | 1024 px |  |
| M_BM_SkyMosaic | 2.4 | 2048 px |  |
| M_BM_SkyMosaicLong | 4.8 | 2048 px |  |
| M_BM_SoilTilled | 1.0 | 1024 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 39 passed clean, 5 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0944_ObservationShelter_SlitWall: pivot: origin is 0.031 m outside the bounds
* ORRA-1443_MeridianPillar_Pair: degenerate_triangles: 1 of 149440 triangles have (near) zero area
* ORRA-1452_SurveyMarker_Beacon: degenerate_triangles: 4 of 68564 triangles have (near) zero area
* ORRA-1457_RelicFragments_StoreRow: texel_density: M_BM_PaintedRelicWare: 0.456x the density its 0.9 m tile implies; M_BM_Terracotta: 0.488x the density its 0.5 m tile implies
* ORRA-1460_BuriedFoundation_Excavation: texel_density: M_BM_RopeFibre: 3.4x the density its 0.125 m tile implies
* ORRA-1460_BuriedFoundation_Excavation: duplicate_faces: 336 triangles duplicate another one in the same place

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## What goes together
| Place | Pieces |
|---|---|
| Meridian line in the hills | `1443`, `0943`, `1444`, `0944`, `1449`, `0949`, `1452`, `0952`, `1453`, `0953` |
| Old farm in the fields | `1445`, `0945`, `1446` and its parts, `0946` and its parts, `1460`, `0960` |
| Old gate or memorial place | `1447`, `0947`, `1458`, `0958`, `1451`, `0951`, `1441`, `0941` |
| Old railway | `1454`, `0954`, `ORRA-0954_SignalPost_Lattice`, `1450` |
| Archive or cave | `1455`, `0955`, `1456`, `0956`, `1442`, `0942`, `1457`, `0957` |
| Research site | `1459`, `0959`, `1448`, `0948`, `1452` |

* **Signal post `ORRA-0954_SignalPost_Lattice`** stands alone and also fits the long signal box, which has no post of its own.
* **Rubble kit:** lay `ORRA-0946_RubbleKit_SmallHeap` against wall ends and hide its rim with the scatter piece of Batch_017.

## Pictures
`previews/<name>.png` shows each piece on neutral ground, `<name>_detail.png` a close view. Ground, banks and sea in the `_assembly_*.png` pictures are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 44 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Orientation and faces:** every mesh was checked for surfaces that are turned inside out or missing from behind.
* **Walk test:** a player-sized body was walked through the nine pieces listed in `walk_floors.json` (`validation/walk_report.json`).

## Decisions for the project
* **The row of light and dark discs** on the long mosaic `1442` can be read as the phases of a moon. The set does not claim that Orra has one. If it has none, use `0942` or cover that part.
* **The bare signs** on `0941`, `0956`, `1441` and `1456` are decoration without meaning. They stand for no group of the story and copy no real script.

## Known weak points
* Nothing here has been seen in Unreal.
* **The large ruins are heavy** (19 of the 44 meshes are above 100,000 triangles; `1459` has 675,236, `1454` 644,406, `1445` 492,538) because every stone is a separate body. They are meant for Nanite. Without Nanite they need LODs first.
* **Collision follows walls, steps and floors.** Loose stones, ivy, fallen sheets, cords and glass have none.
* **Rubble, ivy and weeds are part of the meshes.** When you place the same ruin twice, turn it and cover one side.
* **The earth of `0960`, `1457` and `1460` is a mesh with one earth material.** Its rim will show until it is blended into the landscape.
* **Nothing can be opened, turned or broken.** The doors, the grilles and the instrument are scenery.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0945_HouseShell_Gable`: on the shelf over the fireplace, the grain of the wood now runs along the board, before it ran across it. Origin, size, connection points, collision and material names are unchanged.
* `0958_MemorialStair_Foot` and `1458_MemorialStair_Wide`: coping stones, stone balls and the fire bowl now rest on the walls; before, there was an open joint of 1 to 3 cm under the stones. In `1458` the lowest coping stone lies level instead of bridging the bend. The outer size changes by 2 cm in height. Origin, collision and material names are unchanged.
