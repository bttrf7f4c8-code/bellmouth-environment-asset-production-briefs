# Batch_073 - Water works of the concept pictures

23 meshes: the **stone sea base, outfall pipes and boiler stack** for the pump hall at the harbour, a **long suspension bridge** that carries the water main over a gorge, and the **platform at the spring** with its case of sample bottles.

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh is a companion piece and carries the number of the row it belongs to: `1260` (pump hall, Batch_023), `1117` (pipe bridge, Batch_027), `1153` (spring house, Batch_033). They are made to join the finished pieces of those rows.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**. The concept pictures were used for look and proportion; they are not part of this folder, and no picture was traced or used as a texture.

Yaw is given for Blender; **in Unreal it has the opposite sign**. The town main is 0.80 m wide everywhere (flanges 1.04 m) and joins `MainPipe_*` of Batch_023.

## 1. Pump hall at the water (`1260`)
Harbour datum: hall floor and quay z = 0, high water -0.9, mean -1.6, low -2.4, sea bed -4.0.
| Piece | Goes on | Remark |
|---|---|---|
| `PumpHall_SeaBase_Bay4m`, `PumpHall_SeaBase_CulvertBay4m` | same origin and yaw as `PumpHall_ArchedBay` | stands under the -Y wall, down to -4.4. For the +Y wall turn it by 180 degrees |
| `PumpHall_SeaBase_End` | same origin as `PumpHall_EndWall` | end towards the sea |
| `PumpHall_OutfallPipe_Open`, `PumpHall_OutfallPipe_Drowned` | `pipe 1` or `pipe 2` of a bay | 0.92 m wide, 1.7 m off the wall |
| `PumpHall_OutfallWater` | `mouth` of the open pipe | still picture of falling water; needs a moving material |
| `PumpHall_BoilerStack` | ground behind the hall | 16.3 m high; `smoke` is the start of an effect |

The base only covers the outside. It has no back and needs ground or the hall behind it. The culvert is closed by an iron grating 0.2 m behind its face; the channel behind it is 1.4 m deep and nobody can enter it.

## 2. Long pipe bridge (`1117`)
Free span **48 m**, boards 2.2 m wide, main on the +Y side. For the short bridge of 24 m keep using the pieces of Batch_027; the two sets do not mix.
1. Put `PipeBridge_Long_Tower` on the near bank. Its origin is the edge towards the gorge; the span runs to +X.
2. Six times `PipeBridge_Long_Deck8m` in a row from there.
3. `PipeBridge_Long_Cables_1of3`, `_2of3`, `_3of3` on the origins of deck 1, 2 and 3. The same three once more, turned by 180 degrees, from the far end: at 48, 40 and 32 m.
4. `PipeBridge_Long_TowerFarBank` at 48 m, turned by 180 degrees. It is a mirrored piece, because the main must stay on the same side.
5. On both banks: `PipeBridge_Long_BackStay16m` on the point `land` of the tower, two `PipeBridge_Long_Approach8m`, then `PipeBridge_Long_Anchor` (near) or `PipeBridge_Long_AnchorFarBank` (far).
6. `PipeBridge_Long_PierFoot4m` lengthens a tower downwards, as often as needed.

The approaches stand on trestles with footings 3.05 m below the boards. If a bank is level, leave them out and put tower, stays and anchor further down the slope; the stays need their 16 m.

