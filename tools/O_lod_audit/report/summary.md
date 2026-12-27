# LOD and performance audit

Made by `tools/O_lod_audit/lod_audit.py` from manifests and file headers. **No frame time, no GPU number: nothing here has run in Unreal.**

* 4,076 meshes in 68 batches, 122.6 million triangles in all. Nobody loads all of it at once.
* **Textures:** the batches carry 5,709 texture files, but only **1,171 are different**. Import each name once into one shared folder: about 3,033 MiB of video memory if every one were loaded at full size, against 11,599 MiB if every batch kept its own copies.
* **Materials:** 480 slot names in all, tinted ones included. The most shared: `M_BM_TimberWeathered` (64), `M_BM_LimestoneWeathered` (61), `M_BM_CastIron` (58), `M_BM_RopeFibre` (54), `M_BM_JointGrit` (50), `M_BM_BrassAged` (44), `M_BM_Terracotta` (38), `M_BM_SailCanvas` (35) (number of batches).
* **Same geometry twice:** 15 groups. Batch_003/ORRA-0146_HarborWaterEdge = Batch_003/ORRA-0146_HarborWaterOpen; Batch_016/ORRA-0461_LimestoneMasonry = Batch_016/ORRA-0462_PlasterDamp = Batch_016/ORRA-0463_TimberPaintChipped = Batch_016/ORRA-0464_CopperSheetPatina = Batch_016/ORRA-0465_IronPanelRusted = Batch_016/ORRA-0467_ClayRoofWave = Batch_016/ORRA-0470_RiverSedimentDark = Batch_016/ORRA-0471_FarmSoilPacked = Batch_016/ORRA-0472_CobbleWet = Batch_016/ORRA-0473_DryStonePath = Batch_016/ORRA-0474_TimberPlanksOld = Batch_016/ORRA-0475_ShingleBeach; Batch_016/ORRA-0477_DecalMoss = Batch_016/ORRA-0479_DecalDirtBoots; Batch_016/ORRA-0478_DecalDampStreaks = Batch_016/ORRA-0480_DecalPlasterCracks = Batch_064/ORRA-1977_DecalMossWetCushions = Batch_064/ORRA-1980_DecalCrackWeeping = Batch_064/ORRA-2477_DecalMossDryRings = Batch_064/ORRA-2480_DecalCrackCrumbled = Batch_064/ORRA-2977_DecalMossScraped = Batch_064/ORRA-2980_DecalCrackPointed; Batch_042/ORRA-0961_LimestoneTooled = Batch_064/ORRA-2968_SailclothDarned; Batch_042/ORRA-0962_PlasterLimewash = Batch_042/ORRA-0963_PaintCrackled = Batch_042/ORRA-0967_ClayPlainTiles

## By category

| Category | Meshes | Triangles, median | Triangles, most | Slots, median | Nanite not needed | Split off the glass |
|---|---|---|---|---|---|---|
| Commerce and facade detail | 371 | 2,648 | 53,822 | 4 | 47 | 58 |
| Containers, resources and inventory props | 120 | 16,215 | 97,890 | 8 | 0 | 20 |
| Doors, windows and glazing | 250 | 2,102 | 25,268 | 4 | 11 | 17 |
| Education, medicine and community | 122 | 19,734 | 84,100 | 10 | 0 | 19 |
| Farms, orchards and gardens | 155 | 21,253 | 188,448 | 4 | 10 | 24 |
| Harbor and coastal structures | 133 | 22,666 | 167,144 | 5 | 1 | 1 |
| Homes, textiles and interiors | 137 | 19,074 | 83,704 | 5 | 0 | 4 |
| Kitchen, bakery and dining | 121 | 9,728 | 106,730 | 6 | 0 | 16 |
| Lighting and street furniture | 126 | 9,900 | 91,316 | 5.5 | 0 | 42 |
| Local wildlife and environmental life | 155 | 31,864 | 126,776 | 3 | 0 | 11 |
| Lore, ruins and old infrastructure | 133 | 96,522 | 675,236 | 5 | 0 | 20 |
| Markets and food supplies | 127 | 28,596 | 98,948 | 8 | 0 | 22 |
| Modular town architecture | 126 | 43,860 | 263,104 | 11 | 0 | 0 |
| Player settlement construction kit | 179 | 6,880 | 75,952 | 3 | 2 | 0 |
| Roads, pathways and circulation | 234 | 16,658 | 269,946 | 3 | 1 | 3 |
| Roofs, galleries and structure | 186 | 6,217 | 85,622 | 5 | 5 | 0 |
| Terrain and geological formations | 134 | 101,753 | 325,877 | 3 | 0 | 0 |
| Tileable visual surfaces and decals | 120 | 12 | 52,482 | 1 | 0 | 0 |
| Trees and woody vegetation | 120 | 45,713 | 202,791 | 3 | 0 | 0 |
| Understory and ground cover | 122 | 11,586 | 86,332 | 2 | 1 | 0 |
| Vehicles and travel scenery | 133 | 34,172 | 199,744 | 10 | 0 | 45 |
| Water, energy and town utilities | 163 | 8,060 | 93,348 | 6 | 0 | 46 |
| Water, shore and wet ground | 237 | 21,104 | 188,036 | 2 | 113 | 2 |
| Wayfinding and civic identity | 250 | 9,930 | 100,102 | 7 | 4 | 33 |
| Workshop and trades | 122 | 26,917 | 92,704 | 8 | 0 | 16 |

