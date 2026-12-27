# Checks of the shared materials

480 materials, 357 different texture sets. **ok** = inside the limits, **look** = outside, may be wanted, **wrong** = would be visible or break a rule. Limits: `checks.json`. What each check does: `README.md`.

| Check | ok | look | wrong |
|---|---|---|---|
| textures | 11 | 0 | 0 |
| seam | 456 | 3 | 10 |
| normal length | 469 | 0 | 0 |
| normal blue | 468 | 0 | 1 |
| normal tilt | 463 | 6 | 0 |
| normal green | 469 | 0 | 0 |
| normal strength | 461 | 8 | 0 |
| roughness | 464 | 2 | 0 |
| occlusion | 465 | 0 | 1 |
| metallic | 447 | 19 | 0 |
| albedo | 417 | 35 | 0 |
| baked light | 466 | 0 | 0 |
| texel density | 368 | 17 | 0 |
| tint | 110 | 0 | 0 |
| metal colour | 0 | 20 | 0 |
| height | 95 | 1 | 0 |

## Wrong

**seam** (10)

* Anemone: ORM left-right 2.26 (worst piece 2.10); BC top-bottom 24.61 (worst piece 22.41); 5 of 6 meshes run over the edge in V, ORRA-2937_Anemones_InTheCurrent by 0.22 of the sheet
* ClamShell: BC top-bottom 5.10 (worst piece 1.81); 5 of 10 meshes run over the edge in V, ORRA-0938_Clams_Small by 0.19 of the sheet
* DragonflyWing: ORM top-bottom 1.20 (worst piece 0.70); 7 of 9 meshes run over the edge in V, ORRA-1427_Dragonfly_OnStickTip by 0.16 of the sheet
* RopeFibre: BC left-right 1.51 (worst piece 1.33); 638 of 640 meshes run over the edge in U, ORRA-1093_CraneLatticeFrame_QuayJib by 204.15 of the sheet
* RopeFibre_DyedBlue: BC left-right 1.51 (worst piece 1.33); 6 of 7 meshes run over the edge in U, ORRA-2801_SplicedBed_RopeLaced by 7.95 of the sheet
* RopeFibre_DyedGreen: BC left-right 1.51 (worst piece 1.33); 3 of 8 meshes run over the edge in U, ORRA-2335_DentedTin_TangledSpools by 5.62 of the sheet
* RopeFibre_DyedOchre: BC left-right 1.51 (worst piece 1.33); 8 of 9 meshes run over the edge in U, ORRA-2777_OldPosts_SplicedRope by 9.71 of the sheet
* RopeFibre_DyedRed: BC left-right 1.51 (worst piece 1.33); 14 of 22 meshes run over the edge in U, ORRA-2960_BuriedFoundation_CoveredTrench by 18.66 of the sheet
* RopeFibre_Tanned: BC left-right 1.51 (worst piece 1.33); 6 of 6 meshes run over the edge in U, ORRA-1091_NetDryingRack_DryingHall by 39.09 of the sheet
* RopeFibre_Tarred: BC left-right 1.51 (worst piece 1.33); 31 of 31 meshes run over the edge in U, ORRA-2489_BerthPileCap_Blank by 19.86 of the sheet

**normal blue** (1)

* ClamShell: lowest -1.00

**occlusion** (1)

* ClamShell: mean 0.00, darkest 0.00

## To look at

**seam** (3)

* FoliageAtlas: ORM left-right 1.53 (worst piece 0.92); 1 of 774 meshes run over the edge in U, ORRA-2318_LedgePictures_PostcardsTucked by 0.01 of the sheet
* FoodSkins: BC top-bottom 1.39 (worst piece 1.99); 7 of 79 meshes run over the edge in V, ORRA-1562_PantryArcade_GoodsWall by 0.03 of the sheet
* MusselShell: BC top-bottom 27.67 (worst piece 20.28); 1 of 1 meshes run over the edge in V, ORRA-2438_RiverMussels_MotherOfPearl by 0.02 of the sheet

**normal tilt** (6)