## 3. Platform at the spring (`1153`)
Runs on from the gallery of `SpringHouse_ThreeArches`: `SpringPlatform_StartBay3m` on the point `gallery`, then `SpringPlatform_Bay3m` and `SpringPlatform_StairBay3m` as you like, `SpringPlatform_Landing` on the bank.
* The start bay widens the small main of the spring house (0.37 m) to the town main (0.80 m).
* Water 0.14 m below the boards, pool about 1.2 m deep. The legs stand on stone pads and may sink into an uneven bed.
* `SpringPlatform_SampleCase`: open case with six stoppered bottles, dipper and cloth, 0.52 m wide. No writing on the paper bands.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1260_PumpHall_SeaBase_Bay4m | companion | 4 x 1.03 x 4.4 | 4 x 0 x 0 | 14,204 | 1 | same origin as PumpHall_ArchedBay: centre line of the hall at the start of the bay, z = 0 on the hall floor; the piece stands under the -Y wall. For the +Y wall turn it by 180 degrees |
| ORRA-1260_PumpHall_SeaBase_CulvertBay4m | companion | 4 x 1.73 x 4.4 | 4 x 0 x 0 | 10,412 | 5 | same origin as PumpHall_ArchedBay: centre line of the hall at the start of the bay, z = 0 on the hall floor; the piece stands under the -Y wall. For the +Y wall turn it by 180 degrees |
| ORRA-1260_PumpHall_SeaBase_End | companion | 1.32 x 13.86 x 4.41 | one-off | 45,364 | 3 | same origin as PumpHall_EndWall: centre line of the hall at the end of the last bay, z = 0 on the hall floor; outside is +X |
| ORRA-1260_PumpHall_OutfallPipe_Open | companion | 1.23 x 1.88 x 2.24 | one-off | 9,954 | 8 | on the outside of the hall plinth, z = 0 on the ledge of the sea base (points pipe 1 and pipe 2 of the bays); the pipe leaves to -Y (Unreal: +Y) |
| ORRA-1260_PumpHall_OutfallPipe_Drowned | companion | 1.23 x 1.88 x 4.33 | one-off | 17,978 | 9 | on the outside of the hall plinth, z = 0 on the ledge of the sea base (points pipe 1 and pipe 2 of the bays); the pipe leaves to -Y (Unreal: +Y) |
| ORRA-1260_PumpHall_OutfallWater | companion | 0.91 x 0.87 x 2.3 | one-off | 12,476 | 1 | centre of the pipe mouth; the water falls along -Z |
| ORRA-1260_PumpHall_BoilerStack | companion | 3.22 x 3.21 x 18.07 | one-off | 26,058 | 5 | centre of the foot, z = 0 on the ground; the cleaning door looks to -Y (Unreal: +Y) |
| ORRA-1117_PipeBridge_Long_Deck8m | companion | 8 x 4.14 x 2.07 | 8 x 0 x 0 | 28,000 | 4 | start of the bay on the centre line, z = 0 on the boards |
| ORRA-1117_PipeBridge_Long_Cables_1of3 | companion | 8.04 x 3.75 x 7.72 | 8 x 0 x 0 | 6,784 | 8 | the same as the deck bay it hangs over: start of the bay on the centre line, z = 0 on the boards |
| ORRA-1117_PipeBridge_Long_Cables_2of3 | companion | 8.02 x 3.25 x 4.25 | 8 x 0 x 0 | 6,784 | 8 | the same as the deck bay it hangs over: start of the bay on the centre line, z = 0 on the boards |
| ORRA-1117_PipeBridge_Long_Cables_3of3 | companion | 8.01 x 2.96 x 2.17 | 8 x 0 x 0 | 6,784 | 8 | the same as the deck bay it hangs over: start of the bay on the centre line, z = 0 on the boards |
| ORRA-1117_PipeBridge_Long_Tower | companion | 2.44 x 6.27 x 11.76 | one-off | 38,538 | 10 | edge of the tower towards the gorge on the centre line, z = 0 on the paving; the span starts here and runs to +X |
| ORRA-1117_PipeBridge_Long_TowerFarBank | companion | 2.45 x 6.27 x 11.76 | one-off | 39,166 | 10 | edge of the tower towards the gorge on the centre line, z = 0 on the paving; the span starts here and runs to +X |
| ORRA-1117_PipeBridge_Long_PierFoot4m | companion | 1.97 x 6.16 x 4 | 0 x 0 x 4 | 20,442 | 1 | the same as the tower: edge towards the gorge on the centre line, z = 0 on the paving; the piece hangs from -3 to -7 m |
| ORRA-1117_PipeBridge_Long_BackStay16m | companion | 15.29 x 4.05 x 6.99 | one-off | 2,688 | 2 | land edge of the tower on the centre line, z = 0 on the paving; the cables run down to -X |
| ORRA-1117_PipeBridge_Long_Anchor | companion | 4.26 x 6.13 x 3.77 | one-off | 30,612 | 7 | edge of the block towards the gorge on the centre line, z = 0 on the path |
| ORRA-1117_PipeBridge_Long_AnchorFarBank | companion | 4.26 x 6.13 x 3.77 | one-off | 30,590 | 7 | edge of the block towards the gorge on the centre line, z = 0 on the path |
| ORRA-1117_PipeBridge_Long_Approach8m | companion | 8.06 x 4.77 x 4.68 | 8 x 0 x 0 | 33,986 | 14 | start of the bay on the centre line, z = 0 on the boards |
| ORRA-1153_SpringPlatform_StartBay3m | companion | 3 x 2.69 x 2.72 | 3 x 0 x 0 | 16,518 | 13 | connection point gallery of SpringHouse_ThreeArches, moved along the run: z = 0 on the boards, the deck reaches from y = -1.75 to +0.10 |
| ORRA-1153_SpringPlatform_Bay3m | companion | 3 x 2.69 x 2.71 | 3 x 0 x 0 | 15,362 | 11 | connection point gallery of SpringHouse_ThreeArches, moved along the run: z = 0 on the boards, the deck reaches from y = -1.75 to +0.10 |
| ORRA-1153_SpringPlatform_StairBay3m | companion | 3 x 3.56 x 2.71 | 3 x 0 x 0 | 17,500 | 17 | connection point gallery of SpringHouse_ThreeArches, moved along the run: z = 0 on the boards, the deck reaches from y = -1.75 to +0.10 |
| ORRA-1153_SpringPlatform_Landing | companion | 1.5 x 2.91 x 2.56 | one-off | 6,834 | 4 | end of the last bay: z = 0 on boards and slabs |
| ORRA-1153_SpringPlatform_SampleCase | companion | 0.57 x 0.39 x 0.48 | one-off | 6,272 | 2 | middle of the case on the ground, open side to -Y (Unreal: +Y) |

