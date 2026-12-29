# Batch_016 - Tileable surfaces, decals and wayfinding

Forty families: sixteen tileable materials (rows 0461 to 0476), four decals (0477 to 0480) and twenty signs (0481 to 0500).

## Surfaces and decals: what you get

The product of rows 0461 to 0480 is the **texture set**, not the mesh. Each row has a sample panel of exactly one tile, so that you can judge the material at true size; do not place the panels in the level.

| File | Content | Import |
|---|---|---|
| `T_BM_<name>_BC` | base colour; for decals with opacity in the alpha channel | sRGB on |
| `T_BM_<name>_N` | normal, DirectX green | Normalmap |
| `T_BM_<name>_ORM` | occlusion, roughness, metallic | sRGB off, Masks |
| `T_BM_<name>_H` | height, black = lowest. The real range in millimetres is in `height_ranges_mm.json` | sRGB off, Grayscale |

All sixteen surfaces tile in both directions. They were drawn by code (`orra_surfaces.py`); there is no photograph and no outside image in them.

### Material setup for the surfaces

Make one instance of `M_BM_Master` per surface (`UNREAL_IMPORT.md`, section 4) and set the tile size from the table below.

```
UV        = world or mesh UV in metres / TileSize
Height    = H.r * RangeMM / 10                    // centimetres, from height_ranges_mm.json
Roads and ground:  Nanite tessellation: Displacement = H.r, Magnitude = RangeMM / 10, Center = 0.5
Walls and roofs:   no displacement. Bump offset with the same range if you need depth close up
```
Displacement on Nanite costs time on every pixel it covers. Use it on the ground near the player, not on walls. This was not measured, because there is no Unreal here.

### Material setup for the decals

```
Material domain  Deferred Decal          Blend mode  Translucent
BaseColor = BC.rgb     Opacity = BC.a * Strength     Normal = N     Roughness = ORM.g
DecalSize = (20, 50, 50) for the 1 m decals          // half sizes in centimetres, projection along the decal's X
```
* The colour runs on under the transparent parts, so distant mip levels get no dark rim.
* On Nanite meshes and for many copies use the card as a mesh decal instead: blend mode Masked with BC.a as opacity mask, 2 mm in front of the surface.
* Decals need `Support Decal Buffer` switched on in the project settings. Ask before you change that in the live project.

## Signs: rules for this set

* **Lettering is geometry**, drawn stroke by stroke for this project (`orra_letters.py`). No font file is used, so there is no font licence to check. The words are plain English.
* **Every sign with words has a twin without words** (`_Blank`). Put your own text on it: `make_word.py "NORTH PIER" --height 7.5` writes raised letters as a separate FBX in the same hand.
* **Pictures carry the meaning, words repeat it.** Each trade has one picture: basket, barley, bridge, peak, ferry, leaf, book, drop. They are used the same way on every sign.
* **The town mark** (low sun over two waves in a ring) is the one from the earlier batches. It is a civic sign, not an emblem of any group in the story.
* Wall signs have their back on the plane y = 0 and face -Y (Unreal: +Y). Standing signs have their pivot at ground level.
* **Writing fields:** `M_BM_SignField` on the ferry board (24 fields) and the meridian sign shows its texture once per field, UV 0 to 1.

## What goes together

