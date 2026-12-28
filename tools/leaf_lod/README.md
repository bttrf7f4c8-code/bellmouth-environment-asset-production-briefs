# leaf_lod: lighter levels for plants made of many small leaves

Unreal's mesh reduction welds or drops leaves at random, so crowns get thin and flicker when the level changes. `leaf_lod.py` takes whole leaves away, spread evenly, and enlarges the ones that stay until the plant covers as much of the picture as before. Trunk and branches are simplified on their own; a branch keeps its old shape where the simplified one would turn inside out.

    from leaf_lod import load, reduce
    a = load("Batch_007/meshes/ORRA-0162_MatureBroadOak.fbx")
    b = reduce(a, leaf=lambda slot: "Foliage" in slot, keep=.35, solid=.35)

`Batch_081` and `Batch_083` were made with it. Their `calibrate.py` finds the growth of the leaves by drawing both levels at the size they have on the screen, `compare.py` measures the result. Needs Blender's Python (`bpy`) and numpy.
