# Tool O: LOD and performance audit

What do the delivered pieces cost, and what should Unreal do with them? The script reads manifests, checksum lists and the headers of the textures. It changes nothing.

```
python tools/O_lod_audit/lod_audit.py                       all batches, report in tools/O_lod_audit/report/
python tools/O_lod_audit/lod_audit.py Batch_005 --out some/folder --height 1440
python tools/O_lod_audit/benchmark_scene.py                 writes the list of the test street again
python -m unittest tools/O_lod_audit/test_lod_audit.py      7 tests with made-up batches
```

Only Python 3 is needed.

| File | What is in it |
|---|---|
| `report/summary.md` | Start here: totals, categories, heaviest pieces, how the distances are worked out |
| `report/assets.csv` | One row per mesh: triangles, slots, hulls, advice for Nanite, distances for reduced meshes, distance at which it may vanish |
| `report/textures.csv` | One row per different texture: size, video memory, number of batches that carry a copy |
| `benchmark_scene.csv`, `benchmark_cameras.csv` | A test street of 80 m in five stages and five fixed views |
| `UNREAL_PROFILING.md` | What to measure in Unreal, in which order, and a table to fill in |

**These are numbers from files, not from a graphics card.** Whether the scene runs well on an RTX 5070 can only be measured in Unreal.

Limits: triangles in cards and in solid parts count the same. The distances assume triangles of equal size, so a piece with a few very fine parts can take a reduced mesh sooner, and a flat piece later. Overdraw of leaves, shadow cost and Lumen are not in these numbers.