* ClayPlainTiles: mean x 0.000, y -0.031
* ClayRoofLichened: mean x -0.007, y -0.046
* ClayRoofMossWet: mean x 0.000, y -0.066
* ClayRoofRepaired: mean x 0.000, y -0.070
* ClayRoofWave: mean x -0.000, y -0.035
* WeatherboardPaint: mean x -0.000, y -0.062

**normal strength** (8)

* DecalRainStreaks: mean slope 0.3 degrees
* Eyes: mean slope 0.3 degrees
* MapSheet: mean slope 0.3 degrees
* NoticePaper: mean slope 0.3 degrees
* NoticePaper_Buff: mean slope 0.3 degrees
* NoticePaper_Rose: mean slope 0.3 degrees
* NoticePaper_Sage: mean slope 0.3 degrees
* SkinDragonfly: mean slope 0.3 degrees

**roughness** (2)

* GlazedTileCrazedOld: 1%/50%/99% = 0.15/0.21/1.00, clipped 2.3%, at the floor of 0.04 0.0%
* StonePathDamp: 1%/50%/99% = 0.40/0.59/1.00, clipped 2.7%, at the floor of 0.04 0.0%

**metallic** (19)

* BrassAged: bare 65%, covered 0%, between 35%
* CastIron: bare 54%, covered 5%, between 41%
* CopperBrowned: bare 79%, covered 0%, between 21%
* CopperHammered: bare 59%, covered 11%, between 30%
* CopperPipe: bare 55%, covered 0%, between 45%
* CopperPipe_Replaced: bare 55%, covered 0%, between 45%
* CopperPipe_SheetBrown: bare 55%, covered 0%, between 45%
* CopperPipe_Smoked: bare 55%, covered 0%, between 45%
* CopperRainStreaked: bare 48%, covered 21%, between 30%
* CopperRivetedPatches: bare 51%, covered 7%, between 42%
* CopperSheetPatina: bare 11%, covered 27%, between 62%
* CopperSheetSea: bare 0%, covered 78%, between 22%
* CopperStandingSeam: bare 15%, covered 31%, between 54%
* HarborCopperPatina: bare 4%, covered 62%, between 34%
* IronPanelRusted: bare 0%, covered 20%, between 80%
* LeadSheet: bare 0%, covered 6%, between 94%
* MirrorSilvered: bare 63%, covered 6%, between 31%
* RailIron: bare 0%, covered 0%, between 100%
* StovePolish: bare 0%, covered 0%, between 100%

**albedo** (35)

