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