| Use | Pieces |
|---|---|
| Way into town | 0481, 0483, 0488, 0500 |
| Harbor | 0482, 0489, 0490, with the ferry ORRA-0405 |
| Lanes and houses | 0487 with its ten loose number tiles, 0498 |
| Public buildings | 0491 (open and closed), 0492, 0493, 0494 |
| Paths outside town | 0484, 0485, 0486, 0499 |
| Small service signs | 0495, 0496, 0497 |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0461_LimestoneMasonry | primary | 2 x 0.04 x 2 | 2 x 0 x 2 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0462_PlasterDamp | primary | 2 x 0.04 x 2 | 2 x 0 x 2 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0463_TimberPaintChipped | primary | 2 x 0.04 x 2 | 2 x 0 x 2 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0464_CopperSheetPatina | primary | 2 x 0.04 x 2 | 2 x 0 x 2 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0465_IronPanelRusted | primary | 2 x 0.04 x 2 | 2 x 0 x 2 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0466_GlazedWallTile | primary | 1 x 0.04 x 1 | 1 x 0 x 1 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0467_ClayRoofWave | primary | 2 x 0.04 x 2 | 2 x 0 x 2 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0468_SailclothRough | primary | 0.5 x 0.04 x 0.5 | 0.5 x 0 x 0.5 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0469_RopeMat | primary | 0.25 x 0.04 x 0.25 | 0.25 x 0 x 0.25 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0470_RiverSedimentDark | primary | 2 x 0.04 x 2 | 2 x 0 x 2 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0471_FarmSoilPacked | primary | 2 x 0.04 x 2 | 2 x 0 x 2 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0472_CobbleWet | primary | 2 x 0.04 x 2 | 2 x 0 x 2 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0473_DryStonePath | primary | 2 x 0.04 x 2 | 2 x 0 x 2 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0474_TimberPlanksOld | primary | 2 x 0.04 x 2 | 2 x 0 x 2 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0475_ShingleBeach | primary | 2 x 0.04 x 2 | 2 x 0 x 2 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0476_CliffThinBeds | primary | 3 x 0.04 x 3 | 3 x 0 x 3 | 12 | 1 | lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y) |
| ORRA-0477_DecalMoss | primary | 1 x 1 x 0 | one-off | 2 | 0 | centre, on the ground |
| ORRA-0478_DecalDampStreaks | primary | 1 x 0 x 1 | one-off | 2 | 0 | lower edge, middle, on the wall line y = 0 |
| ORRA-0479_DecalDirtBoots | primary | 1 x 1 x 0 | one-off | 2 | 0 | centre, on the ground |
| ORRA-0480_DecalPlasterCracks | primary | 1 x 0 x 1 | one-off | 2 | 0 | lower edge, middle, on the wall line y = 0 |
| ORRA-0481_WelcomeSign | primary | 3.31 x 0.91 x 2.33 | one-off | 36,940 | 4 | centre between the piers at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-0482_CooperativeSignboard | primary | 3.12 x 0.16 x 0.61 | one-off | 16,904 | 1 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y) |
| ORRA-0483_MarketDirectionSign | primary | 1.35 x 0.36 x 2.88 | one-off | 10,356 | 3 | centre of the post at ground level; the arrow points along +X |
| ORRA-0484_RiverCrossingMarker | primary | 1.52 x 0.89 x 1.87 | one-off | 12,366 | 2 | centre of the stone at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-0485_FarmRouteMarker | primary | 1.04 x 0.74 x 2.01 | one-off | 9,388 | 2 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-0486_MountainTrailMarker | primary | 1.36 x 1.05 x 2.02 | one-off | 23,712 | 4 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-0487_LaneNumberSign | primary | 0.35 x 0.05 x 0.27 | one-off | 4,192 | 1 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y) |
| ORRA-0488_TownMapBoard | primary | 1.82 x 1.26 x 2.42 | one-off | 13,172 | 4 | between the two posts' front at ground level; readers stand on the -Y side (Unreal: +Y) |
| ORRA-0489_BerthNumberPlate | primary | 0.4 x 0.06 x 0.54 | one-off | 2,860 | 2 | centre of the plate's back on the wall line y = 0; the sign faces -Y (Unreal: +Y) |
| ORRA-0490_FerryTimetableBoard | primary | 2.36 x 0.48 x 2.87 | one-off | 24,472 | 4 | centre between the piles at ground level; the board faces -Y (Unreal: +Y) |
| ORRA-0491_ClinicHoursSign | primary | 0.56 x 0.1 x 1.02 | one-off | 9,400 | 2 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y) |
| ORRA-0492_SchoolEntranceSign | primary | 2.16 x 0.33 x 2.38 | one-off | 18,692 | 4 | centre between the posts at ground level; both faces are finished |
| ORRA-0493_LibrarySign | primary | 0.06 x 1.04 x 0.84 | one-off | 11,424 | 3 | wall line y = 0 below the bracket; the sign stands out from the wall along -Y (Unreal: +Y) and is read from both sides |
| ORRA-0494_CraftsEmblem | primary | 0.91 x 0.16 x 1.08 | one-off | 5,920 | 2 | centre of the round on the wall line y = 0; it faces -Y (Unreal: +Y) |
| ORRA-0495_WaterSourceMarker | primary | 0.4 x 0.4 x 1.36 | one-off | 5,836 | 3 | centre of the foot at ground level; both faces are finished |
| ORRA-0496_VergeMarker | primary | 1.34 x 0.37 x 0.87 | 1.12 x 0 x 0 | 3,612 | 2 | centre of the hoop row at ground level; the plate faces -Y (Unreal: +Y) |
| ORRA-0497_ClosedGateSign | primary | 0.86 x 0.04 x 0.74 | one-off | 9,448 | 1 | middle between the two hooks, at the bar they hang on (0.81 m apart); the sign hangs down |
| ORRA-0498_PlotMarker | primary | 0.71 x 0.48 x 1.35 | one-off | 3,882 | 2 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-0499_MeridianTrailSign | primary | 0.94 x 0.94 x 2.4 | one-off | 8,176 | 5 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y), the brass line runs along Y |
| ORRA-0500_CivicFlag | primary | 2.84 x 1.48 x 7.45 | one-off | 11,208 | 5 | centre of the foot at ground level; the flag flies along +X |
| ORRA-0481_WelcomeSign_Blank | companion | 3.3 x 0.91 x 2.33 | one-off | 31,444 | 4 | centre between the piers at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-0482_CooperativeSignboard_Blank | companion | 3.12 x 0.16 x 0.61 | one-off | 11,464 | 1 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y) |
| ORRA-0483_MarketDirectionSign_Blank | companion | 1.35 x 0.37 x 2.88 | one-off | 6,636 | 3 | centre of the post at ground level; the arrow points along +X |
| ORRA-0484_RiverCrossingMarker_Blank | companion | 1.58 x 0.83 x 1.87 | one-off | 8,330 | 2 | centre of the stone at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-0485_FarmRouteMarker_Blank | companion | 0.99 x 0.85 x 2.01 | one-off | 7,684 | 2 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-0486_MountainTrailMarker_Blank | companion | 1.34 x 1 x 2.02 | one-off | 22,588 | 4 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-0487_LaneNumberSign_Blank | companion | 0.35 x 0.05 x 0.27 | one-off | 3,352 | 1 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y) |
| ORRA-0489_BerthNumberPlate_Blank | companion | 0.4 x 0.06 x 0.54 | one-off | 2,676 | 2 | centre of the plate's back on the wall line y = 0; the sign faces -Y (Unreal: +Y) |
| ORRA-0491_ClinicHoursSign_Blank | companion | 0.56 x 0.1 x 1.02 | one-off | 6,932 | 2 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y) |
| ORRA-0492_SchoolEntranceSign_Blank | companion | 2.16 x 0.32 x 2.38 | one-off | 14,860 | 4 | centre between the posts at ground level; both faces are finished |
| ORRA-0493_LibrarySign_Blank | companion | 0.06 x 1.04 x 0.84 | one-off | 7,248 | 3 | wall line y = 0 below the bracket; the sign stands out from the wall along -Y (Unreal: +Y) and is read from both sides |
| ORRA-0497_ClosedGateSign_Blank | companion | 0.86 x 0.04 x 0.74 | one-off | 5,664 | 1 | middle between the two hooks, at the bar they hang on (0.81 m apart); the sign hangs down |
| ORRA-0498_PlotMarker_Blank | companion | 0.72 x 0.51 x 1.35 | one-off | 3,422 | 2 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-0499_MeridianTrailSign_Blank | companion | 0.94 x 0.94 x 2.4 | one-off | 4,896 | 5 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y), the brass line runs along Y |
| ORRA-0491_ClinicHoursSign_Closed | companion | 0.56 x 0.1 x 1.02 | one-off | 9,940 | 2 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y) |
| ORRA-0488_TownMapBoard_Empty | companion | 1.82 x 1.26 x 2.42 | one-off | 13,160 | 4 | between the two posts' front at ground level; readers stand on the -Y side (Unreal: +Y) |
| ORRA-0488_TownMapBoard_MapSheet | companion | 1.11 x 0.58 x 0.46 | one-off | 12 | 0 | same origin as ORRA-0488_TownMapBoard: put both at the same place |
| ORRA-0500_CivicFlag_Pole | companion | 1.48 x 1.48 x 7.45 | one-off | 7,940 | 5 | centre of the foot at ground level; the flag flies along +X |
| ORRA-0500_CivicFlag_Cloth | companion | 2.1 x 0 x 1.4 | one-off | 2,920 | 0 | upper corner at the pole; the cloth runs along +X and hangs down |
| ORRA-0487_LaneNumberSign_Tile0 | companion | 0.09 x 0.02 x 0.15 | one-off | 904 | 1 | centre of the back; fits the fields of ORRA-0487 at x = 0 and x = 0.100, y = -0.026 |
| ORRA-0487_LaneNumberSign_Tile1 | companion | 0.09 x 0.02 x 0.15 | one-off | 708 | 1 | centre of the back; fits the fields of ORRA-0487 at x = 0 and x = 0.100, y = -0.026 |
| ORRA-0487_LaneNumberSign_Tile2 | companion | 0.09 x 0.02 x 0.15 | one-off | 804 | 1 | centre of the back; fits the fields of ORRA-0487 at x = 0 and x = 0.100, y = -0.026 |
| ORRA-0487_LaneNumberSign_Tile3 | companion | 0.09 x 0.02 x 0.15 | one-off | 932 | 1 | centre of the back; fits the fields of ORRA-0487 at x = 0 and x = 0.100, y = -0.026 |
| ORRA-0487_LaneNumberSign_Tile4 | companion | 0.09 x 0.02 x 0.15 | one-off | 800 | 1 | centre of the back; fits the fields of ORRA-0487 at x = 0 and x = 0.100, y = -0.026 |
| ORRA-0487_LaneNumberSign_Tile5 | companion | 0.09 x 0.02 x 0.15 | one-off | 944 | 1 | centre of the back; fits the fields of ORRA-0487 at x = 0 and x = 0.100, y = -0.026 |
| ORRA-0487_LaneNumberSign_Tile6 | companion | 0.09 x 0.02 x 0.15 | one-off | 1,060 | 1 | centre of the back; fits the fields of ORRA-0487 at x = 0 and x = 0.100, y = -0.026 |
| ORRA-0487_LaneNumberSign_Tile7 | companion | 0.09 x 0.02 x 0.15 | one-off | 708 | 1 | centre of the back; fits the fields of ORRA-0487 at x = 0 and x = 0.100, y = -0.026 |
| ORRA-0487_LaneNumberSign_Tile8 | companion | 0.09 x 0.02 x 0.15 | one-off | 1,188 | 1 | centre of the back; fits the fields of ORRA-0487 at x = 0 and x = 0.100, y = -0.026 |
| ORRA-0487_LaneNumberSign_Tile9 | companion | 0.09 x 0.02 x 0.15 | one-off | 1,076 | 1 | centre of the back; fits the fields of ORRA-0487 at x = 0 and x = 0.100, y = -0.026 |

