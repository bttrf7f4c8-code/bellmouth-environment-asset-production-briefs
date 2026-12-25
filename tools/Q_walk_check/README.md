# Tool Q: walk check

Walks a player-sized body (0.36 m radius, 1.92 m high, 0.45 m step) through finished FBX pieces and reports which floors it reaches.

```
python tools/Q_walk_check/walk_check.py Batch_005
python tools/Q_walk_check/walk_check.py Batch_005 --only ORRA-0009 --floors 0,3.1,6.2 --ground -0.15
```

* It walks twice: against the UCX collision hulls, which is what a character meets in Unreal, and against the visible surface.
* Expected floors come from `--floors` or from `<batch>/walk_floors.json`. A floor that is not reached is a FAIL.
* Report: `<batch>/validation/walk_report.json` with the reached area per height.

Limits: a grid of 0.1 m, no jumping or crouching, no slope limit. Doors are taken as they stand in the file. It finds blocked doors and stairs before import;
it does not replace a walk or a navigation mesh in Unreal.
