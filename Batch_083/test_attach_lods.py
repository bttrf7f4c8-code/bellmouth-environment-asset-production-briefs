"""Tests attach_lods.py against a stand-in for Unreal's Python module. It shows that the logic is right, not that Unreal accepts the calls.   python test_attach_lods.py"""
import json, os, types
import attach_lods as X
HERE = os.path.dirname(os.path.abspath(__file__)); PLAN = json.load(open(f"{HERE}/lod_plan.json", encoding="utf-8")); ROOT = "/Game/_Staging/Orra"


def world(drop=(), twice=(), nanite=(), levels={}, lack=(), refuse=()):
    U = types.SimpleNamespace(); M = {}; U.log = lambda t: None; U.calls = []
    for q in PLAN["plants"]:
        for n in [q["asset"]] + [z["mesh"] for z in q["levels"]]:
            if n in drop: continue
            for f in ("Meshes", "Copy") if n in twice else ("Meshes",): M[f"{ROOT}/{f}/{n}"] = dict(name=n, lods=levels.get(n, 1), sizes=None, saved=False)
    class Mesh:
        def __init__(s, p): s.p = p
        def get_editor_property(s, k): return types.SimpleNamespace(get_editor_property=lambda e: M[s.p]["name"] in nanite)
    U.EditorAssetLibrary = types.SimpleNamespace(list_assets=lambda r, recursive, include_folder: [f"{p}.{v['name']}" for p, v in M.items()], load_asset=Mesh, save_asset=lambda p: M[p].update(saved=True))
    class Sub: pass
    s = Sub(); s.get_lod_count = lambda m: M[m.p]["lods"]
    def put(m, i, src, j, keep):
        U.calls.append((M[m.p]["name"], i, M[src.p]["name"], j, keep))
        if M[m.p]["name"] in refuse: return -1
        assert i == M[m.p]["lods"], "levels must be added in order"; M[m.p]["lods"] += 1; return i
    s.set_lod_from_static_mesh = put; s.set_lod_screen_sizes = lambda m, q: M[m.p].update(sizes=list(q)); [delattr(s, k) for k in lack]
    U.StaticMeshEditorSubsystem = Sub; U.get_editor_subsystem = lambda c: s; U.SystemLibrary = types.SimpleNamespace(get_game_name=lambda: "Sandbox"); return U, M


def stops(f):
    try: f()
    except RuntimeError as e: return str(e).startswith("STOP")
    return False


N = len(PLAN["plants"]); a, b = PLAN["plants"][0], PLAN["plants"][1]; T = []; t = lambda n, ok: (T.append(bool(ok)), print("ok  " if ok else "FAIL", n))
t("plan: every mesh of the plan is in this folder", all(os.path.exists(f"{HERE}/meshes/{z['mesh']}.fbx") for q in PLAN["plants"] for z in q["levels"]))
t("plan: screen sizes fall from level to level", all(1 > q["levels"][0]["screen_size"] > q["levels"][1]["screen_size"] > 0 for q in PLAN["plants"]))
U, M = world(); c, _ = X.run(U, PLAN, ROOT); t("dry run changes nothing", c["would"] == N and not U.calls and not any(v["saved"] for v in M.values()))
U, M = world(); c, _ = X.run(U, PLAN, ROOT, True, "Sandbox"); t("all plants get three levels", c["attached"] == N and all(M[f"{ROOT}/Meshes/{q['asset']}"]["lods"] == 3 for q in PLAN["plants"])); t("the light meshes themselves stay as they are", all(v["lods"] == 1 and not v["saved"] for v in M.values() if "_LOD" in v["name"])); t("slots of level 0 are kept", all(k[4] is True and k[3] == 0 for k in U.calls)); t("each level comes from its own mesh", all(k[2] == f"{k[0]}_LOD{k[1]}" for k in U.calls))
c, _ = X.run(U, PLAN, ROOT, True, "Sandbox"); t("a second run changes nothing", c["skipped"] == N and len(U.calls) == 2 * N)
U, M = world(drop=(a["levels"][1]["mesh"],), twice=(b["asset"],)); c, _ = X.run(U, PLAN, ROOT, True, "Sandbox"); t("missing and doubled meshes are reported and left alone", c["missing"] == 2 and c["attached"] == N - 2)
U, M = world(nanite=(a["asset"],), levels={b["asset"]: 4}); c, _ = X.run(U, PLAN, ROOT, True, "Sandbox"); t("Nanite meshes and meshes with levels are left alone", c["skipped"] == 2)
U, M = world(refuse=(a["asset"],)); c, _ = X.run(U, PLAN, ROOT, True, "Sandbox"); t("a refused level is reported and the mesh is not saved", c["failed"] == 1 and not M[f"{ROOT}/Meshes/{a['asset']}"]["saved"])
t("stops outside the staging folder", stops(lambda: X.run(world()[0], PLAN, "/Game/Maps"))); t("stops on a path with ..", stops(lambda: X.run(world()[0], PLAN, "/Game/_Staging/../Maps"))); t("stops in the wrong project", stops(lambda: X.run(world()[0], PLAN, ROOT, True, "Orra"))); t("stops without a project name", stops(lambda: X.run(world()[0], PLAN, ROOT, True))); t("stops when the engine lacks a function", stops(lambda: X.run(world(lack=("set_lod_screen_sizes",))[0], PLAN, ROOT)))
print("%d of %d passed" % (sum(T), len(T))); raise SystemExit(not all(T))
