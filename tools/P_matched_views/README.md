# Tool P: matched pictures before and after a change

Same camera, same size, same file name, and a record beside each picture that says where it comes from. Two folders of such pictures become comparison sheets with numbers.

    python tools/P_matched_views/matched_views.py cameras <layout.json or cameras.csv> --map bellmouth_test --out cameras.json
    python tools/P_matched_views/matched_views.py plan cameras.json --size 2560x1440 --state before --out shots/
        … take the pictures (below) …
    python tools/P_matched_views/matched_views.py check shots/before
        … change something, plan and take "after" …
    python tools/P_matched_views/matched_views.py compare shots/before shots/after --out result/

Python 3 with numpy and Pillow. `python tools/P_matched_views/test_matched_views.py` runs the tests.

![example](examples/river_quarter/result/river_quarter__street__1280x720__compare.png)

The example shows the river quarter of tool D with all four kinds of view: street, close, middle and skyline (`examples/river_quarter/views.json`). "Before" is the same layout without trees, fences, yard goods, lamps, benches and water points. Both sets are **Blender pictures** and say so on the sheet; no speed was measured. The dates on the sheet are real: the "before" set was rendered half an hour later than the "after" set. It was made with

    python tools/P_matched_views/blender_shots.py tools/D_settlement_planner/examples/river_quarter --views tools/P_matched_views/examples/river_quarter/views.json --state after --out shots
    python tools/P_matched_views/blender_shots.py tools/D_settlement_planner/examples/river_quarter --views tools/P_matched_views/examples/river_quarter/views.json --state before --without tree,yard,light,park,fence,"water point" --out shots
    python tools/P_matched_views/matched_views.py compare shots/before shots/after --out shots/result

## What is promised and what is not

* No picture is made up: the tool only names, checks and compares pictures that exist. A Blender preview carries that word on the sheet and can never receive a frame time.
* Without a measurement the sheet says "speed not measured". Two measurements from different computers, engines or settings are marked "not comparable".
* A picture is refused if the camera, the size, the map or the origin differs between the two folders.
* The numbers (share of changed pixels, brightness, contrast, saturation, warm minus cool) describe the pictures. They do not say which one is better; look at the sheet.
* **The Unreal half (`unreal_capture.py`) was written from the documentation and has never run in Unreal.** Its checks before the start are tested, the capture itself is not.
* No film is made from still pictures. Silent footage makes sense only when it is captured in the running engine: use the engine's own Movie Render Queue with the same cameras and keep the record of the first frame.

## Which cameras

Every list should have all four kinds; `plan` says which one is missing.

| Kind | Where to stand |
|---|---|
| `street` | eyes 1.6 to 1.8 m above the ground, field of view 80 to 95, something of known size in the picture |
| `close` | 0.5 to 2 m from a surface, light from the side |
| `middle` | 15 to 60 m away, one building or bridge whole in the picture |
| `skyline` | 150 m or more, horizon in the picture |

**The cameras for Bellmouth itself have to be set by somebody who has the map open**: I do not have its coordinates. In the editor go to the spot and call `unreal_capture.where("market_corner", "street")`; it prints the finished line for `cameras.json`.
Lists that exist already: every example of tools B, D, F, G, H and I has its cameras in `layout.json` (use `cameras`), and tool O has five in `benchmark_cameras.csv`.

## File names and records

`<map>__<camera>__<width>x<height>.png`, with a `.json` of the same name. Folders are called `before`, `after` or any other state.

| Field | Meaning |
|---|---|
| `map`, `state`, `size`, `camera` | camera with position in Unreal centimetres, yaw, pitch, field of view |
| `origin` | `unreal_editor`, `unreal_game` or `blender` |
| `taken_utc`, `engine`, `graphics_card`, `settings`, `build_note` | filled in when the picture is taken |
| `benchmark` | median, 95 %, 99 % and worst frame time from a profile, or empty |

Old records are never overwritten: `plan` stops if the file exists.

## Taking pictures in Unreal

Ask the person who owns the project first, and use a copy of the level while the script is untested. It only moves the editor camera and writes pictures and records into your folder; it does not save anything in the project.

1. Editor Python plugin on. `import sys; sys.path.append(r"…/tools/P_matched_views"); import unreal_capture as c`
2. `c.run(r"…/shots/before/worklist.json")` shows what it would do. It stops if the open level has another name than the list or if a picture exists.
3. `c.run(r"…/worklist.json", really=True, graphics_card="…", settings="Epic, 100 %", note="before new cobbles")`
4. The field of view of the editor window has to be set by hand to the value in the list.

## Frame times

The editor window is not a measurement. Use a packaged build, stand at the camera, wait ten seconds and record a CSV profile (`csvprofile start`, `csvprofile stop`). Then

    python tools/P_matched_views/matched_views.py bench <profile>.csv --shot shots/before/<picture>.json

It reads the columns FrameTime, GPUTime, GameThreadTime and RenderThreadTime, leaves out the first 60 frames and refuses fewer than 120. For the full procedure see `tools/O_lod_audit/UNREAL_PROFILING.md`.
