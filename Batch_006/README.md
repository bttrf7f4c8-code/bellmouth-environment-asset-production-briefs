# Batch_006 - Road integration set

Answers to the first Unreal test of the roads batch (Batch_001). Passed there: the 1 m cube measures 100 x 100 x 100 cm, and the first walking test.

## What was asked, what to use

| Request | Pieces |
|---|---|
| Pitchable 1 m road sections | `ORRA-2101_PitchRoad_1m_A/B/C` (4 m wide), `_W2_A/B` (2 m wide), `ORRA-2102_PitchPave_1m_A/B` (pavement beside it) |
| Crossing adapters | `ORRA-2103_CrossingRoad_Edge1m`, `_Walk1m` (4 m and 2 m wide), `ORRA-1609_CrossingRamp_FlareL`, `_Mid1m`, `_FlareR` |
| Integrated drainage, curb and grates | `ORRA-1610_KerbDrain_1m_A/B`, `ORRA-1611_KerbDrain_Grate1m`, `ORRA-1607_KerbDrain_CurveR2` |
| Lower-contrast cobbles | `ORRA-0101_CobbleRoad_Calm_A/B`: same layout as the old tiles, swap one to one. All new paving uses the same calm stone |
| Adjustable, longer boardwalk piles | `ORRA-2115_Boardwalk_Deck1m`, `_Deck2m` (no piles), `_PileBent3m`, `_PileBent6m`, `_Pile6m` |
| Optimised bridge and stair variants | five `_Light` meshes, see below |

Eight catalog rows are new here, all of variants V4 and V5: ORRA-1607, 1609, 1610, 1611, 2101, 2102, 2103 and 2115.
The calm cobbles and the light versions belong to rows that were already counted. They are **not** counted again.

| Light version | Triangles before | Now |
|---|---:|---:|
| `ORRA-0106_MossySteps_Light` | 94,305 | 21,068 |
| `ORRA-0116_StoneFootbridge_Light` | 269,946 | 77,246 |
| `ORRA-0117_RopeDeck_Span8m_Light` | 93,090 | 54,922 |
| `ORRA-0118_CoveredBridgePortal_Light` | 126,570 | 56,940 |
| `ORRA-0120_StairRestLanding_Light` | 162,512 | 57,306 |
| `ORRA-0101_CobbleRoad_Calm_A` | 164,012 | 65,824 |

Pivot, snap points and collision are unchanged and outer sizes differ by at most 12 mm, so they swap one to one. Part of the saving is masonry nobody can see: buried faces are removed,
and `validation/cull_check.py` compares both versions with random rays from all sides (`validation/cull_report.json`).

## Laying a sloped street

Lengths are in metres in Blender axes. In Unreal: multiply by 100 and negate Y, so y = +2.0 becomes Y = -200. Rising by a degrees is Pitch +a.

1. Put a road piece at the start point. Its pivot is the start joint, at walking level.
2. Pitch it about the pivot. Its end point is 1 m further along its own X axis: (cos a, sin a). Put the next piece there, and so on.
3. Place the side pieces in the space of the road piece, so they share its pitch:
   `KerbDrain` or `CrossingRamp` at y = +2.0 (4 m road) or +1.0 (2 m road), `PitchPave` at y = +2.5 or +1.5, z = +0.12.
4. Other side of the street: same pieces, turned by 180 degrees around Z, placed at the **end** joint, y negative. FlareL and FlareR swap places.
5. Crossing along +X: `CrossingRoad_Edge1m`, `CrossingRoad_Walk1m` (any number), `CrossingRoad_Edge1m` turned by 180 degrees at its end joint.
   Beside it: `FlareL`, `Mid1m` (as many as walking pieces), `FlareR`.

Keep the change of pitch between two pieces at 5 degrees or less. The road surface then stays closed; kerb and pavement, 0.12 m higher, open or close by up to 11 mm,
which reads as a normal joint. Spline meshes should also work, because every piece starts and ends on a stone joint. That is untested.

