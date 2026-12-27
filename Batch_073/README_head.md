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
