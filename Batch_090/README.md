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

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1412_OldHangar_Bay4m | companion | 15.57 x 4 x 8.1 | one-off | 28,892 | 15 | centre line of the hangar at the front of the bay, z = 0 on the floor; the hangar opens to -Y (Unreal: +Y) |
| ORRA-1412_OldHangar_BayRoofGlass4m | companion | 15.57 x 4 x 8.1 | one-off | 29,932 | 15 | centre line of the hangar at the front of the bay, z = 0 on the floor; the hangar opens to -Y (Unreal: +Y) |
| ORRA-1412_OldHangar_Front | companion | 15.56 x 1.29 x 8.09 | one-off | 15,752 | 14 | centre line of the hangar in the plane where the first bay starts, z = 0 on the floor |
| ORRA-1412_OldHangar_DoorLeaf | companion | 2.62 x 0.16 x 4.91 | one-off | 5,764 | 1 | middle of the running rail between the two rollers; the leaf slides along X |
| ORRA-1412_OldHangar_Back | companion | 15.56 x 0.46 x 8.09 | one-off | 38,132 | 12 | centre line of the hangar in the plane where the last bay ends, z = 0 on the floor |
| ORRA-1412_MailPlane_Body | companion | 8.47 x 3.48 x 2.9 | one-off | 92,572 | 12 | on the ground on the centre line under the wing; the nose points to +X |
| ORRA-1412_MailPlane_Wing | companion | 1.67 x 11.39 x 1.6 | one-off | 15,596 | 6 | middle of the wing over the cabin, on the chord line 0.5 m behind the leading edge; the leading edge looks to +X |
| ORRA-1412_MailPlane_Propeller | companion | 0.3 x 1.01 x 1.72 | one-off | 1,568 | 2 | on the shaft where the propeller meets the engine; turns about X |
| ORRA-1412_PilotView_BronzeBoard | companion | 3.05 x 1.61 x 1.09 | one-off | 87,348 | 2 | the pilot's eye: put the piece at the camera, the view goes along +X |
| ORRA-1101_Runway15_Strip20m | companion | 20.29 x 16.9 x 0.73 | one-off | 3,229 | 1 | centre line at the start of the piece, z = 0 on the concrete; the runway runs along +X |
| ORRA-1101_Runway15_Strip20mPatched | companion | 20.14 x 16.92 x 0.73 | one-off | 3,838 | 1 | centre line at the start of the piece, z = 0 on the concrete; the runway runs along +X |
| ORRA-1101_Runway15_Threshold10m | companion | 10.26 x 16.9 x 0.73 | one-off | 1,725 | 1 | centre line at the outer end of the piece, z = 0 on the concrete; the runway goes on along +X |
| ORRA-1101_Runway15_BrokenEnd | companion | 7.11 x 16.9 x 0.8 | one-off | 4,004 | 1 | centre line where the runway starts (z = 0 on the concrete); the broken end lies on the -X side |
| ORRA-1105_GravelYard_24x18m | companion | 25.94 x 20.15 x 0.66 | one-off | 5,580 | 0 | middle of the yard on the ground |
| ORRA-1105_GravelYard_14x10m | companion | 15.85 x 12.21 x 0.65 | one-off | 4,552 | 0 | middle of the yard on the ground |
| ORRA-1105_GravelTrack_12m | companion | 12.19 x 6.11 x 0.52 | one-off | 2,296 | 0 | centre line at the start of the piece on the ground; the track runs along +X |
| ORRA-1412_Windsock_TimberPole | companion | 1.65 x 1.71 x 10.08 | one-off | 7,830 | 2 | foot of the pole on the ground |
| ORRA-1412_Windsock_SteadyWind | companion | 3.49 x 0.71 x 1.12 | one-off | 10,952 | 0 | axle on the pole; turns round local Z, the cloth points to +X |
| ORRA-0200_FieldGrass_Turf6m6 | companion | 6.49 x 6.23 x 0.77 | one-off | 920 | 0 | middle of the patch on the ground |
| ORRA-0200_FieldGrass_Seeding6m6 | companion | 6.67 x 6.45 x 0.94 | one-off | 688 | 0 | middle of the patch on the ground |
| ORRA-0200_FieldGrass_WhiteUmbels6m6 | companion | 6.6 x 6.47 x 0.94 | one-off | 684 | 0 | middle of the patch on the ground |
| ORRA-0200_FieldGrass_Lupins6m6 | companion | 6.24 x 6.76 x 0.95 | one-off | 688 | 0 | middle of the patch on the ground |
| ORRA-0200_FieldGrass_DaisiesButtercups6m6 | companion | 6.22 x 6.69 x 0.87 | one-off | 824 | 0 | middle of the patch on the ground |
| ORRA-0402_AirFreight_TrolleyTenCrates | companion | 2.79 x 1.12 x 1.23 | one-off | 28,846 | 3 | middle of the trolley on the ground; the draw bar points to +X |
| ORRA-1382_AirFreight_CrateStackAtWall | companion | 3.02 x 1.47 x 1.77 | one-off | 15,692 | 5 | middle of the stack on the floor, the wall lies at y = 0.80 |
| ORRA-1382_AirFreight_CratesSetDown | companion | 1.97 x 1.47 x 1.07 | one-off | 5,112 | 4 | middle of the group on the ground |
| ORRA-1010_FarTown_LowSeaside240m | companion | 241.43 x 120.92 x 23.78 | one-off | 18,866 | 0 | middle of the front edge at ground level (z = 0); the town falls 9 m towards +Y, where the sea lies |
| ORRA-1010_FarTown_LowSeaside120m | companion | 124.42 x 85.68 x 19.67 | one-off | 6,156 | 0 | middle of the front edge at ground level (z = 0); the town falls 6 m towards +Y |
| ORRA-1140_FarRidge_LimestoneHeadland460m | companion | 460 x 210 x 115.14 | one-off | 46,277 | 0 | foot of the ridge, middle of the front edge at ground level; it rises towards +Y and runs out into the sea at +X |
| ORRA-1140_FarHill_ScrubFoothill220m | companion | 220 x 110 x 38.42 | one-off | 15,178 | 0 | foot of the hill, middle of the front edge at ground level; it rises towards +Y |
| ORRA-1141_FarRiver_WindingReach250m | companion | 261.96 x 102.98 x 15.33 | one-off | 26,170 | 0 | upper end of the reach on the line of the river, field level (z = 0); the water lies 1.9 m lower and flows towards +X |