### Notes per asset

* **ORRA-0461_LimestoneMasonry**: Coursed coastal limestone with lime mortar, blocks 36 to 78 cm long in seven courses. Best on walls seen from more than 5 m; close up use the modelled wall pieces.
* **ORRA-0462_PlasterDamp**: Old lime plaster with damp areas, salt lines, hairlines and a few places where the top coat has come off. The rows of the kit's clean plaster (M_BM_LimePlaster) go well beside it.
* **ORRA-0463_TimberPaintChipped**: Upright painted boards, 15 to 18 cm wide, the paint chipped down to grey wood, with rust below the nails.
* **ORRA-0464_CopperSheetPatina**: Copper sheets of 0.5 x 1 m with folded seams, mostly green, brown where the rain does not reach. Metallic is 0 on the green and up to 0.9 on the bare parts.
* **ORRA-0465_IronPanelRusted**: Riveted iron plates of 1 m, black skin going over to rust, with run-off below the rivets. Metallic follows the black skin.
* **ORRA-0466_GlazedWallTile**: Hand-glazed wall tiles of 12.5 cm in slate blue, bone and sage; every fourth tile carries raised waves. Roughness about 0.2 on the glaze.
* **ORRA-0467_ClayRoofWave**: Whole roof surface of wavy clay tiles, ten rows of ten on 2 m. For distant roofs and LODs only; near roofs use the modelled tiles.
* **ORRA-0468_SailclothRough**: Coarse sailcloth with single threads and one stitched seam per tile, 0.5 m.
* **ORRA-0469_RopeMat**: Weathered hemp rope: eight ropes of 31 mm side by side. For a rope mesh use one eighth of the V range per turn.
* **ORRA-0470_RiverSedimentDark**: Dark river silt with ripple marks, half-buried pebbles and a wet film in the hollows. The wet film is in the roughness, not in the colour alone.
* **ORRA-0471_FarmSoilPacked**: Trodden farm track: crumbs, small stones, straw and drying cracks.
* **ORRA-0472_CobbleWet**: Rounded sea cobbles of 12 to 17 cm with rain standing in the joints. For flat streets seen from a distance; walkable streets use the modelled road pieces.
* **ORRA-0473_DryStonePath**: Path of irregular flat stones laid dry in sand, stones of about 40 cm.
* **ORRA-0474_TimberPlanksOld**: Unpainted deck planks, silver grey, 20 cm wide, with butt joints and nails.
* **ORRA-0475_ShingleBeach**: Beach shingle of 1 to 7 cm in finer and coarser drifts.
* **ORRA-0476_CliffThinBeds**: Thin-bedded cliff: sandstone ledges, crumbling shale and two shell beds, 3 m. Use world-aligned mapping so that the beds stay level.
* **ORRA-0477_DecalMoss**: Moss cushions, thick in the middle and broken up at the edge, 1 m. Turn it freely.
* **ORRA-0478_DecalDampStreaks**: Run-off stains, 1 m wide and high. The wet line is at the top edge: place it right below the sill or the gutter and do not turn it.
* **ORRA-0479_DecalDirtBoots**: Trodden dirt with scuffs and four prints of nailed leather soles, 1 m; the walker goes towards +Y (Unreal: -Y). Do not repeat it closely, prints are noticed.
* **ORRA-0480_DecalPlasterCracks**: Hairline crack across the plaster with branches and two small chips, 1 m. Turn, mirror and scale it between 0.6 and 1.5.
* **ORRA-0481_WelcomeSign**: Sign for the way into town: painted oak board between two limestone piers with lamps, a planted strip at its foot, 3.3 m wide, 2.4 m high. Raised letters: WELCOME TO BELLMOUTH.
* **ORRA-0482_CooperativeSignboard**: Long sign for the front of the harbor cooperative, 3.1 x 0.64 m, with a rope moulding, two round picture plates (fish, boat) and a copper cap. Raised letters: HARBOR COOPERATIVE.
* **ORRA-0483_MarketDirectionSign**: Single direction sign: red arrow board on chains under a forged bracket, 2.8 m high, underside of the board at 1.96 m. Both faces are finished; the arrow points along +X. Raised letters: MARKET.
* **ORRA-0484_RiverCrossingMarker**: Marker stone for the way to a ford or bridge, 1.2 m high, with a slate plate, a raised arrow and a water gauge beside it (marks every 10 cm from the ground, red every metre). The arrow points along +X; turn it by hand in the source for the other direction. Raised letters: RIVER CROSSING.
* **ORRA-0485_FarmRouteMarker**: Country marker: a natural pole with two hand-cut boards and a sheaf of straw tied to it, 1.7 m high. The boards point along +X. Raised letters: FARMS; the small board shows a house.
* **ORRA-0486_MountainTrailMarker**: Trail marker: a cairn of about 33 stones round a pole with a pale-red-pale paint band, 2.0 m high. The band is the trail mark; repeat it on trees and rocks. The board points along +X and a little uphill. Raised letters: TRAIL.
* **ORRA-0487_LaneNumberSign**: House and lane number in glazed tiles under a forged frame, 35 x 28 cm. Shows a house and the number 12; for other numbers take the empty frame and the ten loose tiles.
* **ORRA-0488_TownMapBoard**: Map desk under a small shingled roof with a lamp, 1.8 m wide, 2.4 m high; the desk is tilted by 38 degrees and its middle stands at 1.02 m. With the map sheet; the sheet has its own material slot.
* **ORRA-0489_BerthNumberPlate**: Painted board in a cast iron frame for a berth on a quay wall or a flat pile, 40 x 54 cm with its mooring ring. Shows the number 7.
* **ORRA-0490_FerryTimetableBoard**: Ferry board on two harbor piles, 2.4 m wide and high, with a lamp. Six lines of four slats, all blank: 24 writing fields (`M_BM_SignField`), each showing the texture once. The heading shows a ferry, out and back. The station board ORRA-0417 has pegs on rails instead.
* **ORRA-0491_ClinicHoursSign**: Wall sign for the clinic, 0.62 x 1.04 m: leaf mark, slate with five lines (one to five strokes, the rest left free for the hours) and a small hanging board. Raised letters: CLINIC and OPEN.
* **ORRA-0492_SchoolEntranceSign**: School sign on two posts, 2.0 m wide, 2.3 m high, with cut-out houses, trees and a low sun along the top and a counting frame at children's height. The beads are fixed (three, five and seven on the left). Raised letters on both faces: SCHOOL.
* **ORRA-0493_LibrarySign**: Library sign on a forged wall bracket, reaches 1.05 m out: a carved open book, pages towards +X and covers towards -X, with a name board below. Hang it with the lowest edge at 2.4 m or more. Raised letters on both faces: LIBRARY.
* **ORRA-0494_CraftsEmblem**: Carved round for the space over a doorway, 0.91 m across, 1.1 m high with its small ledge: mallet and chisel before a cog ring over two waves. No words. Leave 0.6 m between the door head and the centre.
* **ORRA-0495_WaterSourceMarker**: Cast post with a glazed drop on both sides, 1.3 m high, for wells, taps and fountains (ORRA-0241 and following). No words.
* **ORRA-0496_VergeMarker**: Small enamel plate with a leaf on a twisted stake, behind a low row of iron hoops, 1.25 m long, 0.67 m high. Repeat every 1.12 m along a verge. No words.
* **ORRA-0497_ClosedGateSign**: Red board on two chains with hooks, 0.78 x 0.42 m, for a closed gate, a barrier or a works entrance: no-entry ring and two wrenches on both faces. Raised letters: CLOSED.
* **ORRA-0498_PlotMarker**: Corner peg of a building plot, 0.9 m high, 0.3 m of it continues into the ground, with a number plate, a string and a flagged lath. Shows the number 14.
* **ORRA-0499_MeridianTrailSign**: Trail sign for the survey line: a pale and a dark stone half with a brass line between them, a round head and a small desk with one blank writing field (42 x 27 cm). 2.4 m high. Turn it so that the pale half looks to the sun. Raised letters: MERIDIAN TRAIL.
* **ORRA-0500_CivicFlag**: Flagpole on a stepped stone foot, 7.35 m high, with cleat, rope and the civic mark in brass on top. The flag (2.1 x 1.4 m) is part of the mesh and does not move; take pole and flat flag separately for moving cloth.
* **ORRA-0481_WelcomeSign_Blank**: Sign for the way into town: painted oak board between two limestone piers with lamps, a planted strip at its foot, 3.3 m wide, 2.4 m high. Board without words; the field between the mark and the waves is 2.0 x 0.55 m.
* **ORRA-0482_CooperativeSignboard_Blank**: Long sign for the front of the harbor cooperative, 3.1 x 0.64 m, with a rope moulding, two round picture plates (fish, boat) and a copper cap. Field for your own words: 1.8 x 0.45 m.
* **ORRA-0483_MarketDirectionSign_Blank**: Single direction sign: red arrow board on chains under a forged bracket, 2.8 m high, underside of the board at 1.96 m. Both faces are finished; the arrow points along +X. Without the word.
* **ORRA-0484_RiverCrossingMarker_Blank**: Marker stone for the way to a ford or bridge, 1.2 m high, with a slate plate, a raised arrow and a water gauge beside it (marks every 10 cm from the ground, red every metre). The arrow points along +X; turn it by hand in the source for the other direction. Without words.
* **ORRA-0485_FarmRouteMarker_Blank**: Country marker: a natural pole with two hand-cut boards and a sheaf of straw tied to it, 1.7 m high. The boards point along +X. Without the word.
* **ORRA-0486_MountainTrailMarker_Blank**: Trail marker: a cairn of about 33 stones round a pole with a pale-red-pale paint band, 2.0 m high. The band is the trail mark; repeat it on trees and rocks. The board points along +X and a little uphill. Without the word.
* **ORRA-0487_LaneNumberSign_Blank**: House and lane number in glazed tiles under a forged frame, 35 x 28 cm. Two empty fields for the loose number tiles.
* **ORRA-0489_BerthNumberPlate_Blank**: Painted board in a cast iron frame for a berth on a quay wall or a flat pile, 40 x 54 cm with its mooring ring. Without the number: put a loose tile of ORRA-0487 at 1.3 times size on the field, or your own.
* **ORRA-0491_ClinicHoursSign_Blank**: Wall sign for the clinic, 0.62 x 1.04 m: leaf mark, slate with five lines (one to five strokes, the rest left free for the hours) and a small hanging board. Without words.
* **ORRA-0492_SchoolEntranceSign_Blank**: School sign on two posts, 2.0 m wide, 2.3 m high, with cut-out houses, trees and a low sun along the top and a counting frame at children's height. The beads are fixed (three, five and seven on the left). Without the word.
* **ORRA-0493_LibrarySign_Blank**: Library sign on a forged wall bracket, reaches 1.05 m out: a carved open book, pages towards +X and covers towards -X, with a name board below. Hang it with the lowest edge at 2.4 m or more. Without the word.
* **ORRA-0497_ClosedGateSign_Blank**: Red board on two chains with hooks, 0.78 x 0.42 m, for a closed gate, a barrier or a works entrance: no-entry ring and two wrenches on both faces. Without the word.
* **ORRA-0498_PlotMarker_Blank**: Corner peg of a building plot, 0.9 m high, 0.3 m of it continues into the ground, with a number plate, a string and a flagged lath. Without the number: the loose tiles of ORRA-0487 fit at 0.75 times size.
* **ORRA-0499_MeridianTrailSign_Blank**: Trail sign for the survey line: a pale and a dark stone half with a brass line between them, a round head and a small desk with one blank writing field (42 x 27 cm). 2.4 m high. Turn it so that the pale half looks to the sun. Without words.
* **ORRA-0491_ClinicHoursSign_Closed**: Wall sign for the clinic, 0.62 x 1.04 m: leaf mark, slate with five lines (one to five strokes, the rest left free for the hours) and a small hanging board. Raised letters: CLINIC and CLOSED.
* **ORRA-0488_TownMapBoard_Empty**: Map desk under a small shingled roof with a lamp, 1.8 m wide, 2.4 m high; the desk is tilted by 38 degrees and its middle stands at 1.02 m. Empty frame; the sheet is a separate mesh with the same origin.
* **ORRA-0488_TownMapBoard_MapSheet**: Loose map sheet for the board, 1.11 x 0.74 m, UV 0 to 1, one material slot. The drawing is a made-up coast, not Bellmouth: swap the texture when the map is final.
* **ORRA-0500_CivicFlag_Pole**: Flagpole on a stepped stone foot, 7.35 m high, with cleat, rope and the civic mark in brass on top. Pole without flag. The flag's upper corner belongs at (0.075, -0.052, 6.72) m.
* **ORRA-0500_CivicFlag_Cloth**: The flag alone, flat, 2.1 x 1.4 m, 42 x 16 quads, for cloth simulation or a wind material. Pin the vertices at x = 0. No collision.
* **ORRA-0487_LaneNumberSign_Tile0**: Loose number tile with the digit 0, 9.4 x 15 cm, for lane signs, plot markers and berths. Scale it up for larger plates.
* **ORRA-0487_LaneNumberSign_Tile1**: Loose number tile with the digit 1, 9.4 x 15 cm, for lane signs, plot markers and berths. Scale it up for larger plates.
* **ORRA-0487_LaneNumberSign_Tile2**: Loose number tile with the digit 2, 9.4 x 15 cm, for lane signs, plot markers and berths. Scale it up for larger plates.
* **ORRA-0487_LaneNumberSign_Tile3**: Loose number tile with the digit 3, 9.4 x 15 cm, for lane signs, plot markers and berths. Scale it up for larger plates.
* **ORRA-0487_LaneNumberSign_Tile4**: Loose number tile with the digit 4, 9.4 x 15 cm, for lane signs, plot markers and berths. Scale it up for larger plates.
* **ORRA-0487_LaneNumberSign_Tile5**: Loose number tile with the digit 5, 9.4 x 15 cm, for lane signs, plot markers and berths. Scale it up for larger plates.
* **ORRA-0487_LaneNumberSign_Tile6**: Loose number tile with the digit 6, 9.4 x 15 cm, for lane signs, plot markers and berths. Scale it up for larger plates.
* **ORRA-0487_LaneNumberSign_Tile7**: Loose number tile with the digit 7, 9.4 x 15 cm, for lane signs, plot markers and berths. Scale it up for larger plates.
* **ORRA-0487_LaneNumberSign_Tile8**: Loose number tile with the digit 8, 9.4 x 15 cm, for lane signs, plot markers and berths. Scale it up for larger plates.
* **ORRA-0487_LaneNumberSign_Tile9**: Loose number tile with the digit 9, 9.4 x 15 cm, for lane signs, plot markers and berths. Scale it up for larger plates.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CandleWax | 0.25 | 256 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_CivicFlag | 1.5 | 1024 px |  |
| M_BM_ClayRoofWave | 2.0 | 2048 px |  |
| M_BM_CliffThinBeds | 3.0 | 2048 px |  |
| M_BM_CobbleWet | 2.0 | 2048 px |  |
| M_BM_CopperSheetPatina | 2.0 | 2048 px |  |
| M_BM_DecalDampStreaks | 1.0 | 1024 px |  |
| M_BM_DecalDirtBoots | 1.0 | 1024 px |  |
| M_BM_DecalMoss | 1.0 | 1024 px |  |
| M_BM_DecalPlasterCracks | 1.0 | 1024 px |  |
| M_BM_DryStonePath | 2.0 | 2048 px |  |
| M_BM_FarmSoilPacked | 2.0 | 2048 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_GlazedWallTile | 1.0 | 2048 px |  |
| M_BM_HarborCopperPatina | 1.0 | 1024 px |  |
| M_BM_IronPanelRusted | 2.0 | 2048 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LimestoneMasonry | 2.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LinenClay | 1.0 | 1024 px |  |
| M_BM_MapSheet | 1.0 | 1024 px |  |
| M_BM_PaintRedClay | 1.0 | 1024 px |  |
| M_BM_PlasterDamp | 2.0 | 2048 px |  |
| M_BM_RiverSedimentDark | 2.0 | 2048 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_RopeMat | 0.25 | 1024 px |  |
| M_BM_SailclothRough | 0.5 | 1024 px |  |
| M_BM_ShingleBeach | 2.0 | 2048 px |  |
| M_BM_SignField | 1.0 | 1024 px |  |
| M_BM_SignPaintBlue | 1.0 | 1024 px |  |
| M_BM_SignPaintGreen | 1.0 | 1024 px |  |
| M_BM_SoilTilled | 1.0 | 1024 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_StrawPacked | 0.5 | 1024 px |  |
| M_BM_TimberPaintChipped | 2.0 | 2048 px |  |
| M_BM_TimberPlanksOld | 2.0 | 2048 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 52 passed clean, 17 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0482_CooperativeSignboard: degenerate_triangles: 6 of 16904 triangles have (near) zero area
* ORRA-0485_FarmRouteMarker: texel_density: M_BM_RopeFibre: 3.14x the density its 0.125 m tile implies
* ORRA-0486_MountainTrailMarker: texel_density: M_BM_RopeFibre: 2.86x the density its 0.125 m tile implies
* ORRA-0490_FerryTimetableBoard: texel_density: M_BM_RopeFibre: 2.24x the density its 0.125 m tile implies; M_BM_SignField: 4.87x the density its 1.0 m tile implies
* ORRA-0493_LibrarySign: uv_area: 88 of 11424 triangles (0.77%) have no UV area
* ORRA-0494_CraftsEmblem: texel_density: M_BM_CastIron: 0.5x the density its 1.0 m tile implies
* ORRA-0498_PlotMarker: texel_density: M_BM_RopeFibre: 4.01x the density its 0.125 m tile implies
* ORRA-0499_MeridianTrailSign: texel_density: M_BM_SignField: 2.97x the density its 1.0 m tile implies
* ORRA-0500_CivicFlag: texel_density: M_BM_RopeFibre: 3.44x the density its 0.125 m tile implies
* ORRA-0482_CooperativeSignboard_Blank: degenerate_triangles: 6 of 11464 triangles have (near) zero area
* ORRA-0485_FarmRouteMarker_Blank: texel_density: M_BM_RopeFibre: 3.14x the density its 0.125 m tile implies
* ORRA-0486_MountainTrailMarker_Blank: texel_density: M_BM_RopeFibre: 2.86x the density its 0.125 m tile implies
* ORRA-0493_LibrarySign_Blank: uv_area: 88 of 7248 triangles (1.21%) have no UV area
* ORRA-0498_PlotMarker_Blank: texel_density: M_BM_RopeFibre: 4.01x the density its 0.125 m tile implies
* ORRA-0499_MeridianTrailSign_Blank: texel_density: M_BM_SignField: 2.97x the density its 1.0 m tile implies
* ORRA-0488_TownMapBoard_MapSheet: pivot: origin is 0.794 m outside the bounds
* ORRA-0500_CivicFlag_Pole: texel_density: M_BM_RopeFibre: 3.44x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Known weak points

