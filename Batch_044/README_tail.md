## Pictures
`previews/<name>.png` shows the sunny side, `<name>_rear.png` the other side (exposure raised), `<name>_detail.png` a close view. The white figure is 1.75 m tall, the cube 1 m. Hillside pieces stand on
the slope they are made for. `_assembly_quay.png`, `_assembly_hill.png` and `_assembly_repaired.png` place pieces only by their connection points. The `scene_*.png` pictures show groups with a simple ground; ground, water and
figures in them are not part of the batch.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder. The buildings come from the 34 JSON files in `specs/`; `building_generator.py` and the `orra_arch_*.py` files are the building generator of
`tools/A_building_generator`, extended here by `site_parts.py` (porches, docks, damp courses, retaining walls, patches, shores). Wall panels, corners, bays, gateways and market halls come from `wall_sites.py` (quayside),
`wall_hill.py` (hillside) and `wall_repair.py` (repaired).

## What was measured
On the 35 buildings made from `specs/` (all measured on the finished mesh): no wall, post or stair stands in a door or passage, clear sizes of at least 0.95 x 2.10 m, wall skins at the stated thickness, a walking
surface at every floor height, roof over the whole footprint, stair risers of 0.150 to 0.195 m. The first run of this test found real faults, which are corrected: an inner wall in a front door (1516), gallery and hoist
brackets in front of doors (1508, 1516, 2008), upper galleries without an end rail (1516, 2516) and slates coming through the clay tiles at a roof joint (2510). Left on purpose: the flood boards in the arcade ends of 1512
and the walled-up arcade bays of 2512. Small remainders on six buildings: parts that lie in one plane over 0.05 to 0.11 m2, at porch feet and behind the stair of 2009.

A body of 0.36 m radius and 1.92 m height walks from the street through every open door and up every stair of the 32 pieces with floors, once against the collision hulls and once against the visible surface
(`validation/walk_report.json`, tool: `tools/Q_walk_check`). It reaches every floor of all 32. It is a grid test, not a replacement for a walk with the real character in Unreal.

On all 62 meshes: faces point outward (`validation/orientation_report.json`); names, sizes, collision hulls, UVs and normals were compared after re-importing the FBX files (`validation/validation_report.md`).
Wall ends meet their neighbours; where rubble or repaired stones end a wall, single stones are cut a little differently on both sides (listed as `seam_x` notes in the report).

## Known weak points
* **Triangle counts:** 17 of the 62 meshes are above 100,000 (`1508`, `1509`, `1511`, `1512`, `1513`, `1516`, `1520`, `2009` to `2013`, `2509`, `2512`, `2513`, `2516`, `2520`); the heaviest is `1516` with 224,054. Roof tiles, corner stones and patch bricks are single modelled pieces. Fine for Nanite, too heavy without it. There are no manual LODs.
* **Ground is not included.** Hillside pieces need terrain that follows the heights in the table; otherwise the stepped footings hang free or are buried. Their undersides are not made to be seen.
* **Retaining walls end** where the plot ends. Their free ends are finished, but they need the next wall or a bank of earth behind them.
* **Rubble** on the buildings is a texture on a slightly uneven sheet; 1501, 2001 and 2501 are built stone by stone. Side by side, close up, the difference shows.
* **Repairs are modelled in place.** Patches, cracks, tie plates and shores cannot be switched off. If you place the same repaired piece twice in one street, the same patch shows twice.
* **Family likeness:** windows, shutters, hoods, gutters and chimneys are the designs of Batch_005.
* **Council halls 1512, 2012 and 2512** can only be entered as far as the arcade; the windows show dark backing, not rooms.
* **Interiors** are bare and need light in Unreal: with the low sun alone they are very dark. Doors do not move.
* **Collision** is a simple hull per wall section. Shutters, hoods, signs and the balusters of railings are only roughly covered or not at all.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `2016_ApartmentsHill` (Lower, Middle, Upper), `2019`, `2503` and `2519_StairTowerRepaired`: open wall and roof ends closed, the head of the slates is bedded, doubled faces removed. `2505_CurvedCornerRepaired`: open edge at the end jambs closed. `1505` and `2005` were built again with the same parts so that source and mesh agree (nothing visible changes). Origin, size, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1509_MerchantHouseQuay`, `1512_CouncilHallQuay`, `1519_StairTowerQuay`, `2011_ChapelHill`, `2012_CouncilHallHill`, `2511_ChapelRepaired` and `2512_CouncilHallRepaired`: the spikes on the tops of hip roofs and roof lanterns now stand on a small metal boot that covers the ends of the four hip rolls; before, there were black gaps around the foot. In `2012` the corner stones that were only 6 to 7 cm high, at the level of the upper ground, are left out. Origin, size, connection points, collision and material names are unchanged.
* `1503_TimberFrameQuay` and `2003_TimberFrameHill`: the lining of doors and windows now lies 2 mm in front of the posts, and posts that overlap lie 1.5 mm apart; before, they shared a plane and could flicker. Origin, size, connection points, collision and material names are unchanged.
* `2512_CouncilHallRepaired`: in the open arches of the ground floor a strip of stone lay in the same plane as the paving and showed through it. The strip is gone. Origin, size, connection points, collision and material names are unchanged.
* `2515_PierDwellingRepaired`: the patch of boards on the back wall was there twice; now it is there once. Origin, size, connection points, collision and material names are unchanged.
* `2517_ArcadeBayRepaired`, `2518_ArchwayRepaired` and `2520_MarketHallRepaired`: the mortar and the plaster behind the brick now end 3 to 12 mm before the edges, so they no longer share a plane with the linings, the coping and the brick corners. Origin, size, connection points, collision and material names are unchanged.
* Forty-two houses and house fronts of this batch: the irons of the open shutters lie on the shutters (they stood up to 27 mm in front of them), the railings round the stair openings reach their corner posts (15 to 35 mm short), the door rings hang in a staple, the hooks of the arcades hang from a joist and the bells from a yoke. Parts that hung free in the air now touch what carries them: the hip ends of `1509`, `1512`, `2012` and `2512`, the louvred screen of `1508_FishermansHouseQuay`, the mooring rings of `1518_WaterGateQuay` (23 to 26 mm), iron bands, wall anchors, lead patches and boards of the repaired houses `2505`, `2506`, `2508`, `2511`, `2513` to `2515` and `2519` (9 to 26 mm). In `1512_CouncilHallQuay` the slate course over the plinth no longer runs across the two open ends of the arcade. The windows in the thin boarded walls sat 17 to 20 mm behind the inside of the wall with an open joint round the frame; a timber strip on the inside now touches wall and frame (`1513`, `1515`, `2008`, `2015`, `2508`, `2515`). The mooring ring of `1510_HillsideCottageQuay` is fixed to the footing (73 mm in front of it before). The raking shores of the repaired houses `2506`, `2508`, `2509`, `2511`, `2512`, `2514` and `2516` lie against the wall (24 to 30 mm of air before), the shore of `2520_MarketHallRepaired` against its post (58 mm beside it before; its collision hull moved with it by 26 cm). The bearers of the granaries `1514`, `2014` and `2514` reach the floor joists, and the stone bench of `2508` stands against the plinth. Origin, module size, connection points and material names are unchanged; apart from `2520` the collision is unchanged too. With the moved parts the outside size changes a little: `2502_PlasterWallRepaired` 12 mm less deep, `2520_MarketHallRepaired` 260 mm shorter.
