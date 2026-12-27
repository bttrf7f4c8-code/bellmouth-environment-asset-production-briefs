# Measuring in Unreal: a list for the person who imports

Use a separate test project with an empty level. Do not do this in the live Bellmouth map.

## 1. Set up

1. Import the 20 meshes named in `benchmark_scene.csv` (from Batches 005, 006, 007, 009, 013, 014, 015, 018) as `shared/UNREAL_IMPORT.md` says. Put every texture name **once** into one shared folder: the batches carry copies of the same files.
2. Nanite on, as `report/assets.csv` says. Leaves and grass: `Preserve Area` on.
3. Place the rows of `benchmark_scene.csv`. `ue_x_cm`, `ue_y_cm`, `ue_z_cm` and `ue_yaw_deg` are ready for Unreal. Make instances of equal meshes (Hierarchical or Instanced Static Mesh), above all for grass, cobbles and crates.
4. One directional light, low and amber, the same angle as in Bellmouth; sky light; the post-process settings of the project. The sun does not move, so shadows of static pieces can be cached.
5. Make a cinematic camera for every row of `benchmark_cameras.csv`.

## 2. Measure

Packaged Development or Test build, not the editor window. Fixed resolution, screen percentage 100, frame limit and vertical sync off (`t.MaxFPS 0`, `r.VSync 0`). Let each view stand for ten seconds before you read a number.

| Command | Look at |
|---|---|
| `stat unit` | Frame, Game, Draw, GPU: which one is the largest? Work on that one. |
| `stat gpu` | Base pass, shadow depths, Lumen, translucency |
| `stat scenerendering` | Draw calls |
| `stat streaming`, `r.Streaming.PoolSize` | Is the texture pool over its limit? |
| `stat nanite`, view modes Nanite > Overdraw and Clusters | Leaves and overlapping cobbles |
| Unreal Insights, `profilegpu` | Only when a number above is bad |

Measure after each stage of the scene list. **The difference between two stages is the price of the later one.** That says more than one number for the whole street.

## 3. Write it down

| Stage | View | Resolution | Frame ms | GPU ms | Draw ms | Game ms | Draw calls | Texture pool used / limit | Driver, engine version, date |
|---|---|---|---|---|---|---|---|---|---|
| 1 street | 1 | | | | | | | | |
| 2 + houses | 1 | | | | | | | | |
| 3 + furniture | 1 | | | | | | | | |
| 4 + goods | 1, 3 | | | | | | | | |
| 5 + planting | 1, 4, 5 | | | | | | | | |

## 4. If it is too slow, in this order

1. Were the textures imported once, and at the sizes of the files? Copies per batch cost far more than any single mesh.
2. Are equal meshes instances? Are glass and water small and separate? (`report/assets.csv`, column `nanite`)
3. Shadows: turn them off for small goods, grass and anything inside a closed house.
4. Distances: use `vanish_m` as the first draw distance and shorten it while you look. Grass needs a fade.
5. Only then make meshes lighter, the heaviest of the view first. Leave the landmarks for last.

Send the filled table back. With it the next pieces can be made to a measured budget and not to a guess.