### Notes per asset

* **ORRA-1260_PumpHall_SeaBase_Bay4m**: One bay of the stone sea base under the long wall of the pump hall: coursed limestone from the sea bed to the hall floor, 0.30 m ledge outside the glass wall, weed and tide marks, mooring ring, floor drain. Harbour measures: hall floor and quay z = 0, high water -0.90, mean -1.60, low -2.40, sea bed -4.00; the foot reaches -4.40.
* **ORRA-1260_PumpHall_SeaBase_CulvertBay4m**: Sea base bay with the intake of the pump hall: arched culvert 1.6 m wide behind a grid of iron bars, closed 1.4 m inside. Harbour measures: hall floor and quay z = 0, high water -0.90, mean -1.60, low -2.40, sea bed -4.00; the foot reaches -4.40.
* **ORRA-1260_PumpHall_SeaBase_End**: End of the sea base under the gable of the pump hall, 13.7 m wide, with both corners, two buttresses, mooring rings and iron rungs. Harbour measures: hall floor and quay z = 0, high water -0.90, mean -1.60, low -2.40, sea bed -4.00; the foot reaches -4.40.
* **ORRA-1260_PumpHall_OutfallPipe_Open**: Outfall pipe of the pump hall with an open mouth at -0.74 m, 0.16 m above high water. Hang PumpHall_OutfallWater on its point mouth. The bend has a radius of 1.0 m and stands 1.7 m off the hall wall.
* **ORRA-1260_PumpHall_OutfallPipe_Drowned**: Outfall pipe of the pump hall that goes down into the water: 0.92 m wide, built from short riveted rings, two bolted joints, two iron brackets on the sea base, weed below high water; ends at -3.05 m. The bend has a radius of 1.0 m and stands 1.7 m off the hall wall.
* **ORRA-1260_PumpHall_OutfallWater**: Water that falls from the open outfall pipe, 2.3 m long, so that it also reaches the surface at low water. Still picture of moving water: in Unreal move the maps along V and add foam where it meets the surface (see the import notes). No collision needed; the single body is a stand-in.
* **ORRA-1260_PumpHall_BoilerStack**: Boiler stack of the pump hall, 16.3 m high: square limestone foot with an iron cleaning door, round tapering brick shaft with seven iron bands, corbelled head with a stone rim, climbing irons, lightning rod with a copper lead. The inside is dark and closed 1.6 m below the rim. Smoke is not part of the mesh; its place is the point smoke.
* **ORRA-1117_PipeBridge_Long_Deck8m**: Deck bay of the long pipe bridge, 8 m: boards 2.2 m wide on timber joists and riveted cross beams every 2 m, timber handrail on green posts with four wires, water main 0.80 m wide along the +Y side with one bolted joint. All six bays of the span are the same piece. The iron eyes beside the deck take the hangers of the cable pieces.
* **ORRA-1117_PipeBridge_Long_Cables_1of3**: Main cables with hangers for bay 1 of the span, the bay next to the tower. The curve belongs to this place, so keep the order 1, 2, 3 from the tower; the other half of the span uses the same three pieces turned by 180 degrees. Static mesh; it does not swing.
* **ORRA-1117_PipeBridge_Long_Cables_2of3**: Main cables with hangers for bay 2 of the span, the bay between. The curve belongs to this place, so keep the order 1, 2, 3 from the tower; the other half of the span uses the same three pieces turned by 180 degrees. Static mesh; it does not swing.
* **ORRA-1117_PipeBridge_Long_Cables_3of3**: Main cables with hangers for bay 3 of the span, the bay in the middle of the span. The curve belongs to this place, so keep the order 1, 2, 3 from the tower; the other half of the span uses the same three pieces turned by 180 degrees. Static mesh; it does not swing.
* **ORRA-1117_PipeBridge_Long_Tower**: Tower of the long pipe bridge for the near bank: two tapering limestone legs 7.8 m high, tied by riveted girders, iron saddle housings with copper covers 8.4 m above the boards, pier 3 m deep under the walkway through which the water main passes. The land side of one leg has a closed shutter, an oval lamp and two copper pipes. The far bank needs PipeBridge_Long_TowerFarBank.
* **ORRA-1117_PipeBridge_Long_TowerFarBank**: Tower of the long pipe bridge for the far bank: two tapering limestone legs 7.8 m high, tied by riveted girders, iron saddle housings with copper covers 8.4 m above the boards, pier 3 m deep under the walkway through which the water main passes. Stands turned by 180 degrees; its main lies on the other side, so that it meets the main of the span. Oval lamp and climbing irons on the land side.
* **ORRA-1117_PipeBridge_Long_PierFoot4m**: 4 m of pier for a tower that stands lower on the rock. Pieces can be stacked: join top to bottom.
* **ORRA-1117_PipeBridge_Long_BackStay16m**: The two back stays from the saddles down to the anchor block, 16 m along the ground. They pass outside the handrails of two approach bays of 8 m. The same piece serves both banks.
* **ORRA-1117_PipeBridge_Long_Anchor**: Anchor of the two back stays for the near bank: two limestone blocks beside a paved path, 2.4 m into the ground; the main passes through one of them. The cable sockets with their eye bars belong to this piece.
* **ORRA-1117_PipeBridge_Long_AnchorFarBank**: Anchor of the two back stays for the far bank: two limestone blocks beside a paved path, 2.4 m into the ground; the main passes through one of them. The cable sockets with their eye bars belong to this piece. Stands turned by 180 degrees; its main lies on the other side than in the near one.
* **ORRA-1117_PipeBridge_Long_Approach8m**: Deck bay for the slope between tower and anchor: the same deck and main as in the span, on two riveted iron trestles with stone footings 3.05 m below the boards. Copper loops lead over the joint of the main. On uneven ground let the footings sink in.
* **ORRA-1153_SpringPlatform_StartBay3m**: First bay of the platform at the spring, 3 m: joins the gallery of SpringHouse_ThreeArches, closes the railing towards the wider deck and widens the small main of the spring house (0.37 m) to the town main (0.80 m). The legs stand on rough stone pads; on an uneven bed let them sink in. Water belongs 0.14 m below the boards, as at the spring house.
* **ORRA-1153_SpringPlatform_Bay3m**: Bay of the platform at the spring, 3 m: weathered boards on green iron legs that stand 1.2 m deep, pipe railing with ball joints on the water side, town main behind the boards. The legs stand on rough stone pads; on an uneven bed let them sink in. Water belongs 0.14 m below the boards, as at the spring house.
* **ORRA-1153_SpringPlatform_StairBay3m**: Bay of the platform at the spring with an opening in the railing, 3 m. Three steps lead 0.54 m down into the pool. The legs stand on rough stone pads; on an uneven bed let them sink in. Water belongs 0.14 m below the boards, as at the spring house.
* **ORRA-1153_SpringPlatform_Landing**: Landing of the platform on the bank, 1.5 m: rough limestone face 1.35 m deep, covering slabs, last post of the railing, stone block under the main. The path joins at z = 0; carry the main on with MainPipe_Straight3m or MainPipe_Elbow90 (Batch_023).
* **ORRA-1153_SpringPlatform_SampleCase**: Open case with six glass bottles with ground stoppers for water samples, brass dipper and cloth. No writing on the paper bands. Put it beside a character at the spring or on a table in the pump hall.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_BrickCoursed | 2.0 | 2048 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_CopperPatina | 1.0 | 1024 px |  |
| M_BM_CopperPipe | 0.5 | 512 px |  |
| M_BM_FallingWater | 1.0 | 1024 px |  |
| M_BM_HarborGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_HarborWeed | 0.5 | 512 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen_Black | 1.0 | 1024 px | 0.52 x 0.4 x 0.42, everywhere |
| M_BM_IronPaintGreen_MainPipe | 1.0 | 1024 px | 0.96 x 1.27 x 1.48, everywhere |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.095 x 0.15 x 0.118, painted area only (ORM blue) |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_TimberEndGrain | 0.5 | 1024 px |  |
| M_BM_TimberVarnished | 1.0 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 16 passed clean, 7 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1260_PumpHall_SeaBase_Bay4m: pivot: origin is 6.094 m outside the bounds
* ORRA-1260_PumpHall_SeaBase_CulvertBay4m: pivot: origin is 5.396 m outside the bounds
* ORRA-1117_PipeBridge_Long_Cables_1of3: pivot: origin is 0.077 m outside the bounds
* ORRA-1117_PipeBridge_Long_Cables_2of3: pivot: origin is 0.078 m outside the bounds
* ORRA-1117_PipeBridge_Long_Cables_3of3: pivot: origin is 0.078 m outside the bounds
* ORRA-1117_PipeBridge_Long_PierFoot4m: pivot: origin is 2.998 m outside the bounds
* ORRA-1117_PipeBridge_Long_BackStay16m: pivot: origin is 0.915 m outside the bounds

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* Glass: `M_BM_HarborGlass` (sample bottles) is **translucent**; `M_BM_LampGlow` is a plain **emissive** colour without textures (lamps of the towers). Both are listed under `materials` in the manifest.
* `M_BM_FallingWater` (outfall) comes as a still, opaque surface. In Unreal it has to move: pan the maps along V, that is down the jet. Make it translucent if you like, but then sort it against the pipe.
* `M_BM_HarborWeed` on the sea base and on the drowned pipe is **two-sided** (named in the manifest under `two_sided`).
* All materials are the same as in the earlier batches: import each texture name once into one shared folder.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures show the pieces with the finished ones of Batch_004, 023, 033 and 069. Sea, river, ground and hills are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder. `python scenes.py` places and checks the assemblies and renders their pictures; it needs the whole repository. The placements are in `validation/scenes/<name>/placements.csv` with Unreal values.