* Nothing here has been seen in Unreal: scale, displacement, decals and materials are untested there.
* **Large walls show the repeat.** The plaster (0462), the painted boards (0463), the copper (0464) and the cliff (0476) have marks that the eye finds again after two tiles. Break them up with the vertex colours of the kit, the decals or a second scale.
* **The sample panels repeat, on purpose.** Rows 0461 to 0476 use a handful of plain boards, and boards of the same size are the same mesh with another material. They are test boards, not sixteen modelled objects. The manifest marks them `material_sample`, the decal cards `decal_card`.
* The previews of the surfaces are flat panels with a normal map. The depth you see there is shading, not displacement.
* The cobbles (0472) and the path (0473) are for surfaces seen from a distance. Where people walk, use the modelled street pieces of Batch_001, 006 and 011: they have real height and the lower contrast that was asked for.
* The boot prints (0479) are always the same four. Two copies within one view are noticed.
* The map sheet (0488) is an invented coast. It is **not** a map of Bellmouth. Replace the picture when the final layout exists.
* The flag on the pole (0500) is stiff. For movement take `ORRA-0500_CivicFlag_Pole` and `ORRA-0500_CivicFlag_Cloth`. The cloth is one flat sheet and has not been tried in a cloth simulation.
* The beads of the counting frame (0492) and all chains and boards are fixed.
* The lamps of 0481, 0488 and 0490 are meshes with a glowing core. The light itself has to be added in Unreal.
* The figure and the cube in the previews are for scale only; they are not part of any file.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* The letters O, 0 and 8 no longer have a notch where the ring closes. This changes `0481`, `0482`, `0484`, `0487`, `0488`, `0489`, `0491`, `0492`, `0493`, `0496`, `0497` and `0500` where they carry such a letter or number. The outer size of some plates changes by up to 1.3 mm. Origin, connection points, collision and material names are unchanged.
* `0494_CraftsEmblem`: on the head of the mallet, the grain of the wood now runs along the board, before it ran across it.
* Parts that hung free in the air now touch what carries them: the copper cap of `0482_CooperativeSignboard`, the scroll of `0483_MarketDirectionSign`, the arm of `0486_MountainTrailMarker` (32 to 37 mm) and the scroll of `0493_LibrarySign` (20 mm), each also in the version without writing. The sun of the sign over `0492_SchoolEntranceSign` and the mark on top of `0500_CivicFlag_Pole` are joined to their ring. The arm that carries the lantern of `0488_TownMapBoard` is fixed to the roof battens (19 mm below them before). The lower stay of `0493_LibrarySign` no longer runs through the book, and the paint bands and the rope of `0486_MountainTrailMarker` follow the crooked pole (in the version without writing the wood stood out through them). Origin, module size, connection points, collision and material names are unchanged. With the moved parts the outside size changes a little: `0482_CooperativeSignboard` 18 mm lower, `0482_CooperativeSignboard_Blank` 18 mm lower.
