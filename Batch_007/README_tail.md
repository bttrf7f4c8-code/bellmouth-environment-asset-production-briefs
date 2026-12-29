## Known weak points

* No plant has been seen in Unreal. Nanite with thousands of loose leaves is the largest cost risk of the whole kit so far: test one oak, then a group of twenty.
* Ground cover pieces have 0.3k to 12k triangles. That is fine under Nanite, but too heavy without it. If Nanite foliage is off, build two extra LODs in Unreal.
* `ORRA-0162_MatureBroadOak` is the heaviest mesh. Place it as a landmark, not as a forest.
* Leaves are slightly larger than in nature, so fewer are needed. Close to the lowest branches this shows.
* The three barks have no height map. Close-ups rely on the normal map.
* No autumn, bare or snow versions. Those are later catalog variants.
* Wind values in the material recipe are a starting point from theory.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `0176_FallenLog`: the hollow and broken ends are closed between bark and wood; before, one could look behind the bark. Origin, size, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* Parts that hung free in the air now touch what carries them: the loose twigs of `0163_OakSapling`, `0195_SpinyShrub` and `0199_TwigScatter` start on a branch or lie on the ground (9 to 32 mm). Origin, module size, connection points, collision and material names are unchanged. With the moved parts the outside size changes a little: `0163_OakSapling` 6 mm less deep and 10 mm lower.
