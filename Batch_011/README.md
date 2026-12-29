# Batch_011 - Bellmouth street fit set

Pieces cut to the sizes measured in Unreal (map Reach123). They answer the second feedback file, after the 171.88 m walking test of Batch_006.

## What was asked, what to use

| Request | Pieces |
|---|---|
| Uphill street: road 416.6, gutter 15.2, kerb face at 223.5, kerb 20.6, total 488.2 cm, kerb top 6.5 cm above the crown | `ORRA-1101_RiseStreet_1m_A/B/C`: the whole section in one mesh. `_Grip` with raised rows for steep stretches, `ORRA-2111_RiseStreet_Grate1m` with a grate in both gutters |
| Keep the paving that is there, replace only the edge | `ORRA-2110_RiseEdge_1m_A/B`, `_050`: gutter and kerb only. `ORRA-2107_RiseEdge_Return90` for side streets |
| Custom section length, shared edge datums | `street_fitter.py` cuts every piece to its measured length and pitch. Ready-made: `_050`, `_025` and `RiseStreet_Steep1055` |
| Bevel or shorter transition above 5 degrees | `RiseStreet_Foot521_050` (the 5.2101 degree break at the foot), `RiseStreet_Crest5_050`; the fitter bevels smaller changes and puts an arc into larger ones |
| Sidewalks of 200 cm do not fit | `ORRA-0602_RiseWalk` in 120, 90 and 60 cm |
| Crossing in the same section | `ORRA-2109_RiseStreet_CrossEdge1m`, `_CrossWalk1m`, `RiseWalk_RampFlareL`, `_RampMid1m`, `_RampFlareR` |
| Quay: 400 cm including drainage, side inlet stays visible | `ORRA-1602_QuayStreet_1m_A/B`, `_Grate1m`: 370 cm of flags and a 30 cm open channel along the inlet side |
| Quay: separate inset drain | `ORRA-0610_QuayDrain_Inset1m` (needs a gap in the paving) or `_LayOn1m` and `_LayOnEnd` (8 mm high, lies on the paving, nothing to cut) |
| Taper stones for the open ends of the Batch_006 pilot | `ORRA-2101_PitchRoad_EntryTaper` (4 m and 2 m), `ORRA-1610_KerbDrain_EntryTaperL/R`, `ORRA-2102_PitchPave_EntryTaper`. For this set: `RiseStreet_EntryTaper`, `RiseWalk_W120_EntryTaper` |
| Adapt for cost | `ORRA-0114_TerracedWall_Light`, `ORRA-0112_CulvertEntrance_Light`, `ORRA-0119_SwitchbackLanding_Light`. Light versions of 0106, 0116, 0117, 0118 and 0120 are in Batch_006 |

Eight catalog rows are new here: ORRA-0602, 0610, 1101, 1602, 2107, 2109, 2110 and 2111. Everything else belongs to rows that were already counted.

| Cost, triangles | Batch_006 kit per metre | This set per metre |
|---|---:|---:|
| Road, both gutters, both kerbs | 21,900 in 3 pieces, 5.0 m wide | 22,200 in 1 piece, 4.88 m wide |
| Both pavements | 9,400 (2 x 2.0 m) | 5,300 (2 x 1.2 m) |

## Placing it (Unreal centimetres, Y already turned)

**Uphill street.** Same convention as in the level: pivot at the start joint on the crown, +X runs downhill, pitch is negative. Use the start point and the pitch of the section you replace.

* Pavements go into the space of the street piece, with the same pitch and yaw: left side at local (0, -244.1, +6.5). Right side: turn by 180 degrees and place at the end joint, local (100, +244.1, +6.5), pitch with the opposite sign.
* Edge pieces only: local (0, -208.3, 0), other side turned by 180 degrees at local (100, +208.3, 0).
* `RiseStreet_Steep1055` fits the measured section at (-2959.82, 0, 147.17), pitch -19.7151, length 105.46. Its end is bevelled for the next pitch of -18.2747. Its start is square, because the pitch before it is not in the feedback.
* `RiseStreet_Foot521_050` replaces 25 cm on both sides of the break from -6.529 to -1.3189. Place it 25.0 cm before the break with pitch -6.529. The neighbours must end and start 25 cm away from the break.
* Crossing along +X: CrossEdge, CrossWalk (any number), CrossEdge turned by 180 degrees at its end joint. Pavement beside it on the left: RampFlareL, RampMid, RampFlareR.

