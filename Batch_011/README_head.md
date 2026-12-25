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
