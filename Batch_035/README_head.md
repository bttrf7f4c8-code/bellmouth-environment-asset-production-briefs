# Batch_035 - Homes, textiles and interiors: compact and larger versions

Catalog rows **ORRA-0801 to ORRA-0820** (variant V2, compact room layout) and **ORRA-1301 to ORRA-1320** (variant V3, larger family room): 40 assets and six companion pieces (bedding for four beds,
one wardrobe door, one rolling ladder). They are the small and the large sister of the home set `ORRA-0301` to `0320` (Batch_012).

None is a scaled copy. The compact pieces save floor: they stand in a corner, fold, hang on the wall, or hold two uses in one footprint. The larger ones serve several people: two berths, five rolled
mats, three wardrobe bays, nine drawers, a bench for two, a library with a ladder. Colours follow the project owner's kitchen picture (sage green joinery, warm oiled wood, brass) with slate blue, red clay
and ochre in the cloths.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Where the pivot is
* **On the floor:** z = 0 is the floor. Pieces for a wall have their back at y = 0 and open to -Y (Unreal: +Y).
* **Free-standing furniture** has the pivot in the middle of the footprint; the distance to the wall is half the depth in the asset table.
* **Corner wardrobe `0806`:** the pivot is the corner of the room itself.
* **Hanging pieces:** heights that fit the 1.75 m figure:

| Piece | Height of the pivot |
|---|---|
| `0812` hanging shelf | 1.25 to 1.35 m |
| `0814` half curtain | height of the brass rod |
| `0817` wall vase | 1.35 m |
| `0818` group of four pictures | 1.5 m |
| `0819` hook board | 1.65 m |
| `0820` laundry sack | 0.95 m |
| `1318` harbour panorama | 1.55 m |

## Pieces that go together
* **Beds and bedding:** each bed has a point `bedding` in the manifest (`snap.connections`). The bunk bed has `lower bedding` and `upper bedding`; the same mesh is placed twice.
* **Wardrobe `1306`:** the right door is its own mesh. Hinge: point `right door hinge`; yaw 0 is shut, it opens towards the room (about 110 degrees).
* **Library `1312`:** the ladder stands under the brass rail, 0.055 m in front of the cupboards. Slide it along X between the two `ladder rail` points.
* **Seat pad `0811`** lies on the three-legged chair `0810` (seat at 0.445 m).
* **Settle cushions `1311`** need a bench with a back, for example the settles of the earlier sets; the pivot is the back edge of the seat.
* **Pictures and rugs with one whole picture** (`0816`, `0818`, `1313`, `1316`, `1318`) use 0 to 1 texture space. Do not tile these materials.

## Room sizes
* The loft bed `0802` needs a room at least 2.95 m high. The free height under its frame is 1.86 m: **a standing player of 1.92 m does not fit under the side frame.**
* The curtained bed `1302` is 2.27 m high, the library `1312` 2.42 m, the curtains `1314` 2.55 m.

## Sizes
| Row | Compact (V2) | Larger (V3) |
|---|---|---|
| 01 Single bed | captain's bed with three drawers, 2.0 x 0.9 m | bunk bed with ladder, 1.86 m high |
| 02 Double bed | loft bed on posts with ladder, 2.12 x 1.52 m | curtained bed for parents and child, 2.16 x 1.86 m |
| 03 Sleeping mat | standing roll with carrying strap, 0.62 m | stand with five rolled mats, 0.98 m |
| 04 Blanket | leaning ladder with two throws, 0.50 m | crate with eight blankets, 1.04 m |
| 05 Pillow | tied neck roll, 0.60 m | three floor cushions, 0.80 m |
| 06 Wardrobe | corner wardrobe with louvred door, 0.80 m a side | three bays, 2.06 m |
| 07 Chest | six drawers, 0.52 m wide, 1.35 m high | nine drawers, 1.57 m |
| 08 Side table | half-round folding table on the wall, 0.80 m | long table with shelf, 1.72 m |
| 09 Woven stool | folding stool with leather straps | rush bench for two, 1.00 m |
| 10 Chair | three legs and five spindles | rocking chair with ladder back |
| 11 Cushion | round tie-on pad, 40 cm | seat and back cushions for 1.5 m |
| 12 Bookshelf | hanging shelf, two boards | library wall with ladder, 2.52 m |
| 13 Screen | two leaves of reeds, 1.20 m | five painted leaves, 2.4 m |
| 14 Curtain | half curtain on a brass rod, 1.04 m | wide curtains with pelmet, 2.70 m |
| 15 Door cloth | bead strips for 0.80 m | pair of tied curtains for 1.6 to 1.8 m |
| 16 Rug | round braided rug, 1.10 m | shell rug, 3.35 x 2.30 m |
| 17 Vase | wall vase with teasels, 25 cm | floor jar with branches, 1.7 m |
| 18 Picture | four small frames | harbour panorama in three panels, 2.7 m |
| 19 Coat hooks | board with three hooks, hat and bag | hall stand with bench, 1.34 m |
| 20 Hamper | striped sack on a wall ring | trolley with three sacks, 1.18 m |
