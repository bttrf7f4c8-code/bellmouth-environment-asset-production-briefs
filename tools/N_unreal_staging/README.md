# Tool N: Unreal staging helper

Brings delivered batches into a **staging folder** of an Unreal project. Dry run by default. It never overwrites, moves or deletes an asset and refuses every target outside `/Game/_Staging/`.

**Status: the Unreal half has never run in Unreal.** There is no editor in the build environment. The planner ran over all 64 batches published so far (3,754 meshes, 1,035 textures, 435 material instances, no
problems). The rules of the importer were tested against a stand-in for the `unreal` module (`python tools/N_unreal_staging/test_plan.py`, 14 tests). That shows that the logic is right, not that every
class and property name fits 5.9. Expect to correct names on the first run, and do that in an empty sandbox project.

## 1. Write the plan (outside Unreal, plain Python 3)
```
python tools/N_unreal_staging/make_plan.py Batch_044 Batch_063 --out plan.json
    --only ORRA-1881,ORRA-1882     only these assets
    --primaries                    without companions
    --root /Game/_Staging/Orra     target folder (must lie under /Game/_Staging/)
```
It reads the manifests and lists every texture, material instance and mesh with source, SHA-256, target and settings. Shared textures and materials appear once, in `Shared/`. The same name with other
content is kept apart and reported. Meshes that did not pass validation are reported as problems, and `apply_plan.py` refuses a plan with problems.

## 2. Build the master materials by hand
In `/Game/_Staging/Orra/Masters/`: `M_BM_Master`, `M_BM_Foliage_Master`, `M_BM_Masked_Master`, `M_BM_Glass_Master`, `M_BM_Water_Master`, `M_BM_Glow_Master`, as described in `shared/UNREAL_IMPORT.md` (4 to 4d).
Parameters the instances set: textures `BC`, `N`, `ORM` and `H`, vector `Tint`, scalars `TintOnlyPaint`, `MetallicFromORM` and `TileSize`. If a master is missing, its instances are skipped and listed.

## 3. Dry run, then import (in the editor's Python console)
```
import sys; sys.argv = ["apply_plan.py", "D:/staging/plan.json"]; exec(open("D:/staging/apply_plan.py").read())
```
This only lists what would happen (log and `plan_dryrun.json`). For the real import add `"--apply", "--project", "<name of the open project>"`. The name must match, so that the script cannot run in the
wrong project by accident. `"--limit", "5"` imports only the first five meshes: a good first try.

The 1 m cube goes first. If it does not measure 100 x 100 x 100 cm, the script stops there. After every mesh it compares bounds, number of collision hulls and slot names with the manifest and writes
`CHECK` or `WRONG` into the report.

## To undo
The report lists every asset it made under `created`. Delete those by hand; the script has no delete function on purpose.

**Do not run it on the live Orra project without the map integrator's permission.**