**Quay.** One module of `SM_DrainWalk` at (10800, -5100, -1185.8) covers X 10800 to 11200 and Y -5100 to -4500. Six `QuayStreet` pieces fill it:

* channel on the +X side: yaw 90, first piece at (11000, -5100, -1185.8), next ones at Y -5000, -4900, -4800, -4700, -4600
* channel on the -X side: yaw -90, first piece at (11000, -4500, -1185.8), next ones at Y -4600 to -5000

The flagstones end at Z +0.6 cm at most, the channel lies up to 3 cm lower, the pieces are 17 cm deep. The collision plate that is there now would cover the channel, so a character walks up to 3 cm above its bottom. That is hardly visible.

## Cutting pieces to the real street

```
pip install bpy==5.2.6 numpy pillow
python street_fitter.py my_street.json --out fitted/mine --walk-left 1.2 --walk-right 0.6
```

Input is the list of sections as the level shows them: start point, yaw, pitch, length in centimetres (`examples/uphill_street.json`). Output: one FBX per different piece with collision, `placements.csv` with
the Unreal location and rotation of each piece, and `report.json` with gaps between sections and a hole test of every joint. It only writes files and never touches an Unreal project.
If it is easier, send `SiteSections.json` and the finished pieces come back.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1101_RiseStreet_1m_A | primary | 1 x 4.88 x 0.31 | 1 x 4.88 x 0 | 22,174 | 7 | start joint on the centre line, z = 0 at the crown of the road |
| ORRA-1101_RiseStreet_1m_B | alternate | 1 x 4.88 x 0.31 | 1 x 4.88 x 0 | 22,132 | 7 | start joint on the centre line, z = 0 at the crown of the road |
| ORRA-1101_RiseStreet_1m_C | alternate | 1 x 4.88 x 0.31 | 1 x 4.88 x 0 | 22,216 | 7 | start joint on the centre line, z = 0 at the crown of the road |
| ORRA-1101_RiseStreet_1m_Grip | alternate | 1 x 4.88 x 0.31 | 1 x 4.88 x 0 | 20,158 | 7 | start joint on the centre line, z = 0 at the crown of the road |
| ORRA-1101_RiseStreet_050 | companion | 0.5 x 4.88 x 0.31 | 0.5 x 4.88 x 0 | 10,272 | 7 | start joint on the centre line, z = 0 at the crown of the road |
| ORRA-1101_RiseStreet_025 | companion | 0.25 x 4.88 x 0.31 | 0.25 x 4.88 x 0 | 5,948 | 7 | start joint on the centre line, z = 0 at the crown of the road |
| ORRA-1101_RiseStreet_Steep1055 | companion | 1.06 x 4.88 x 0.31 | one-off | 20,200 | 7 | start joint on the centre line, z = 0 at the crown of the road |
| ORRA-1101_RiseStreet_Foot521_050 | companion | 0.52 x 4.88 x 0.33 | one-off | 10,272 | 14 | start joint on the centre line, z = 0 at the crown of the road |
| ORRA-1101_RiseStreet_Crest5_050 | companion | 0.5 x 4.88 x 0.33 | one-off | 10,272 | 14 | start joint on the centre line, z = 0 at the crown of the road |
| ORRA-1101_RiseStreet_EntryTaper | companion | 1.5 x 4.88 x 0.3 | one-off | 32,118 | 5 | start joint on the centre line, z = 0 at the crown of the road |
| ORRA-0602_RiseWalk_W120_1m_A | primary | 1 x 1.2 x 0.22 | 1 x 1.2 x 0 | 2,680 | 1 | start joint on the kerb side (y = 0), z = 0 at the walking surface; place it at y = 2.441, z = 0.065 of a RiseStreet piece |
| ORRA-0602_RiseWalk_W120_1m_B | alternate | 1 x 1.2 x 0.22 | 1 x 1.2 x 0 | 2,584 | 1 | start joint on the kerb side (y = 0), z = 0 at the walking surface; place it at y = 2.441, z = 0.065 of a RiseStreet piece |
| ORRA-0602_RiseWalk_W90_1m | alternate | 1 x 0.9 x 0.22 | 1 x 0.9 x 0 | 1,804 | 1 | start joint on the kerb side (y = 0), z = 0 at the walking surface; place it at y = 2.441, z = 0.065 of a RiseStreet piece |
| ORRA-0602_RiseWalk_W60_1m | alternate | 1 x 0.6 x 0.22 | 1 x 0.6 x 0 | 1,548 | 1 | start joint on the kerb side (y = 0), z = 0 at the walking surface; place it at y = 2.441, z = 0.065 of a RiseStreet piece |
| ORRA-0602_RiseWalk_W120_050 | companion | 0.5 x 1.2 x 0.22 | 0.5 x 1.2 x 0 | 1,456 | 1 | start joint on the kerb side (y = 0), z = 0 at the walking surface; place it at y = 2.441, z = 0.065 of a RiseStreet piece |
| ORRA-0602_RiseWalk_W120_025 | companion | 0.25 x 1.2 x 0.22 | 0.25 x 1.2 x 0 | 1,024 | 1 | start joint on the kerb side (y = 0), z = 0 at the walking surface; place it at y = 2.441, z = 0.065 of a RiseStreet piece |
| ORRA-0602_RiseWalk_W120_Foot521_050 | companion | 0.51 x 1.2 x 0.24 | one-off | 1,456 | 2 | start joint on the kerb side (y = 0), z = 0 at the walking surface; place it at y = 2.441, z = 0.065 of a RiseStreet piece |
| ORRA-0602_RiseWalk_W120_Crest5_050 | companion | 0.5 x 1.2 x 0.24 | one-off | 1,456 | 2 | start joint on the kerb side (y = 0), z = 0 at the walking surface; place it at y = 2.441, z = 0.065 of a RiseStreet piece |
| ORRA-0602_RiseWalk_W120_EntryTaper | companion | 1.5 x 1.2 x 0.23 | one-off | 4,300 | 1 | start joint on the kerb side (y = 0), z = 0 at the walking surface; place it at y = 2.441, z = 0.065 of a RiseStreet piece |
| ORRA-2110_RiseEdge_1m_A | primary | 1 x 0.36 x 0.28 | 1 x 0 x 0 | 2,136 | 3 | start joint on the edge of the road paving (y = 0), z = 0 at the crown of the road; place it at y = 2.083 |
| ORRA-2110_RiseEdge_1m_B | alternate | 1 x 0.36 x 0.28 | 1 x 0 x 0 | 2,104 | 3 | start joint on the edge of the road paving (y = 0), z = 0 at the crown of the road; place it at y = 2.083 |
| ORRA-2110_RiseEdge_050 | companion | 0.5 x 0.36 x 0.28 | 0.5 x 0 x 0 | 1,082 | 3 | start joint on the edge of the road paving (y = 0), z = 0 at the crown of the road; place it at y = 2.083 |
| ORRA-2111_RiseStreet_Grate1m | primary | 1 x 4.88 x 0.31 | 1 x 4.88 x 0 | 34,704 | 7 | start joint on the centre line, z = 0 at the crown of the road |
| ORRA-2107_RiseEdge_Return90 | primary | 0.96 x 0.96 x 0.29 | one-off | 2,846 | 12 | start joint on the road edge (y = 0), z = 0 at the crown of the road; tangent along +X |
| ORRA-2109_RiseWalk_RampMid1m | primary | 1 x 1.2 x 0.25 | 1 x 1.2 x 0 | 6,682 | 2 | start joint on the kerb side (y = 0), z = 0 at the walking surface; place it at y = 2.441, z = 0.065 of a RiseStreet piece |
| ORRA-2109_RiseWalk_RampFlareL | companion | 1 x 1.2 x 0.25 | 1 x 1.2 x 0 | 2,752 | 2 | start joint on the kerb side (y = 0), z = 0 at the walking surface; place it at y = 2.441, z = 0.065 of a RiseStreet piece |
| ORRA-2109_RiseWalk_RampFlareR | companion | 1 x 1.2 x 0.25 | 1 x 1.2 x 0 | 2,800 | 2 | start joint on the kerb side (y = 0), z = 0 at the walking surface; place it at y = 2.441, z = 0.065 of a RiseStreet piece |
| ORRA-2109_RiseStreet_CrossWalk1m | companion | 1 x 4.88 x 0.25 | 1 x 4.88 x 0 | 19,208 | 5 | start joint on the centre line, z = 0 at the crown of the road; people cross along Y |
| ORRA-2109_RiseStreet_CrossEdge1m | companion | 1 x 4.88 x 0.31 | 1 x 4.88 x 0 | 20,886 | 7 | start joint on the centre line, z = 0 at the crown of the road; people cross along Y |
| ORRA-1602_QuayStreet_1m_A | primary | 1 x 4 x 0.18 | 1 x 4 x 0 | 6,992 | 3 | start joint on the centre line, z = 0 at the walking surface; the open channel lies along y = +2.0 |
| ORRA-1602_QuayStreet_1m_B | alternate | 1 x 4 x 0.18 | 1 x 4 x 0 | 7,016 | 3 | start joint on the centre line, z = 0 at the walking surface; the open channel lies along y = +2.0 |
| ORRA-1602_QuayStreet_Grate1m | companion | 1 x 4 x 0.18 | 1 x 4 x 0 | 13,252 | 3 | start joint on the centre line, z = 0 at the walking surface; the open channel lies along y = +2.0 |
| ORRA-0610_QuayDrain_Inset1m | primary | 1 x 0.3 x 0.17 | 1 x 0 x 0 | 2,684 | 1 | start joint on the centre line of the slot; z = 0 is the surface of the paving around it |
| ORRA-0610_QuayDrain_LayOn1m | companion | 1 x 0.3 x 0.04 | 1 x 0 x 0 | 2,972 | 1 | start joint on the centre line of the slot; z = 0 is the surface of the paving around it |
| ORRA-0610_QuayDrain_LayOnEnd | companion | 0.3 x 0.3 x 0.05 | one-off | 1,448 | 1 | start joint on the centre line of the slot; z = 0 is the surface of the paving around it |
| ORRA-2101_PitchRoad_EntryTaper | companion | 1.5 x 4 x 0.24 | one-off | 24,532 | 1 | start joint on the centre line, z = 0 at the walking surface |
| ORRA-2101_PitchRoad_EntryTaper_W2 | companion | 1.5 x 2 x 0.24 | one-off | 11,792 | 1 | start joint on the centre line, z = 0 at the walking surface |
| ORRA-2102_PitchPave_EntryTaper | companion | 1.5 x 2 x 0.29 | one-off | 7,582 | 1 | start joint on the kerb side (y = 0), z = 0 at the walking surface; place it at y = 2.5, z = 0.12 of a PitchRoad piece |
| ORRA-1610_KerbDrain_EntryTaperL | companion | 1.5 x 0.5 x 0.34 | one-off | 3,088 | 2 | start joint on the road edge (y = 0), z = 0 road level; pavement on +Y, place it at y = +2.0 |
| ORRA-1610_KerbDrain_EntryTaperR | companion | 1.5 x 0.5 x 0.34 | one-off | 3,076 | 2 | start joint on the road edge (y = 0), z = 0 road level; pavement on -Y, place it at y = -2.0 |
| ORRA-0112_CulvertEntrance_Light | alternate | 5.8 x 4.24 x 2.55 | one-off | 51,642 | 11 | centre of the opening at the face of the headwall, z = 0 water invert; channel leaves along -Y |
| ORRA-0114_TerracedWall_Light | alternate | 4 x 1.66 x 2.66 | 4 x 0 x 0 | 32,763 | 3 | start of the run, lower face on y = 0, z = 0 lower grade; retained earth beyond y = 1.6 |
| ORRA-0119_SwitchbackLanding_Light | alternate | 4 x 4 x 2.21 | one-off | 30,702 | 11 | outer edge of the turn on the axis between the legs, z = 0 at the lower leg |