## Heaviest pieces

| Piece | Batch | Triangles | Slots | LOD1 (25 %) from | LOD2 (6 %) from |
|---|---|---|---|---|---|
| ORRA-1459_ResearchAnnex_Portico | 041 | 675,236 | 13 | 26.6 m | 53.2 m |
| ORRA-1454_SignalTower_LongCabin | 041 | 644,406 | 11 | 24.2 m | 48.4 m |
| ORRA-1445_HouseShell_Longhouse | 041 | 492,538 | 5 | 27.7 m | 55.4 m |
| ORRA-0459_ResearchAnnex | 017 | 434,524 | 12 | 23 m | 45.9 m |
| ORRA-2454_SignalTower_IvyTower | 067 | 424,150 | 10 | 21.9 m | 43.8 m |
| ORRA-0454_SignalTower | 017 | 405,302 | 13 | 24.4 m | 48.8 m |
| ORRA-1453_ObservatoryDome_Great | 041 | 395,560 | 8 | 31 m | 61.9 m |
| ORRA-2959_ResearchAnnex_BoardedAndBraced | 067 | 380,578 | 12 | 26.3 m | 52.6 m |
| ORRA-2453_ObservatoryDome_TreeThroughRibs | 067 | 371,753 | 7 | 25.3 m | 50.7 m |
| ORRA-1450_UndergroundEntrance_TripleGate | 041 | 363,676 | 5 | 29.3 m | 58.7 m |
| ORRA-2444_ObservationShelter_MossDome | 067 | 356,603 | 6 | 19.5 m | 39 m |
| ORRA-2445_HouseShell_TreeInside | 067 | 353,064 | 7 | 24.2 m | 48.5 m |
| ORRA-2954_SignalTower_Scaffolded | 067 | 344,212 | 14 | 31.3 m | 62.6 m |
| ORRA-2953_ObservatoryDome_CanvasCover | 067 | 340,444 | 11 | 29.8 m | 59.6 m |
| ORRA-0445_HouseShell | 017 | 340,054 | 5 | 24.9 m | 49.9 m |
| ORRA-1621_SeepCliff_8m | 050 | 325,877 | 4 | 23.4 m | 46.8 m |
| ORRA-1627_TufaLedge_CurtainAndPillar | 050 | 317,012 | 4 | 20.1 m | 40.3 m |
| ORRA-1458_MemorialStair_Wide | 041 | 305,228 | 3 | 22.2 m | 44.3 m |
| ORRA-2628_RoofFallCave_Skylight | 050 | 299,903 | 7 | 26.1 m | 52.2 m |
| ORRA-0453_ObservatoryDome | 017 | 291,210 | 6 | 26.4 m | 52.8 m |
| ORRA-1456_GlyphPanel_ThreeSlabs | 041 | 290,178 | 2 | 12.9 m | 25.9 m |
| ORRA-1628_SpringCave_DryStep | 050 | 283,902 | 8 | 28.7 m | 57.4 m |
| ORRA-0116_StoneFootbridge | 001 | 269,946 | 2 | 16.9 m | 33.7 m |
| ORRA-2459_ResearchAnnex_GlasshouseWing | 067 | 268,255 | 10 | 22 m | 43.9 m |
| ORRA-2458_MemorialStair_RootHeaved | 067 | 265,669 | 5 | 25.1 m | 50.1 m |