### Notes per asset

* **ORRA-1412_OldHangar_Bay4m**: Bay of the weathered hangar, 4 m long, 15.2 m wide, 7.75 m high. Bays join at both ends with a standing seam over the joint; three to six bays make a hangar.
* **ORRA-1412_OldHangar_BayRoofGlass4m**: Bay of the weathered hangar, 4 m long, 15.2 m wide, 7.75 m high, with two strips of old roof glass in rusty bars. Bays join at both ends with a standing seam over the joint; three to six bays make a hangar.
* **ORRA-1412_OldHangar_Front**: Front of the weathered hangar: opening 10.4 x 4.62 m, two running rails for four leaves, lamps over the opening (emissive, put a light at the bulbs).
* **ORRA-1412_OldHangar_DoorLeaf**: Sliding leaf of the weathered hangar, 2.62 x 4.72 m, on two grooved rollers. Slide it along local X; the front names four rail points.
* **ORRA-1412_OldHangar_Back**: Back of the weathered hangar with two many-paned windows and a closed boarded door. Its outer side looks to +Y (Unreal: -Y).
* **ORRA-1412_MailPlane_Body**: Freight aeroplane of riveted white sheet, standing level on a nose wheel, 8.2 m long, 2.9 m high. Put MailPlane_Wing and MailPlane_Propeller on their connection points. No signs on it.
* **ORRA-1412_MailPlane_Wing**: Wing of the freight aeroplane, 11.4 m across, with flaps, ailerons and one streamlined strut on each side.
* **ORRA-1412_MailPlane_Propeller**: 1.96 m across, metal blades with ochre tips, round spinner. For a running engine turn it about X or hide it behind a disc effect.
* **ORRA-1412_PilotView_BronzeBoard**: For the view from the seat only: no glass, no back sides, no floor; fits the freight aeroplane or any other cabin. Strokes on the dials, no figures. The hands are fixed; the horizon does not move.
* **ORRA-1101_Runway15_Strip20m**: Runway, 20 m long, 15 m wide, slabs of 5 m with tarred joints and white edge lines. Pieces join end to end without a step. The soil shoulder with grass reaches 0.95 m beyond each side. Paint on its own masked slot, 4 mm above the concrete.
* **ORRA-1101_Runway15_Strip20mPatched**: Runway, 20 m long, 15 m wide, old and patched: broken slabs, tarred repairs, grass in the joints. Pieces join end to end without a step. The soil shoulder with grass reaches 0.95 m beyond each side. Paint on its own masked slot, 4 mm above the concrete.
* **ORRA-1101_Runway15_Threshold10m**: Threshold of the runway: eight white bars of 6 m between the edge lines, 10 m long. The first 1.3 m stay free; put Runway15_BrokenEnd before it.
* **ORRA-1101_Runway15_BrokenEnd**: Broken rim at the end of the runway: loose pieces of concrete run out into gravel and grass over 6 m. Turn it by 180 degrees for the other end.
* **ORRA-1105_GravelYard_24x18m**: Trodden gravel yard before the hangar, about 24 x 18 m, with wheel tracks and grass creeping in from the rim. Lies 35 mm proud of the field and dips into it along the rim; walk on the ground below it (no collision of its own).
* **ORRA-1105_GravelYard_14x10m**: Small trodden gravel yard, about 14 x 10 m, for a shed door or a turning place. Lies 35 mm proud of the field and dips into it along the rim; walk on the ground below it (no collision of its own).
* **ORRA-1105_GravelTrack_12m**: Gravel track with two wheel ruts and a green strip in the middle, 12 m long, 4.8 m wide; the ends are straight, so that pieces join. No collision of its own.
* **ORRA-1412_Windsock_TimberPole**: Timber pole for the windsock, 9.4 m above the ground, with a yard, step irons and three braces in a heap of stones. The sock turns on the brass axle.
* **ORRA-1412_Windsock_SteadyWind**: Orange and white windsock in a steady wind, 3.4 m long, six bands. Turn it round Z with the wind and let it swing a few degrees in gusts.
* **ORRA-0200_FieldGrass_Turf6m6**: Short turf of an open field, up to 0.3 m high, 6.6 m across. 230 cards on one masked material (T_BM_FieldGrass), front and back 6 mm apart, 920 triangles; no collision. The blades sink 3 cm into the ground. Wind: vertex map UVW1, U = sway, V = phase.
* **ORRA-0200_FieldGrass_Seeding6m6**: Uncut field grass with seed heads, up to 0.8 m high, 6.6 m across. 172 cards on one masked material (T_BM_FieldGrass), front and back 6 mm apart, 688 triangles; no collision. The blades sink 3 cm into the ground. Wind: vertex map UVW1, U = sway, V = phase.
* **ORRA-0200_FieldGrass_WhiteUmbels6m6**: Field grass with drifts of white umbels and a few daisies. 171 cards on one masked material (T_BM_FieldGrass), front and back 6 mm apart, 684 triangles; no collision. The blades sink 3 cm into the ground. Wind: vertex map UVW1, U = sway, V = phase.
* **ORRA-0200_FieldGrass_Lupins6m6**: Field grass with drifts of violet lupins and a few buttercups. 172 cards on one masked material (T_BM_FieldGrass), front and back 6 mm apart, 688 triangles; no collision. The blades sink 3 cm into the ground. Wind: vertex map UVW1, U = sway, V = phase.
* **ORRA-0200_FieldGrass_DaisiesButtercups6m6**: Low turf with daisies and buttercups. 206 cards on one masked material (T_BM_FieldGrass), front and back 6 mm apart, 824 triangles; no collision. The blades sink 3 cm into the ground. Wind: vertex map UVW1, U = sway, V = phase.
* **ORRA-0402_AirFreight_TrolleyTenCrates**: Flat trolley with ten crates under a rope, draw bar down. Deck 2.10 x 1.06 m, 0.52 m high.
* **ORRA-1382_AirFreight_CrateStackAtWall**: Eleven freight crates of different size on bearers, stacked against a wall, 1.75 m high.
* **ORRA-1382_AirFreight_CratesSetDown**: Four crates as they were set down, with a length of rope on the ground.
* **ORRA-1010_FarTown_LowSeaside240m**: Low town of mostly two-storey houses, 240 x 118 m: 99 houses in seven loose rows, 290 trees made of crossed cards, garden walls along the front. The ground falls away from the front, so that roofs, trees and the sea show behind each other. For the end of the airfield and other views over the coast. Backdrop only, not enterable: keep it at least 80 m from the player.
* **ORRA-1010_FarTown_LowSeaside120m**: Smaller and looser part of the low town, 120 x 84 m: 30 houses in five rows, 108 trees. Put it beside FarTown_LowSeaside240m or use it alone as a village. Backdrop only, not enterable: keep it at least 80 m from the player.
* **ORRA-1140_FarRidge_LimestoneHeadland460m**: Limestone ridge, 460 x 210 m, up to about 110 m high at its -X end, falling in three steps to the sea at the +X end. 27 % of the ground faces are pale rock, 89 outcrops, 1385 low trees and bushes. For 200 m and more: behind the airfield and the river.
* **ORRA-1140_FarHill_ScrubFoothill220m**: Low foothill with loose woods, 220 x 110 m, about 28 m high: 572 trees and bushes, 28 pale outcrops. Stands before the limestone ridge and closes the step between it and the fields. For 100 m and more.
* **ORRA-1141_FarRiver_WindingReach250m**: Winding river seen from far, 250 m long, water 15 to 22 m wide, falling 4 m on the way: white riffles, 230 rocks at the edges and in the stream, 93 trees and bushes: groups on the left bank, only low bushes on the right one down to 210 m, so that the water shows from there. The ground of the level must leave a trough under it; the rim of the banks dips 0.45 m below the field. For 60 m and more; the near river is ORRA-1141 and ORRA-1142.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_AmberGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CandleWax | 0.25 | 256 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_CopperBrowned | 1.0 | 1024 px |  |
| M_BM_CopperBrowned_BoardBronze | 1.0 | 1024 px | 0.62 x 0.56 x 0.52, everywhere |
| M_BM_EarthPacked | 2.0 | 2048 px |  |
| M_BM_FarPaint | picture atlas | 512 px |  |
| M_BM_FarRiver | 32.0 | 1024 px |  |
| M_BM_FarRock | 40.0 | 1024 px |  |
| M_BM_FarSlope | 32.0 | 1024 px |  |
| M_BM_FarTown | 24.0 | 2048 px |  |
| M_BM_FieldGrass | picture atlas | 2048 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_GravelCompacted | 2.0 | 2048 px |  |
| M_BM_HangarSheet | 2.0 | 2048 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_IronPaintRusted | 1.0 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeadSheet | 1.0 | 1024 px |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_OldRunwayPaint | 2.0 | 1024 px |  |
| M_BM_OldRunwaySlab | 5.0 | 2048 px |  |
| M_BM_OldRunwaySlab_TarJoint | 5.0 | 2048 px | 0.26 x 0.25 x 0.25, everywhere |
| M_BM_PaintBoneWhite_AirframeWhite | 1.0 | 1024 px | 1.18 x 1.22 x 1.33, everywhere |
| M_BM_PaintBoneWhite_CowlSage | 1.0 | 1024 px | 0.36 x 0.5 x 0.42, everywhere |
| M_BM_PaintOchre | 1.0 | 1024 px |  |
| M_BM_PaintSageGreen | 1.0 | 1024 px |  |
| M_BM_PaintSlateBlue | 1.0 | 1024 px |  |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_PineRaw_FreightBatten | 1.0 | 1024 px | 0.8 x 0.75 x 0.7, everywhere |
| M_BM_PineRaw_FreightBoard | 1.0 | 1024 px | 0.98 x 0.94 x 0.9, everywhere |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SailCanvas_SockOrange | 1.0 | 1024 px | 1.12 x 0.4 x 0.085, everywhere |
| M_BM_SailCanvas_SockWhite | 1.0 | 1024 px | 1.1 x 1.12 x 1.18, everywhere |
| M_BM_SteelWorn | 0.25 | 512 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_TimberWeathered_Silver | 2.0 | 2048 px | 1.55 x 1.62 x 1.72, everywhere |
| M_BM_TreeCards | picture atlas | 2048 px |  |
| M_BM_TyreRubber | 0.5 | 512 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 29 passed clean, 2 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0402_AirFreight_TrolleyTenCrates: texel_density: M_BM_RopeFibre: 2.53x the density its 0.125 m tile implies
* ORRA-1382_AirFreight_CratesSetDown: texel_density: M_BM_RopeFibre: 2.02x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* `M_BM_FieldGrass`, `M_BM_TreeCards`: masked, shading model Two Sided Foliage, so that the low sun shines through.
* `M_BM_OldRunwayPaint`: masked paint 4 mm above the concrete.
* `M_BM_LampGlow`: emissive bulbs over the hangar door; add a warm light at each.
* `M_BM_PaneGlass`, `M_BM_AmberGlass`, `M_BM_LampGlass`: see-through glass of the earlier batches.
* `M_BM_FarRiver`: water seen from far, an ordinary surface with its own colour; not for near water.
* New textures: `HangarSheet`, `OldRunwaySlab`, `OldRunwayPaint`, `FieldGrass`, `FarRiver`.
* New tints, that is the plain material times a colour: `M_BM_CopperBrowned_BoardBronze`, `M_BM_OldRunwaySlab_TarJoint`, `M_BM_PaintBoneWhite_AirframeWhite`, `M_BM_PaintBoneWhite_CowlSage`, `M_BM_PineRaw_FreightBoard`, `M_BM_PineRaw_FreightBatten`, `M_BM_SailCanvas_SockOrange`, `M_BM_SailCanvas_SockWhite`, `M_BM_TimberWeathered_Silver`. The values are in `shared/MATERIAL_TINTS.csv`.
* All other materials are the same as in the earlier batches: import each texture name once into one shared folder.

