# leaf_lod: lighter levels for plants made of many small leaves

Unreal's mesh reduction welds or drops leaves at random, so crowns get thin and flicker when the level changes. `leaf_lod.py` takes whole leaves away, spread evenly, and enlarges the ones that stay until the plant covers as much of the picture as before. Trunk and branches are simplified on their own; a branch keeps its old shape where the simplified one would turn inside out. Stones, short knee roots and other compact bodies are never left out, however small, and get their old size back after they were simplified.

    from leaf_lod import load, reduce
    a = load("Batch_007/meshes/ORRA-0162_MatureBroadOak.fbx")
    b = reduce(a, leaf=lambda slot: "Foliage" in slot, keep=.35, solid=.35)

`Batch_081` and `Batch_083` were made with it. Their `calibrate.py` finds the growth of the leaves by drawing both levels at the size they have on the screen, `compare.py` measures the result. Needs Blender's Python (`bpy`) and numpy.

    python tools/leaf_lod/check_levels.py Batch_083

compares the finished FBX files with level 0: material slots, vertex colours, outer box, missing stones. It writes `validation/levels_report.json`.

**Corrected on 2026-12-28.** `load()` read the vertex colours of the FBX files as sRGB, but they are stored as plain numbers. In every level made before that day (the first edition of `Batch_081`) wetness, moss and grime came out far too low, so a mossy trunk turned clean at the change of level. `check_levels.py` was written because the picture comparison could not notice it: there, both sides had gone through the same wrong step.