## Tests
* **Joints:** the three test places (hall, bridge, spring) were put together on their connection points: 34 joints, widest gap 0.00 mm. The main of the platform meets the main of the spring house without an offset.
* **Overlaps:** every pair of collision bodies was compared. No two pieces stand in each other; four pairs at the pump hall overlap on purpose (outfall pipes in the wall of the base).
* **Joints seen close:** no faces of two neighbouring pieces lie in the same plane. Inside a piece the check found 75 cm² of doubled faces behind the bolted plates of the two towers; they are hidden.
* **Walking:** a body of the player's size (0.36 m radius, 1.92 m tall) reaches every target: into the hall, to the stack and to the edge of the quay; over the bridge from bank to bank; along the platform and down the steps to the water. This is a geometric check with a stand-in for the character, not a walk in Unreal.
* **Direction of the faces:** 23 of 23 pieces face outward. Nothing can be seen from outside through a missing face, apart from the open ends of the big water main, which are meant to be joined.
* **Files:** every FBX was imported again into an empty Blender scene: 23 files, no failure. Seven files carry a notice, always the same one: their origin lies outside the body on purpose, so that a base, cable or stay goes on the origin of the piece it belongs to. Results per piece are in `validation/`.

## Known weak points
* Nothing here has been seen in Unreal.
* **The gallery of the spring house is narrow.** Beside its valve only 0.66 m stay free, so a character of the player's size cannot pass from the platform into the arcade. That was so in Batch_033 already; the platform itself is 1.6 m wide.
* **The curve of the cables belongs to the 48 m span.** Other lengths need other cable pieces.
* **Everything is static.** The bridge does not swing, the outfall does not flow, no smoke and no spray are included.
* **Thin parts** (hangers, handrail wires, lightning rod) may shimmer in the distance. Check them with temporal anti-aliasing.
* **The sea base has no back.** Seen from below or from behind it is open.
* **Sizes are rules of thumb.** Cables, girders and trestles were chosen for plausible proportions, not calculated.
* **My reading of the pictures:** far tower, anchors, trestles, the end of the base and the landing are not shown there; they are my own additions.
* **Open question:** the stack belongs to a boiler, so the pump hall burns something. Whether Orra has fuel of this kind is not known to me; without the stack the hall works as well.
