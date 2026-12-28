"""Attach the lighter meshes of Batch_081 as LOD 1 and LOD 2 INSIDE the Unreal Editor (Python Editor Script Plugin). Dry run unless APPLY is switched on.

STATUS: never run in Unreal. The build environment has no editor; only the logic was tested, against a stand-in `unreal` module (test_attach_lods.py). The function names
(StaticMeshEditorSubsystem.set_lod_from_static_mesh, get_lod_count, set_lod_screen_sizes) come from memory of the documented editor API; the script looks whether they exist and stops before any change if one is missing.
Use an empty sandbox project first. Do not run it on the live project without the map integrator's permission.

Needed before: the plants of level 0 and the 82 meshes of this batch are imported under /Game/_Staging/ (tools/N_unreal_staging does that), each under its own name.

    import sys; sys.argv = ["attach_lods.py", "D:/staging/Batch_081/lod_plan.json", "/Game/_Staging/Orra"]; exec(open("D:/staging/Batch_081/attach_lods.py").read())
    really change:   add "--apply", "--project", "<name of the sandbox project>"

What it changes: only meshes under /Game/_Staging/, and there only those with one single level. A mesh that already has more levels, or runs with Nanite, is left as it is and reported. It deletes nothing."""
import json, sys

STAGING = "/Game/_Staging/"


def run(ue, plan, root, apply=False, project=None):
    log, count = [], dict(attached=0, would=0, skipped=0, missing=0, failed=0)
    def say(k, t, x=""): log.append((k, t, x)); ue.log("%s  %s  %s" % (k, t, x))
    root = root.rstrip("/") + "/"
    if not root.startswith(STAGING) or ".." in root: raise RuntimeError("STOP: %s lies outside %s" % (root, STAGING))
    if apply:
        name = ue.SystemLibrary.get_game_name()
        if not project or name != project: raise RuntimeError("STOP: this project is '%s', but --project says '%s'. Nothing was changed." % (name, project))
    sub = ue.get_editor_subsystem(ue.StaticMeshEditorSubsystem); need = ("set_lod_from_static_mesh", "get_lod_count", "set_lod_screen_sizes"); gone = [n for n in need if not hasattr(sub, n)]
    if gone: raise RuntimeError("STOP: this engine has no %s on StaticMeshEditorSubsystem. Attach the levels by hand (README, section 3). Nothing was changed." % ", ".join(gone))
    where = {}                                                                                      # asset name -> path, found once
    for p in ue.EditorAssetLibrary.list_assets(root, recursive=True, include_folder=False): where.setdefault(str(p).rsplit(".", 1)[-1], []).append(str(p).split(".")[0])
    for q in plan["plants"]:
        names = [q["asset"]] + [z["mesh"] for z in q["levels"]]; bad = [n for n in names if len(where.get(n, [])) != 1]
        if bad: count["missing"] += 1; say("MISSING", q["asset"], "not found, or found more than once: " + ", ".join(bad)); continue
        path = where[q["asset"]][0]; base = ue.EditorAssetLibrary.load_asset(path); k = sub.get_lod_count(base)
        if k != 1: count["skipped"] += 1; say("SKIP", q["asset"], "has %d levels already" % k); continue
        try: nanite = bool(base.get_editor_property("nanite_settings").get_editor_property("enabled"))
        except Exception: nanite = False
        if nanite: count["skipped"] += 1; say("SKIP", q["asset"], "Nanite is on: it needs no levels"); continue
        sizes = [1.] + [z["screen_size"] for z in q["levels"]]
        if not apply: count["would"] += 1; say("WOULD ATTACH", q["asset"], "2 levels, screen sizes %s" % sizes); continue
        ok = True
        for z in q["levels"]:
            r = sub.set_lod_from_static_mesh(base, z["level"], ue.EditorAssetLibrary.load_asset(where[z["mesh"]][0]), 0, True)          # last value: keep the material slots of level 0
            if r != z["level"]: ok = False; say("FAILED", q["asset"], "level %d gave %s" % (z["level"], r)); break
        if not ok: count["failed"] += 1; continue
        sub.set_lod_screen_sizes(base, sizes); ue.EditorAssetLibrary.save_asset(path); count["attached"] += 1; say("ATTACHED", q["asset"], "levels now %d" % sub.get_lod_count(base))
    say("DONE", root, " ".join("%s=%d" % x for x in count.items())); return count, log


if __name__ == "__main__":
    import unreal
    a = sys.argv[1:]; project = a[a.index("--project") + 1] if "--project" in a else None; run(unreal, json.load(open(a[0], encoding="utf-8")), a[1], "--apply" in a, project)