### Notes per asset

* **ORRA-1101_RiseStreet_1m_A**: Whole street section in one mesh: crowned road 4.166 m, gutter 0.152 m and kerb 0.206 m on both sides, 4.882 m in total, kerb top 0.065 m above the crown. Pitch it about its own pivot; the next piece starts at its end joint. Up to 5 degrees between two square ends.
* **ORRA-1101_RiseStreet_1m_B**: Whole street section in one mesh: crowned road 4.166 m, gutter 0.152 m and kerb 0.206 m on both sides, 4.882 m in total, kerb top 0.065 m above the crown. Pitch it about its own pivot; the next piece starts at its end joint. Up to 5 degrees between two square ends.
* **ORRA-1101_RiseStreet_1m_C**: Whole street section in one mesh: crowned road 4.166 m, gutter 0.152 m and kerb 0.206 m on both sides, 4.882 m in total, kerb top 0.065 m above the crown. Pitch it about its own pivot; the next piece starts at its end joint. Up to 5 degrees between two square ends.
* **ORRA-1101_RiseStreet_1m_Grip**: Whole street section in one mesh: crowned road 4.166 m, gutter 0.152 m and kerb 0.206 m on both sides, 4.882 m in total, kerb top 0.065 m above the crown. Every third course is a raised row of longer stones, for grip on steep stretches. Pitch it about its own pivot; the next piece starts at its end joint. Up to 5 degrees between two square ends.
* **ORRA-1101_RiseStreet_050**: Whole street section in one mesh: crowned road 4.166 m, gutter 0.152 m and kerb 0.206 m on both sides, 4.882 m in total, kerb top 0.065 m above the crown. Pitch it about its own pivot; the next piece starts at its end joint. Up to 5 degrees between two square ends.
* **ORRA-1101_RiseStreet_025**: Whole street section in one mesh: crowned road 4.166 m, gutter 0.152 m and kerb 0.206 m on both sides, 4.882 m in total, kerb top 0.065 m above the crown. Pitch it about its own pivot; the next piece starts at its end joint. Up to 5 degrees between two square ends.
* **ORRA-1101_RiseStreet_Steep1055**: Whole street section in one mesh: crowned road 4.166 m, gutter 0.152 m and kerb 0.206 m on both sides, 4.882 m in total, kerb top 0.065 m above the crown. Every third course is a raised row of longer stones, for grip on steep stretches. End cut for a pitch change of +1.44 degrees. Pitch it about its own pivot; the next piece starts at its end joint. Up to 5 degrees between two square ends.
* **ORRA-1101_RiseStreet_Foot521_050**: Whole street section in one mesh: crowned road 4.166 m, gutter 0.152 m and kerb 0.206 m on both sides, 4.882 m in total, kerb top 0.065 m above the crown. Bends by 5.21 degrees over 50 cm (the street flattens or turns upwards). Give it the pitch of the piece before it; the piece after it gets that pitch + 5.21 degrees and starts at the `end` point.
* **ORRA-1101_RiseStreet_Crest5_050**: Whole street section in one mesh: crowned road 4.166 m, gutter 0.152 m and kerb 0.206 m on both sides, 4.882 m in total, kerb top 0.065 m above the crown. Bends by 5.00 degrees over 50 cm (the street tips downwards). Give it the pitch of the piece before it; the piece after it gets that pitch - 5.00 degrees and starts at the `end` point.
* **ORRA-1101_RiseStreet_EntryTaper**: Entry piece for RiseStreet: the kerbs sink to the ground, the gutters run out flat. Closes the open end of a street: over 1.5 m it comes down 5 cm to the ground that is already there, and the last row is a band of large bevelled stones. The open face ends 0.22 m deep, so sink it into the ground. At the other end of the street turn it by 180 degrees.
* **ORRA-0602_RiseWalk_W120_1m_A**: Pavement 120 cm wide for places where 2 m do not fit. Street plus two of these: 7.28 m. Pitch it about its own pivot; the next piece starts at its end joint. Up to 5 degrees between two square ends.
* **ORRA-0602_RiseWalk_W120_1m_B**: Pavement 120 cm wide for places where 2 m do not fit. Street plus two of these: 7.28 m. Pitch it about its own pivot; the next piece starts at its end joint. Up to 5 degrees between two square ends.
* **ORRA-0602_RiseWalk_W90_1m**: Pavement 90 cm wide for places where 2 m do not fit. Street plus two of these: 6.68 m. Pitch it about its own pivot; the next piece starts at its end joint. Up to 5 degrees between two square ends.
* **ORRA-0602_RiseWalk_W60_1m**: Pavement 60 cm wide for places where 2 m do not fit. Street plus two of these: 6.08 m. Pitch it about its own pivot; the next piece starts at its end joint. Up to 5 degrees between two square ends.
* **ORRA-0602_RiseWalk_W120_050**: Pavement 120 cm wide for places where 2 m do not fit. Street plus two of these: 7.28 m. Pitch it about its own pivot; the next piece starts at its end joint. Up to 5 degrees between two square ends.
* **ORRA-0602_RiseWalk_W120_025**: Pavement 120 cm wide for places where 2 m do not fit. Street plus two of these: 7.28 m. Pitch it about its own pivot; the next piece starts at its end joint. Up to 5 degrees between two square ends.
* **ORRA-0602_RiseWalk_W120_Foot521_050**: Pavement 120 cm wide for places where 2 m do not fit. Street plus two of these: 7.28 m. Same 5.21 degree bend as the street piece of the same name, 0.065 m above it: place it with the pitch of that street piece.
* **ORRA-0602_RiseWalk_W120_Crest5_050**: Pavement 120 cm wide for places where 2 m do not fit. Street plus two of these: 7.28 m. Same 5.00 degree bend as the street piece of the same name, 0.065 m above it: place it with the pitch of that street piece.
* **ORRA-0602_RiseWalk_W120_EntryTaper**: Entry piece for RiseWalk, 1.20 m wide, slope 1:13. Closes the open end of a street: over 1.5 m it comes down 5 cm to the ground that is already there, and the last row is a band of large bevelled stones. The open face ends 0.22 m deep, so sink it into the ground. At the other end of the street turn it by 180 degrees. Turned by 180 degrees it covers y = 0 to -1.2: shift it by 1.2 m to keep it on the same side.
* **ORRA-2110_RiseEdge_1m_A**: Only the gutter and the kerb of the measured section, 0.358 m wide, to put beside paving that already exists in Bellmouth. The gutter lip is 0.030 m below the crown: compare that with the real edge of the paving before use. For the other side turn it by 180 degrees and place it at the end joint. Pitch it about its own pivot; the next piece starts at its end joint. Up to 5 degrees between two square ends.
* **ORRA-2110_RiseEdge_1m_B**: Only the gutter and the kerb of the measured section, 0.358 m wide, to put beside paving that already exists in Bellmouth. The gutter lip is 0.030 m below the crown: compare that with the real edge of the paving before use. For the other side turn it by 180 degrees and place it at the end joint. Pitch it about its own pivot; the next piece starts at its end joint. Up to 5 degrees between two square ends.
* **ORRA-2110_RiseEdge_050**: Only the gutter and the kerb of the measured section, 0.358 m wide, to put beside paving that already exists in Bellmouth. The gutter lip is 0.030 m below the crown: compare that with the real edge of the paving before use. For the other side turn it by 180 degrees and place it at the end joint. Pitch it about its own pivot; the next piece starts at its end joint. Up to 5 degrees between two square ends.
* **ORRA-2111_RiseStreet_Grate1m**: Whole street section in one mesh: crowned road 4.166 m, gutter 0.152 m and kerb 0.206 m on both sides, 4.882 m in total, kerb top 0.065 m above the crown. A cast grate of 50 x 15 cm sits in each gutter, bars raked against the flow, dark sump included. Pitch it about its own pivot; the next piece starts at its end joint. Up to 5 degrees between two square ends.
* **ORRA-2107_RiseEdge_Return90**: Kerb and gutter turn 90 degrees into a side street, pavement inside the bend. Radius 0.60 m at the back of the kerb, 0.806 m at its face. Same profile as RiseEdge and RiseStreet. Lay it level or tilt it as a whole.
* **ORRA-2109_RiseWalk_RampMid1m**: Middle piece: ramp 1:12 down to the lowered kerb, with a ribbed warning strip. Repeat it as often as RiseStreet_CrossWalk1m. Order along +X: FlareL, Mid, FlareR. 1.20 m wide.
* **ORRA-2109_RiseWalk_RampFlareL**: Left flare beside RiseStreet_CrossEdge1m: the pavement comes down along +X. Order along +X: FlareL, Mid, FlareR. 1.20 m wide.
* **ORRA-2109_RiseWalk_RampFlareR**: Right flare beside RiseStreet_CrossEdge1m: the pavement rises along +X. Order along +X: FlareL, Mid, FlareR. 1.20 m wide.
* **ORRA-2109_RiseStreet_CrossWalk1m**: Walking strip of the crossing: pale flags, kerbs down to 5 mm, gutters bridged by flush stones with a 16 mm slot so the water still runs through. Repeat it for a wider crossing. Beside it: RiseWalk_RampFlareL, RampMid1m, RampFlareR. Pitch it about its own pivot; the next piece starts at its end joint. Up to 5 degrees between two square ends.
* **ORRA-2109_RiseStreet_CrossEdge1m**: Approach to a crossing: both kerbs come down along +X, a pale stone band warns drivers. At the far end of the crossing use it turned by 180 degrees, placed at the end joint. Beside it: RiseWalk_RampFlareL, RampMid1m, RampFlareR. Pitch it about its own pivot; the next piece starts at its end joint. Up to 5 degrees between two square ends.
* **ORRA-1602_QuayStreet_1m_A**: Quay roadbed, 4.00 m wide with its drainage inside that width: 3.70 m of large flags and a 0.30 m open channel that lies against the existing edge with the side inlet. The channel passes in front of the inlet wherever it is, 2.5 cm below the paving, so the inlet stays visible and gets the water. Nothing rises above the paving; the piece is 0.17 m deep. Six pieces fill one 6 m quay module.
* **ORRA-1602_QuayStreet_1m_B**: Quay roadbed, 4.00 m wide with its drainage inside that width: 3.70 m of large flags and a 0.30 m open channel that lies against the existing edge with the side inlet. The channel passes in front of the inlet wherever it is, 2.5 cm below the paving, so the inlet stays visible and gets the water. Nothing rises above the paving; the piece is 0.17 m deep. Six pieces fill one 6 m quay module.
* **ORRA-1602_QuayStreet_Grate1m**: Quay roadbed, 4.00 m wide with its drainage inside that width: 3.70 m of large flags and a 0.30 m open channel that lies against the existing edge with the side inlet. The channel passes in front of the inlet wherever it is, 2.5 cm below the paving, so the inlet stays visible and gets the water. Nothing rises above the paving; the piece is 0.17 m deep. Six pieces fill one 6 m quay module. With a cast grate and a dark sump in the channel.
* **ORRA-0610_QuayDrain_Inset1m**: Slot drain to set into the paving: 0.30 m wide, flush at z = 0, 0.165 m deep, slot 24 mm. The paving needs a 0.30 m wide gap.
* **ORRA-0610_QuayDrain_LayOn1m**: Slot drain that lies on top of paving that is already there: 8 mm high with bevelled edges, so nothing has to be cut. The slot is only 7 mm deep and dark at the bottom. 
* **ORRA-0610_QuayDrain_LayOnEnd**: Slot drain that lies on top of paving that is already there: 8 mm high with bevelled edges, so nothing has to be cut. The slot is only 7 mm deep and dark at the bottom. Closing piece, turn it by 180 degrees for the other end.
* **ORRA-2101_PitchRoad_EntryTaper**: Entry piece for the 4 m road of Batch_006. Closes the open end of a street: over 1.5 m it comes down 5 cm to the ground that is already there, and the last row is a band of large bevelled stones. The open face ends 0.22 m deep, so sink it into the ground. At the other end of the street turn it by 180 degrees.
* **ORRA-2101_PitchRoad_EntryTaper_W2**: Entry piece for the 2 m road of Batch_006. Closes the open end of a street: over 1.5 m it comes down 5 cm to the ground that is already there, and the last row is a band of large bevelled stones. The open face ends 0.22 m deep, so sink it into the ground. At the other end of the street turn it by 180 degrees.
* **ORRA-2102_PitchPave_EntryTaper**: Entry piece for PitchPave, 2.00 m wide, slope 1:9. Closes the open end of a street: over 1.5 m it comes down 5 cm to the ground that is already there, and the last row is a band of large bevelled stones. The open face ends 0.22 m deep, so sink it into the ground. At the other end of the street turn it by 180 degrees. Turned by 180 degrees it covers y = 0 to -2.0: shift it by 2.0 m to keep it on the same side.
* **ORRA-1610_KerbDrain_EntryTaperL**: Left end piece for the KerbDrain run of Batch_006, seen along +X. Closes the open end of a street: over 1.5 m it comes down 5 cm to the ground that is already there, and the last row is a band of large bevelled stones. The open face ends 0.22 m deep, so sink it into the ground. At the other end of the street turn it by 180 degrees. Turned by 180 degrees the left piece becomes the right one of the other end.
* **ORRA-1610_KerbDrain_EntryTaperR**: Right end piece for the KerbDrain run of Batch_006, seen along +X. Closes the open end of a street: over 1.5 m it comes down 5 cm to the ground that is already there, and the last row is a band of large bevelled stones. The open face ends 0.22 m deep, so sink it into the ground. At the other end of the street turn it by 180 degrees. Turned by 180 degrees the left piece becomes the right one of the other end.
* **ORRA-0112_CulvertEntrance_Light**: Light version of CulvertEntrance: same stones, same size, pivot, joints and collision, so it swaps one to one. Opening 1.2 m wide x 1.2 m high, vault 2.0 m deep with a closed dark back wall (scenery, not a passage). Bank soil goes behind the wing walls; road level is the coping top at 1.94 m.
* **ORRA-0114_TerracedWall_Light**: Light version of TerracedWall: same stones, same size, pivot, joints and collision, so it swaps one to one. Lower wall 1.34 m, 0.8 m planting ledge (soil surface included, plants are not), upper grade at 2.40 m. Three weep pipes with stain masks.
* **ORRA-0119_SwitchbackLanding_Light**: Light version of SwitchbackLanding: same stones, same size, pivot, joints and collision, so it swaps one to one. 180 degree turn climbing 0.80 m; legs 1.4 m wide, slope 4 to 10 degrees with four log risers. Border has a 1.0 m skirt to sink into landscape; outer lumps are not periodic because it is a one-off piece.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_EarthPacked | 2.0 | 2048 px |  |
| M_BM_JointCalm | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_SettCalm | 1.0 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 43 passed clean, 0 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.


## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Checks of this set

* `validation/street_test.py` lays a 19 m street with the measured lengths, pitches and the 5.2101 degree break, crossing, grate, pavements and both ends: 20 pieces, 19 joints, no hole, deepest joint 2.6 cm (normal mortar joint). Report: `validation/street_report.json`. Pictures: `previews/_assembly_*.png`.
* Only three spots of that test street are measured (99.3 cm flat piece, 105.46 cm piece at -19.7151 followed by -18.2747, foot break). The rest is invented to connect them.

## Assumed, please compare

* **Level of the road edge.** The feedback gives the kerb top (6.5 cm above the crown), not how far the paving falls towards the gutter. Built: road edge 3.0 cm and gutter bottom 5.0 cm below the crown. If the real paving differs, `RiseEdge` stands too high or too low by that amount. Change `EDGE` and `GUT` at the top of `street_parts.py` and build again.
* **Quay inlet.** Side and height of the inlet are not in the feedback. The channel meets the edge 2.5 cm below the paving.

## Known weak points

* Pieces with square ends (all ready-made 1 m pieces) open or close at the top of the kerb by up to 5.7 mm at a change of 5 degrees. Fitted pieces close completely.
* The fitter bevels changes of pitch, not turns in plan. A bend in plan is reported and left open.
* A fitted street has many different meshes (57 for the test street with two pavements). Ready-made pieces with a scale of 0.97 to 1.03 along X are cheaper and the difference in stone size does not show.
* `QuayDrain_LayOn` is 8 mm high. Its slot is only 7 mm deep and works by its dark bottom.
* The light versions leave out buried stone faces. If a wall is cut open in the level, the inside is empty.
* A ramp of 1:12 needs 108 cm, so crossings need the 1.20 m pavement. There is none for 90 and 60 cm.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `1101_RiseStreet` (10 meshes), `2110_RiseEdge` (3), `2111_RiseStreet_Grate1m` and `2109` (`CrossWalk1m`, `CrossEdge1m`): the end faces were there twice in one plane and are now single. Origin, size, connection points, collision and material names are unchanged.
* `0602_RiseWalk`: the `end` connection of eight ready-made pieces stood 6.5 cm too low in the manifest and now lies on the walking surface. The meshes are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0112_CulvertEntrance_Light`: the stones on the underside of the arch now lie on the curve, with joints of 7 mm and slightly worn edges; before, each stone was a flat slab tilted against its neighbours, which looked like fish scales in low light. Origin, size, connection points, collision and material names are unchanged.
* `0112_CulvertEntrance_Light`: mortar now lies behind the joints of the stones in the face of the arch; before, one saw the sky through slits up to 14 cm high at the lower edge when standing under the arch. Origin, size, connection points, collision and material names are unchanged.
* `0112_CulvertEntrance_Light`: mortar lies behind the joints of the side walls in the passage; before, light came through them. Origin, size, connection points, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: two chips of stone in `0119_SwitchbackLanding_Light` (12 and 15 mm); one pebble that floated 16 cm above the ground is gone. Origin, module size, connection points, collision and material names are unchanged.