`validation/pitch_test.py` lays a 14 m street this way, up to 7 degrees, and looks for holes: see `validation/pitch_report.json` and `previews/_assembly_*.png`.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-2101_PitchRoad_1m_A | primary | 1 x 4 x 0.24 | 1 x 4 x 0 | 16,548 | 1 | start joint on the centre line, z = 0 at the walking surface |
| ORRA-2101_PitchRoad_1m_B | alternate | 1 x 4 x 0.24 | 1 x 4 x 0 | 16,548 | 1 | start joint on the centre line, z = 0 at the walking surface |
| ORRA-2101_PitchRoad_1m_C | alternate | 1 x 4 x 0.24 | 1 x 4 x 0 | 16,548 | 1 | start joint on the centre line, z = 0 at the walking surface |
| ORRA-2101_PitchRoad_1m_W2_A | alternate | 1 x 2 x 0.24 | 1 x 2 x 0 | 7,912 | 1 | start joint on the centre line, z = 0 at the walking surface |
| ORRA-2101_PitchRoad_1m_W2_B | alternate | 1 x 2 x 0.24 | 1 x 2 x 0 | 7,912 | 1 | start joint on the centre line, z = 0 at the walking surface |
| ORRA-2102_PitchPave_1m_A | primary | 1 x 2 x 0.27 | 1 x 2 x 0 | 4,712 | 1 | start joint on the kerb side (y = 0), z = 0 at the walking surface; place it at y = 0.5, z = 0.12 of a KerbDrain piece |
| ORRA-2102_PitchPave_1m_B | alternate | 1 x 2 x 0.26 | 1 x 2 x 0 | 4,640 | 1 | start joint on the kerb side (y = 0), z = 0 at the walking surface; place it at y = 0.5, z = 0.12 of a KerbDrain piece |
| ORRA-2103_CrossingRoad_Walk1m | primary | 1 x 4 x 0.24 | 1 x 4 x 0 | 9,840 | 1 | start joint on the centre line, z = 0 at the road surface; people cross along Y |
| ORRA-2103_CrossingRoad_Edge1m | companion | 1 x 4 x 0.24 | 1 x 4 x 0 | 15,120 | 1 | start joint on the centre line, z = 0 at the road surface; people cross along Y |
| ORRA-2103_CrossingRoad_Walk1m_W2 | companion | 1 x 2 x 0.24 | 1 x 2 x 0 | 4,672 | 1 | start joint on the centre line, z = 0 at the road surface; people cross along Y |
| ORRA-2103_CrossingRoad_Edge1m_W2 | companion | 1 x 2 x 0.24 | 1 x 2 x 0 | 7,272 | 1 | start joint on the centre line, z = 0 at the road surface; people cross along Y |
| ORRA-1609_CrossingRamp_Mid1m | primary | 1 x 2.5 x 0.35 | 1 x 2.5 x 0 | 15,016 | 3 | start joint on the road edge (y = 0), z = 0 road level; pavement grid continues at y = 2.5, z = 0.12 |
| ORRA-1609_CrossingRamp_FlareL | companion | 1 x 2.5 x 0.35 | 1 x 2.5 x 0 | 8,454 | 6 | start joint on the road edge (y = 0), z = 0 road level; pavement grid continues at y = 2.5, z = 0.12 |
| ORRA-1609_CrossingRamp_FlareR | companion | 1 x 2.5 x 0.34 | 1 x 2.5 x 0 | 8,424 | 6 | start joint on the road edge (y = 0), z = 0 road level; pavement grid continues at y = 2.5, z = 0.12 |
| ORRA-1610_KerbDrain_1m_A | primary | 1 x 0.5 x 0.34 | 1 x 0 x 0 | 2,832 | 4 | start joint on the road edge (y = 0), z = 0 road level; pavement joins at y = 0.5, z = 0.12 |
| ORRA-1610_KerbDrain_1m_B | alternate | 1 x 0.5 x 0.34 | 1 x 0 x 0 | 2,542 | 4 | start joint on the road edge (y = 0), z = 0 road level; pavement joins at y = 0.5, z = 0.12 |
| ORRA-1611_KerbDrain_Grate1m | primary | 1 x 0.5 x 0.34 | 1 x 0 x 0 | 10,056 | 4 | start joint on the road edge (y = 0), z = 0 road level; pavement joins at y = 0.5, z = 0.12 |
| ORRA-1607_KerbDrain_CurveR2 | primary | 1.76 x 1.08 x 0.34 | one-off | 5,438 | 16 | start joint on the road edge (y = 0), z = 0 road level; pavement joins at y = 0.5, z = 0.12; tangent along +X |
| ORRA-2115_Boardwalk_Deck1m | primary | 1 x 2.01 x 0.39 | 1 x 0 x 0 | 8,916 | 3 | start of the run on the centre line, z = 0 at the deck surface |
| ORRA-2115_Boardwalk_Deck2m | companion | 2 x 2.03 x 0.39 | 2 x 0 x 0 | 16,636 | 3 | start of the run on the centre line, z = 0 at the deck surface |
| ORRA-2115_Boardwalk_PileBent3m | companion | 0.27 x 2.04 x 2.79 | one-off | 1,684 | 3 | deck centre line, z = 0 at the deck surface (same height as the deck pieces) |
| ORRA-2115_Boardwalk_PileBent6m | companion | 0.35 x 2.04 x 5.79 | one-off | 3,956 | 3 | deck centre line, z = 0 at the deck surface (same height as the deck pieces) |
| ORRA-2115_Boardwalk_Pile6m | companion | 0.27 x 0.26 x 6 | one-off | 480 | 1 | centre of the pile head, z = 0 at its top |
| ORRA-0101_CobbleRoad_Calm_A | alternate | 4 x 4 x 0.12 | 4 x 4 x 0 | 66,712 | 1 | centre of the 4 x 4 m tile, z = 0 at the mean walking surface |
| ORRA-0101_CobbleRoad_Calm_B | alternate | 4 x 4 x 0.12 | 4 x 4 x 0 | 66,712 | 1 | centre of the 4 x 4 m tile, z = 0 at the mean walking surface |
| ORRA-0106_MossySteps_Light | alternate | 2.36 x 2.51 x 1.23 | 2 x 0 x 0.8 | 21,068 | 1 | foot of the flight on the centre line: x = 0 is the first riser, z = 0 lower grade |
| ORRA-0116_StoneFootbridge_Light | alternate | 6 x 2.78 x 3.03 | 6 x 0 x 0 | 71,608 | 26 | start of the span on the centre line, z = 0 path level at both ends |
| ORRA-0117_RopeDeck_Span8m_Light | alternate | 10.8 x 2.13 x 2.12 | one-off | 54,922 | 30 | start of the span on the centre line, z = 0 at the plank tops |
| ORRA-0118_CoveredBridgePortal_Light | alternate | 2.48 x 4.79 x 5.37 | 2 x 0 x 0 | 57,415 | 10 | front of the deck on the centre line, z = 0 road level; the bridge continues along +X |
| ORRA-0120_StairRestLanding_Light | alternate | 4.43 x 3.18 x 2.34 | 4 x 0 x 1.2 | 57,306 | 12 | foot of the flight on the centre line: x = 0 first riser, z = 0 lower grade |