## Look at these first (441)

Not faults. They stand out in their category; a landmark may. `assets.csv` has all of them.

| Piece | Why |
|---|---|
| ORRA-1459_ResearchAnnex_Portico | 7 times the median of its category; many materials |
| ORRA-1454_SignalTower_LongCabin | 7 times the median of its category |
| ORRA-1445_HouseShell_Longhouse | 5 times the median of its category |
| ORRA-0454_SignalTower | many materials |
| ORRA-1453_ObservatoryDome_Great | many collision hulls |
| ORRA-2954_SignalTower_Scaffolded | many materials |
| ORRA-1627_TufaLedge_CurtainAndPillar | many collision hulls |
| ORRA-2628_RoofFallCave_Skylight | many collision hulls |
| ORRA-1628_SpringCave_DryStep | many collision hulls |
| ORRA-0116_StoneFootbridge | 16 times the median of its category |
| ORRA-1016_ApartmentsCorner | 6 times the median of its category; many collision hulls |
| ORRA-1013_WarehouseTwinGable | 5 times the median of its category; many collision hulls |
| ORRA-1009_MerchantHouseArcade | 5 times the median of its category; many collision hulls |
| ORRA-1516_ApartmentsQuay | 5 times the median of its category; many materials; many collision hulls |
| ORRA-2128_WindowCave_RaisedChamber | many collision hulls |
| ORRA-2512_CouncilHallRepaired | 5 times the median of its category; many materials; many collision hulls |
| ORRA-2629_HalfDownShelter_RoofSlab | many collision hulls |
| ORRA-1509_MerchantHouseQuay | many materials; many collision hulls |
| ORRA-2129_ArchShelter_RockBench | many collision hulls |
| ORRA-1629_WeepShelter_FourBasins | many collision hulls |
| ORRA-1636_SpringMarsh_SedgeHumps | many collision hulls |
| ORRA-1415_StreetCrossover_TwoLevers | 6 times the median of its category |
| ORRA-2627_FallenLedge_Ramp | many collision hulls |
| ORRA-1633_SeepShingle_8m | many collision hulls |
| ORRA-2516_ApartmentsRepaired | many materials; many collision hulls |
| ORRA-1204_StubbleField_CartRuts | 9 times the median of its category |
| ORRA-1145_CisternHall_Arcades | 9 times the median of its category; many collision hulls |
| ORRA-1153_SpringHouse_ThreeArches | 9 times the median of its category; many materials |
| ORRA-2509_MerchantHouseRepaired | many materials |
| ORRA-1513_WarehouseQuay | many materials; many collision hulls |
| ORRA-0112_CulvertEntrance | 11 times the median of its category |
| ORRA-2645_CisternGreen_Basin | 9 times the median of its category |
| ORRA-1405_SteamFerry_TwoDecks | 5 times the median of its category; many materials |
| ORRA-1512_CouncilHallQuay | many collision hulls |
| ORRA-0016_CourtyardApartments | many collision hulls |
| ORRA-2132_SheetSlab_PeelingDome | many collision hulls |
| ORRA-2009_MerchantHouseHill | many materials; many collision hulls |
| ORRA-2012_CouncilHallHill | many collision hulls |
| ORRA-1656_GravelHigh_ScouredLag | 8 times the median of its category |
| ORRA-1012_CouncilHallPavilions | many collision hulls |

## How the distances are worked out

Screen 1080 pixels high, 90 degrees wide. Half of the triangles face the camera. A reduced mesh starts where a triangle would shrink below 4 pixels: 25 % of the triangles at twice that distance, 6 % at four times. With Nanite you do not need these meshes; the numbers are for machines and platforms without it, and for skeletal meshes.
`vanish_m` is where the piece becomes smaller than a share of the screen height (Modular town architecture 0.4%, Roofs, galleries and structure 0.6%, Terrain and geological formations 0.4%, Water, shore and wet ground 0.6%, Trees and woody vegetation 0.6%, Harbor and coastal structures 0.6%, Lore, ruins and old infrastructure 0.6%, Roads, pathways and circulation 0.6%, Vehicles and travel scenery 0.8%, everything_else 1.2%). Use it as the first value of `Max Draw Distance` or of a cull distance volume, then look.
Video memory assumes BC7 for colour and masks, BC5 for normals, BC4 for height, with mip maps. Streaming loads much less.