## 7. The layout
`validation/scenes/airfield/` holds the airfield of the concept picture as a layout file with the positions of all 1,540 pieces (7,488,010 triangles); `previews/_assembly_airfield_*.png` are its pictures. It replaces the airfield of Batch_082. The town pieces lean up by about 3 degrees in it, because the ground there falls less than their own ground does. What still differs from the concept picture:

* the sky is greyer and pinker than the violet sky of the concept picture;
* the ground between the grass pieces is plain olive ground made by the picture script, not a mesh; in the game the landscape has to do that work;
* the hill on the left is darker and nearer;
* there are no people in it, and the wind does not bend the grass.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. `_assembly_airfield_*.png` are Blender renders with stand-in sea, haze and open ground; the game will look different.

## Tests

All tests ran on the finished files in Blender and Python. **Nothing has been opened in Unreal.**

* **Files:** 31 files imported again into an empty scene: 29 without a remark, 2 with a notice, 0 failures. The notices: on two pieces of freight the rope has a finer texture than the usual range (2.0 and 2.5 times).
* **Direction of the faces:** 31 of 31 as meant.
* **Faces in the same plane:** two pieces, both where strips of the corrugated sheet overlap: 22 cm² on `1412_OldHangar_Bay4m`, 162 cm² on `1412_OldHangar_Front`. Left as it is; if it flickers in the game, tell me.
* **Looking in from outside:** 13 of 31 closed. The other 18 have grass or tree cards, which are single two-sided sheets (0.6 to 9.8 % of the view rays); no hull, wall or crate is open.
* **Wrong corners in flat faces:** none in the 21 faces that the tool could judge.
* **Grain across the wood:** the tool judged only 2 long boards in this batch; none has the grain across.
* **Loose parts:** `loose_air.py` looked for parts that hang 8 mm or more away from everything else. It found the lamps of the far town, 30 mm in front of their walls (that piece is made for 100 m and more), and one iron rod of the freight trolley with 8 mm of air. A rock of the far river that hung 1.9 m above the bank was found this way and put right.
* **The layout:** 1,540 pieces with 197 collision bodies: no two pieces stand in each other except the 8 pairs where it is meant (the list `MEANT` in `scenes.py` names them). `tools/placement/ground_check.py` compared 183 plants and stones with the ground: none hangs free or is buried.

## Known weak points

* **The picture is still not the concept picture.** Section 7 says where it differs.
* The aeroplane has no flying parts that move: flaps, rudder and wheels are fixed.
* The grass is made of cards. From above, close to the ground, one can see that.
* The pieces for the distance have no collision and coarse shapes; from near they look poor.
* Nobody has walked through the layout, and nobody has measured what it costs in the game. There are no lighter levels yet; the aeroplane body (92,572 triangles) and the pilot's view (87,348) are the heaviest pieces.

## Rebuild
`python generator.py --previews --closeups` rebuilds the meshes in this folder. `python scenes.py` places, checks and renders the layout; it needs the whole repository.
