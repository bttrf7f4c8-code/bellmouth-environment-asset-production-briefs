# Batch_090 - The airfield by the town

Pieces for the airfield concept picture: a weathered green hangar with old roof glass, a white freight aeroplane and the view from its seat, a runway of worn concrete slabs, a gravel yard, a windsock on a timber pole, field grass with lupins and umbels, crates and a trolley, and for the distance a low town, a limestone ridge, a foothill and a winding river. **31 meshes.**

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh is a companion piece and carries the number of the row it belongs to. They do not replace the airfield pieces of Batch_070 and the aeroplane of Batch_071: hangar, runway and aeroplane are new models that follow the picture more closely.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**. Yaw is given for Blender; **in Unreal it has the opposite sign**, and +Y points the other way.

## 1. Hangar
Put the front at the origin, then bay after bay every 4 m along +Y, then the back. The opening looks to -Y.

| Piece | Place at | Use |
|---|---|---|
| `1412_OldHangar_Front` | 0, 0, 0 | opening 10.4 x 4.62 m, two running rails, two lamps |
| `1412_OldHangar_Bay4m`, `1412_OldHangar_BayRoofGlass4m` | 0, 4 x n, 0 | bays 15.2 m wide, 7.75 m high; the second has two strips of roof glass. Four bays in the layout, three to six work |
| `1412_OldHangar_Back` | 0, 4 x number of bays, 0 | many-paned windows, closed door |
| `1412_OldHangar_DoorLeaf` | `door leaf 1` to `door leaf 4` | sliding leaves, shown pushed aside; slide them along local X |

The bays have no floor. Use the gravel yard or concrete.

## 2. Aeroplane
`1412_MailPlane_Body` stands on its wheels, nose to +X. `1412_MailPlane_Wing` goes on `wing`, `1412_MailPlane_Propeller` on `propeller` (turns about X). 11.4 m across, 8.5 m long. No signs or letters on it.

`1412_PilotView_BronzeBoard` is only for the view from the seat: put it at the camera, looking along +X. It has no back sides and no floor. The hands and the horizon do not move.

## 3. Runway, yard, windsock
| Piece | Use |
|---|---|
| `1101_Runway15_Threshold10m` | first piece, eight white bars |
| `1101_Runway15_Strip20m`, `_Strip20mPatched` | 20 m each, 15 m wide with the shoulders of grass reaching 0.95 m further on both sides |
| `1101_Runway15_BrokenEnd` | broken rim before the threshold; turned by 180 degrees for the other end |
| `1105_GravelYard_24x18m`, `_14x10m`, `1105_GravelTrack_12m` | lie on the ground, no collision of their own |
| `1412_Windsock_TimberPole`, `1412_Windsock_SteadyWind` | the sock goes on `sock` and turns about Z |

On a slope give every runway piece the pitch of the ground from joint to joint. The layout shows it: the runway falls 3 m over 170 m.

## 4. Field grass
Five patches of 6.6 m made of crossed cards on one masked sheet: `0200_FieldGrass_Turf6m6`, `_Seeding6m6`, `_WhiteUmbels6m6`, `_Lupins6m6`, `_DaisiesButtercups6m6`. 684 to 920 triangles each. Set them 5 to 5.6 m apart and turn them, best through the foliage tool. Vertex map `UVW1` holds sway (U) and phase (V) for the wind.

## 5. Freight
`0402_AirFreight_TrolleyTenCrates`, `1382_AirFreight_CrateStackAtWall` (wall at y = 0.80), `1382_AirFreight_CratesSetDown`. The crates are closed and joined to their group.

## 6. Distance
Never closer to the player than given here.

| Piece | Nearest distance | Use |
|---|---|---|
| `1010_FarTown_LowSeaside240m`, `_120m` | 80 m | low town with trees; its ground falls 9 m and 6 m towards +Y |
| `1140_FarRidge_LimestoneHeadland460m` | 200 m | limestone ridge running out into the sea |
| `1140_FarHill_ScrubFoothill220m` | 100 m | step between ridge and fields |
| `1141_FarRiver_WindingReach250m` | 60 m | winding river, falls 4 m; the ground of the level needs a trough under it |

