# Handoff: Orra / Bellmouth, Batch_011 (street fit set)

**What this is.** Street, gutter, kerb, pavement and quay pieces with the profile you measured in Reach123, taper stones for open ends, and a script that cuts sections to any measured length and pitch.
Eight new catalog rows: ORRA-0602, 0610, 1101, 1602, 2107, 2109, 2110, 2111.

**What you are asked to do.** Work in a copy of the map, not in the live streets.
1. Put `RiseStreet_1m_A/B/C` on three or four sections of the uphill street, at the same start points and pitches. Compare the edges with the street that is there: does the gutter meet the paving?
2. Put `RiseStreet_Steep1055` at (-2959.82, 0, 147.17), pitch -19.7151, and walk it.
3. Fill one quay module with six `QuayStreet` pieces. Coordinates are in `README.md`. Check that the side inlet stays visible.
4. Close the ends of the Batch_006 pilot with the `EntryTaper` pieces and walk over them.

**Three questions back** (nothing waits for them)
* How far below the crown is the edge of the paving at Y = +/-208.3?
* On which side of `SM_DrainWalk` is the inlet, and how high is its opening?
* Can you send `SiteSections.json`? Then the whole uphill street can be cut to size here.

**Checked.** Re-import of every FBX, surface direction, a 19 m test street without holes. Results are in `validation/`.

**Not checked.** Anything in Unreal for this set. Assumptions and weak points are at the end of `README.md`.