* BarkPlated: mean sRGB 68, below 30: 13.2%, above 240: 0.0%
* ClayBarrelRoof: mean sRGB 65, below 30: 15.2%, above 240: 0.0%
* CobbleArcsWet: mean sRGB 54, below 30: 23.8%, above 240: 0.0%
* CobbleWet: mean sRGB 61, below 30: 12.6%, above 240: 0.0%
* CobblesRainPooled: mean sRGB 57, below 30: 26.6%, above 240: 0.0%
* CobblesWornLoaves: mean sRGB 59, below 30: 10.9%, above 240: 0.0%
* DecalCrackCrumbled: mean sRGB 90, below 30: 16.4%, above 240: 0.0%
* DecalCrackWeeping: mean sRGB 112, below 30: 27.6%, above 240: 0.0%
* DecalCrazingFine: mean sRGB 78, below 30: 15.9%, above 240: 0.0%
* DecalDampRising: mean sRGB 55, below 30: 19.4%, above 240: 0.0%
* DecalDampStreaks: mean sRGB 31, below 30: 31.7%, above 240: 0.0%
* DecalMossBlanket: mean sRGB 41, below 30: 18.9%, above 240: 0.0%
* DecalMossWetCushions: mean sRGB 43, below 30: 22.2%, above 240: 0.0%
* DecalPlasterCracks: mean sRGB 50, below 30: 66.1%, above 240: 0.0%
* DecalScuffsFine: mean sRGB 113, below 30: 20.7%, above 240: 0.0%
* DragonflyWing: mean sRGB 52, below 30: 27.7%, above 240: 0.0%
* Eyes: mean sRGB 46, below 30: 73.6%, above 240: 0.0%
* IronPanelRainWet: mean sRGB 34, below 30: 14.2%, above 240: 0.0%
* LeatherTan_Dark: mean sRGB 29, below 30: 0.0%, above 240: 0.0%
* MirrorSilvered: mean sRGB 185, below 30: 66.8%, above 240: 0.0%
* PaintHullBlack: mean sRGB 13, below 30: 99.9%, above 240: 0.0%
* PaintHullGreen: mean sRGB 23, below 30: 99.0%, above 240: 0.0%
* RailIron: mean sRGB 32, below 30: 30.6%, above 240: 0.0%
* RiverSedimentDark: mean sRGB 39, below 30: 11.9%, above 240: 0.0%
* RopeSoakedSlime: mean sRGB 48, below 30: 23.2%, above 240: 0.0%
* SchoolSlate: mean sRGB 33, below 30: 81.1%, above 240: 0.0%
* ShingleBeach: mean sRGB 81, below 30: 10.5%, above 240: 0.0%
* SkinDragonflyNightWing: mean sRGB 40, below 30: 22.4%, above 240: 0.0%
* SkinFoxShore: mean sRGB 69, below 30: 10.4%, above 240: 0.0%
* SkinStreambird: mean sRGB 62, below 30: 15.8%, above 240: 0.0%
* SlateLessons: mean sRGB 35, below 30: 86.8%, above 240: 0.0%
* SoilTilth: mean sRGB 43, below 30: 25.3%, above 240: 0.0%
* StonePathDamp: mean sRGB 75, below 30: 11.0%, above 240: 0.0%
* TrackBallast: mean sRGB 54, below 30: 19.5%, above 240: 0.0%
* WeedLine: mean sRGB 48, below 30: 41.2%, above 240: 0.0%

**texel density** (17)

* Anemone: 10240 px/m
* ClamShell: 10240 px/m
* CliffThickBeds: 341.3 px/m
* DistantRidge: 16 px/m
* DistantRidge_Sun: 16 px/m
* GrainHeap: 5120 px/m
* GrainHeap_Dark: 5120 px/m
* GrainHeap_Green: 5120 px/m
* GrainHeap_Red: 5120 px/m
* GrainHeap_White: 5120 px/m
* Horn: 5120 px/m
* InsectHusk: 12800 px/m
* SnailShell: 25600 px/m
* WoolKnit: 4266.7 px/m
* WoolKnit_Clay: 4266.7 px/m
* WoolKnit_Sage: 4266.7 px/m
* WoolKnit_Slate: 4266.7 px/m

**metal colour** (20)

* BrassAged: metallic pixels: mean sRGB 107
* CastIron: metallic pixels: mean sRGB 82
* CopperBrowned: metallic pixels: mean sRGB 25
* CopperHammered: metallic pixels: mean sRGB 50
* CopperPipe: metallic pixels: mean sRGB 84
* CopperPipe_Replaced: metallic pixels: mean sRGB 84
* CopperPipe_SheetBrown: metallic pixels: mean sRGB 84
* CopperPipe_Smoked: metallic pixels: mean sRGB 84
* CopperRainStreaked: metallic pixels: mean sRGB 40
* CopperRivetedPatches: metallic pixels: mean sRGB 46
* CopperSeaCrust: metallic pixels: mean sRGB 31
* CopperSheetPatina: metallic pixels: mean sRGB 43
* CopperStandingSeam: metallic pixels: mean sRGB 40
* HarborCopperPatina: metallic pixels: mean sRGB 68
* IronFlaked: metallic pixels: mean sRGB 31
* IronPanelRusted: metallic pixels: mean sRGB 26
* IronPittedBulkhead: metallic pixels: mean sRGB 63
* KitchenCopper: metallic pixels: mean sRGB 89
* SteelWorn: metallic pixels: mean sRGB 115
* StovePolish: metallic pixels: mean sRGB 19

**height** (1)

* PlasterMineralBloom: uses 51 to 251

## Notes on the manifests

* M_BM_PaintedTimber_DeepGreen: 2 different tints