### Notes per asset

* **ORRA-2101_PitchRoad_1m_A**: Nine courses across the road, no stone crosses a joint. Pitch it about its own pivot (start joint at road level) and put the next piece at its end point. Up to 5 degrees between two pieces: the road surface stays closed, kerb and pavement joints 0.12 m higher open or close by at most 11 mm. A, B and C can follow each other in any order. Butts against ORRA-0101 tiles at x = +/-2 m.
* **ORRA-2101_PitchRoad_1m_B**: Nine courses across the road, no stone crosses a joint. Pitch it about its own pivot (start joint at road level) and put the next piece at its end point. Up to 5 degrees between two pieces: the road surface stays closed, kerb and pavement joints 0.12 m higher open or close by at most 11 mm. A, B and C can follow each other in any order. Butts against ORRA-0101 tiles at x = +/-2 m.
* **ORRA-2101_PitchRoad_1m_C**: Nine courses across the road, no stone crosses a joint. Pitch it about its own pivot (start joint at road level) and put the next piece at its end point. Up to 5 degrees between two pieces: the road surface stays closed, kerb and pavement joints 0.12 m higher open or close by at most 11 mm. A, B and C can follow each other in any order. Butts against ORRA-0101 tiles at x = +/-2 m.
* **ORRA-2101_PitchRoad_1m_W2_A**: Nine courses across the road, no stone crosses a joint. Pitch it about its own pivot (start joint at road level) and put the next piece at its end point. Up to 5 degrees between two pieces: the road surface stays closed, kerb and pavement joints 0.12 m higher open or close by at most 11 mm. A, B and C can follow each other in any order. Butts against ORRA-0101 tiles at x = +/-2 m.
* **ORRA-2101_PitchRoad_1m_W2_B**: Nine courses across the road, no stone crosses a joint. Pitch it about its own pivot (start joint at road level) and put the next piece at its end point. Up to 5 degrees between two pieces: the road surface stays closed, kerb and pavement joints 0.12 m higher open or close by at most 11 mm. A, B and C can follow each other in any order. Butts against ORRA-0101 tiles at x = +/-2 m.
* **ORRA-2102_PitchPave_1m_A**: Pavement that follows the slope with the road. In a run it keeps the pitch of its road piece. A and B can follow each other in any order. Pitch it about its own pivot (start joint at road level) and put the next piece at its end point. Up to 5 degrees between two pieces: the road surface stays closed, kerb and pavement joints 0.12 m higher open or close by at most 11 mm.
* **ORRA-2102_PitchPave_1m_B**: Pavement that follows the slope with the road. In a run it keeps the pitch of its road piece. A and B can follow each other in any order. Pitch it about its own pivot (start joint at road level) and put the next piece at its end point. Up to 5 degrees between two pieces: the road surface stays closed, kerb and pavement joints 0.12 m higher open or close by at most 11 mm.
* **ORRA-2103_CrossingRoad_Walk1m**: Pale flagged walking strip. Repeat it for a wider crossing. Pitch it about its own pivot (start joint at road level) and put the next piece at its end point. Up to 5 degrees between two pieces: the road surface stays closed, kerb and pavement joints 0.12 m higher open or close by at most 11 mm.
* **ORRA-2103_CrossingRoad_Edge1m**: Edge piece: pale stone edging at the start, then road courses. Use it at the start of a crossing, and turned by 180 degrees at the end. Pitch it about its own pivot (start joint at road level) and put the next piece at its end point. Up to 5 degrees between two pieces: the road surface stays closed, kerb and pavement joints 0.12 m higher open or close by at most 11 mm.
* **ORRA-2103_CrossingRoad_Walk1m_W2**: Pale flagged walking strip. Repeat it for a wider crossing. Pitch it about its own pivot (start joint at road level) and put the next piece at its end point. Up to 5 degrees between two pieces: the road surface stays closed, kerb and pavement joints 0.12 m higher open or close by at most 11 mm.
* **ORRA-2103_CrossingRoad_Edge1m_W2**: Edge piece: pale stone edging at the start, then road courses. Use it at the start of a crossing, and turned by 180 degrees at the end. Pitch it about its own pivot (start joint at road level) and put the next piece at its end point. Up to 5 degrees between two pieces: the road surface stays closed, kerb and pavement joints 0.12 m higher open or close by at most 11 mm.
* **ORRA-1609_CrossingRamp_Mid1m**: Middle piece: gutter bridged by flush cover stones with a 16 mm drain slot, kerb down to 5 mm, ramp 1:12, ribbed warning strip. Repeat it for a wider crossing. Order along +X: FlareL, Mid (any number), FlareR. Fits between KerbDrain pieces and replaces the first 2 m of pavement. Pitch it about its own pivot (start joint at road level) and put the next piece at its end point. Up to 5 degrees between two pieces: the road surface stays closed, kerb and pavement joints 0.12 m higher open or close by at most 11 mm.
* **ORRA-1609_CrossingRamp_FlareL**: Left flare: the kerb comes down over 1 m (1:8.3) and the gutter stays open. Order along +X: FlareL, Mid (any number), FlareR. Fits between KerbDrain pieces and replaces the first 2 m of pavement. Pitch it about its own pivot (start joint at road level) and put the next piece at its end point. Up to 5 degrees between two pieces: the road surface stays closed, kerb and pavement joints 0.12 m higher open or close by at most 11 mm.
* **ORRA-1609_CrossingRamp_FlareR**: Right flare: the kerb rises over 1 m (1:8.3) and the gutter stays open. Order along +X: FlareL, Mid (any number), FlareR. Fits between KerbDrain pieces and replaces the first 2 m of pavement. Pitch it about its own pivot (start joint at road level) and put the next piece at its end point. Up to 5 degrees between two pieces: the road surface stays closed, kerb and pavement joints 0.12 m higher open or close by at most 11 mm.
* **ORRA-1610_KerbDrain_1m_A**: Replaces 1 m of ORRA-0110 plus ORRA-0107 straight kerb with one mesh and the same section: gutter 0.34 m wide and 62 mm deep, kerb 0.16 x 0.12 m. Pitch it about its own pivot (start joint at road level) and put the next piece at its end point. Up to 5 degrees between two pieces: the road surface stays closed, kerb and pavement joints 0.12 m higher open or close by at most 11 mm.
* **ORRA-1610_KerbDrain_1m_B**: Replaces 1 m of ORRA-0110 plus ORRA-0107 straight kerb with one mesh and the same section: gutter 0.34 m wide and 62 mm deep, kerb 0.16 x 0.12 m. Pitch it about its own pivot (start joint at road level) and put the next piece at its end point. Up to 5 degrees between two pieces: the road surface stays closed, kerb and pavement joints 0.12 m higher open or close by at most 11 mm.
* **ORRA-1611_KerbDrain_Grate1m**: Kerb and gutter with a cast grate set into the bottom of the dish, so water really runs to it. Slots 15 to 21 mm. Dark sump included: no hole in the ground needed. One every 8 to 12 m, and at low points. Pitch it about its own pivot (start joint at road level) and put the next piece at its end point. Up to 5 degrees between two pieces: the road surface stays closed, kerb and pavement joints 0.12 m higher open or close by at most 11 mm.
* **ORRA-1607_KerbDrain_CurveR2**: 45 degree street corner, pavement inside the bend, back-edge radius 2.0 m: two pieces make 90 degrees and ORRA-0102_FlagPath_QuarterR2 fills the corner. Lay it flat or tilt whole corners; do not pitch the two halves against each other.
* **ORRA-2115_Boardwalk_Deck1m**: Deck only, no piles. Put a PileBent under every joint, or at least every 2 m. Pitch it about its own pivot (start joint at road level) and put the next piece at its end point. Up to 5 degrees between two pieces: the road surface stays closed, kerb and pavement joints 0.12 m higher open or close by at most 11 mm.
* **ORRA-2115_Boardwalk_Deck2m**: Deck only, no piles. Put a PileBent under every joint, or at least every 2 m. For level runs; use the 1 m deck on slopes and curves.
* **ORRA-2115_Boardwalk_PileBent3m**: Cap beam and two piles reaching z = -3 m. Adjust: keep the pivot at deck height and let the ground hide the rest; scaling Z between 0.8 and 1.5 is safe because the cap is at the pivot. Tide marks are left to the material (height band), since the water level differs per place.
* **ORRA-2115_Boardwalk_PileBent6m**: Cap beam and two piles reaching z = -6 m. Adjust: keep the pivot at deck height and let the ground hide the rest; scaling Z between 0.8 and 1.5 is safe because the cap is at the pivot. Cross braces between z = -0.6 and -2.3 for tall trestles. Tide marks are left to the material (height band), since the water level differs per place.
* **ORRA-2115_Boardwalk_Pile6m**: Loose 6 m pile for corners, mooring and odd widths. Sink it to the length you need, or scale Z between 0.8 and 1.5.
* **ORRA-0101_CobbleRoad_Calm_A**: Replaces ORRA-0101_CobbleRoad_A/B one to one: same stone layout, one stone type, brightness spread per stone cut to about a third, flatter tops. A and B interlock on all sides.
* **ORRA-0101_CobbleRoad_Calm_B**: Replaces ORRA-0101_CobbleRoad_A/B one to one: same stone layout, one stone type, brightness spread per stone cut to about a third, flatter tops. A and B interlock on all sides.
* **ORRA-0106_MossySteps_Light**: Light version of MossySteps: same stones, same size, pivot, joints and collision, so it swaps one to one. 5 risers of 0.16 m, treads 0.40 m, clear width 1.9 m. Chain by placing the next pivot at (2.0, 0, 0.8). Collision is one ramp through the nosings that starts 0.40 m before the first riser.
* **ORRA-0116_StoneFootbridge_Light**: Light version of StoneFootbridge: same stones, same size, pivot, joints and collision, so it swaps one to one. Clear deck 2.0 m, parapet 0.77 m, deck rises 0.55 m (steepest slope 16 degrees). Arch opening 4.0 m wide, soffit crown at z = 0.07, abutments reach z = -1.7. Headroom depends on how deep the water is set.
* **ORRA-0117_RopeDeck_Span8m_Light**: Light version of RopeDeck_Span8m: same stones, same size, pivot, joints and collision, so it swaps one to one. Complete 8 m crossing with 0.45 m sag, end posts, sills and stone anchors. Clear width 1.2 m, hand rope at 1.0 m. Static mesh: sway needs a material offset or rig in Unreal.
* **ORRA-0118_CoveredBridgePortal_Light**: Light version of CoveredBridgePortal: same stones, same size, pivot, joints and collision, so it swaps one to one. Clear opening 2.78 m wide between the plinths, 3.0 m high. Back end (x = 2.0) is open and square so roof, plates and deck can continue in a later bridge bay module. Shingled roof, louvred gable vent.
* **ORRA-0120_StairRestLanding_Light**: Light version of StairRestLanding: same stones, same size, pivot, joints and collision, so it swaps one to one. Two flights of 4 risers (0.15 x 0.30 m) around a 1.9 m landing with a stone bench; clear width 2.3 m. Walk collision is two ramps and a flat; the lower ramp starts 0.30 m before the first riser.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_EarthPacked | 2.0 | 2048 px |  |
| M_BM_JointCalm | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SettCalm | 1.0 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 24 passed clean, 6 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-2115_Boardwalk_Deck1m: seam_x: 6 of 6 capped seam vertices are more than 1 mm from the opposite edge (worst inf mm): ends are closed, so a visible step, not a hole
* ORRA-2115_Boardwalk_Deck2m: seam_x: 6 of 6 capped seam vertices are more than 1 mm from the opposite edge (worst inf mm): ends are closed, so a visible step, not a hole
* ORRA-2115_Boardwalk_PileBent3m: pivot: origin is 0.216 m outside the bounds
* ORRA-2115_Boardwalk_PileBent6m: pivot: origin is 0.216 m outside the bounds
* ORRA-0101_CobbleRoad_Calm_A: loose_geometry: 21 loose vertices, 0 loose edges
* ORRA-0101_CobbleRoad_Calm_A: seam_y: all 24 open seam vertices lie within 1 mm of the opposite edge; 3 of 1077 capped seam vertices are more than 1 mm from the opposite edge (worst 2.2 mm): ends are closed, so a visible step, not a hole
* ORRA-0101_CobbleRoad_Calm_B: loose_geometry: 21 loose vertices, 0 loose edges
* ORRA-0101_CobbleRoad_Calm_B: seam_y: all 24 open seam vertices lie within 1 mm of the opposite edge; 3 of 1077 capped seam vertices are more than 1 mm from the opposite edge (worst 2.2 mm): ends are closed, so a visible step, not a hole

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials

* New: `M_BM_SettCalm` (paving stone) and `M_BM_JointCalm` (joint filling), 1 m tiles at 1024 px.
* Vertex colour A (brightness per stone) now stays between about 0.3 and 0.7. For older meshes the same effect needs no new import: in the master material,
  lower the strength of the per-stone tint from 0.42 to about 0.15 and raise its base from 0.78 to 0.92.
* Piles carry no painted tide mark, because water level differs per place. Add wetness and algae in the material by world height, about 0.4 m either side of the water line.

## Known weak points

* The setts are deliberately regular. Long flat streets may look too even: mix A, B and C, and use the random cobbles (ORRA-0101) on squares.
* `PitchRoad_1m` A, B and C use the same bond with other joint positions: over a third of the surface differs by more than 3 mm. They exist to hide repetition and count as one
  catalog row. The manifest checker reports them as similar meshes, which is right.
* The grate piece has no gully trap or pipe below the sump. Its slots are 15 to 21 mm wide.
* The flares of the crossing ramp slope 1:8.3, steeper than the 1:12 of the walking line.
* `KerbDrain_CurveR2` must be laid flat or tilted as a whole corner. There is no pitched curve.
* There is no 3 m wide road piece. Use one 2 m piece plus kerbs, or ask for the widths Bellmouth really needs.
* Light versions show simpler stone outlines in close-up. Use the first edition where the player stands right next to the masonry.

