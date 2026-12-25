# Tool C: street fitter

The code lives with the pieces it cuts: `Batch_011/street_fitter.py` (needs `street_parts.py`, `roads_v1.py`, `roads_v2.py` and `orra_core.py` beside it).

Input: start point, yaw, pitch and length of every street section, or the joints along the crown of the road, in Unreal centimetres.
Output: fitted FBX pieces with collision, `placements.csv` / `placements.json` with Unreal locations and rotations, `report.json` with gaps, bevels, arcs and a hole test of every joint.
It writes files only. It does not open or change an Unreal project.

Limits: pitch changes are bevelled or bent, turns in plan are only reported. No junctions, no automatic route finding.