## Fixed in earlier batches at the same time

A new check (`tools/orient_check.py`) found surfaces that were turned inside out. Blender shows both sides, Unreal does not, so previews never revealed it:
`ORRA-0111_DrainGrate` (all bars), `ORRA-0114_TerracedWall` (three drain pipes) and `ORRA-0153_SpringSurround` (the earth bank). All three are rebuilt; please import them again.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0116_StoneFootbridge_Light`: the stones on the underside of the arch now lie on the curve, with joints of 7 mm and slightly worn edges; before, each stone was a flat slab tilted against its neighbours, which looked like fish scales in low light. Origin, size, connection points, collision and material names are unchanged.
* `0116_StoneFootbridge_Light`: the mortar behind the stones of both parapets now reaches the end of the piece; before, it stopped 3 to 5 cm short and one could see through the joint between two pieces. Origin, size, connection points, collision and material names are unchanged.
* `0118_CoveredBridgePortal_Light`: ridge boards, cut roof ends, rafters and gable boards no longer share a plane (1 to 3 mm apart), so nothing flickers there. The outer size changes by 4 mm. Origin, connection points, collision and material names are unchanged.
* `0116_StoneFootbridge_Light`: mortar now lies behind the joints of the stones in the face of the arch; before, one saw the sky through slits up to 14 cm high at the lower edge when standing under the arch. Origin, size, connection points, collision and material names are unchanged.
* `0116_StoneFootbridge_Light`: stones now fill the strips beside the arch, where only mortar showed. Below the string course and between parapet and coping one can no longer see through the bridge. Origin, size, connection points, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: the stone beside the steps of `0106_MossySteps_Light` (34 mm). Origin, module size, connection points, collision and material names are unchanged.
