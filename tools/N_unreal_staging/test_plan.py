"""Tests for tool N with a stand-in for the `unreal` module: python tools/N_unreal_staging/test_plan.py. They check the rules (dry run, no overwrite, target folder, changed files), not Unreal itself."""
import json, os, shutil, sys, tempfile, types

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import apply_plan, make_plan


class Obj:
    def __init__(self, **k): self.__dict__.update(k)
    def set_editor_property(self, k, v): self.__dict__[k] = v
    def get_editor_property(self, k): return self.__dict__.setdefault(k, Obj())


class Mesh(Obj):
    def get_bounding_box(self): return Obj(min=Obj(**dict(zip("xyz", self.lo))), max=Obj(**dict(zip("xyz", self.hi))))
    def get_material_index(self, s): return self.slots.index(s) if s in self.slots else -1
    def set_material(self, i, m): self.mats[i] = m


def fake(plan, game="Sandbox", existing=(), cube=100.0):
    ue = types.SimpleNamespace(); A = {t: Obj(name=t, old=True) for t in existing}; ue.assets = A; ue.lines = []; ue.log = ue.lines.append; info = {q["target"]: q for q in plan["meshes"]}
    ue.SystemLibrary = Obj(get_game_name=lambda: game); ue.EditorAssetLibrary = Obj(does_asset_exist=lambda t: t in A, load_asset=lambda t: A.get(t), save_asset=lambda t: True); ue.AssetImportTask = ue.FbxImportUI = Obj
    ue.FBXImportType = Obj(FBXIT_STATIC_MESH=0); ue.FBXNormalImportMethod = Obj(FBXNIM_IMPORT_NORMALS=1); ue.VertexColorImportOption = Obj(REPLACE=2); ue.TextureCompressionSettings = Obj(TC_DEFAULT=0, TC_NORMALMAP=1, TC_MASKS=2, TC_GRAYSCALE=3)

    def imp(tasks):
        for t in tasks:
            p = t.destination_path + "/" + t.destination_name; assert not t.replace_existing and p not in A, "would overwrite " + p; q = info.get(p)
            A[p] = Mesh(lo=q["expect_min_cm"], hi=q["expect_max_cm"], slots=q["slots"], mats={}, hulls=q["hulls"]) if q else Mesh(lo=[-cube / 2] * 2 + [0], hi=[cube / 2] * 2 + [cube], slots=[], mats={}) if "Cube" in p else Obj(name=p)
    def create(name, folder, cls, factory): p = folder + "/" + name; assert p not in A; A[p] = Obj(name=p, par={}); return A[p]
    ue.AssetToolsHelpers = Obj(get_asset_tools=lambda: Obj(import_asset_tasks=imp, create_asset=create)); ue.MaterialInstanceConstant = ue.MaterialInstanceConstantFactoryNew = Obj; ue.LinearColor = lambda *a: a; put = lambda m, k, v: m.par.__setitem__(k, v)
    ue.MaterialEditingLibrary = Obj(set_material_instance_parent=lambda m, p: put(m, "parent", p.name), set_material_instance_texture_parameter_value=put, set_material_instance_vector_parameter_value=put, set_material_instance_scalar_parameter_value=put, update_material_instance=lambda m: None)
    ue.StaticMeshEditorSubsystem = "S"; ue.get_editor_subsystem = lambda s: Obj(get_convex_collision_count=lambda m: m.hulls); return ue


def stops(f):
    try: f()
    except (RuntimeError, SystemExit) as e: return "STOP" in str(e)
    return False


def main():
    repo = os.path.abspath(os.path.join(HERE, "..", "..")); src = os.path.join(repo, "Batch_063"); T = tempfile.mkdtemp(); ok = []; I = apply_plan.Importer
    try:
        m = json.load(open(os.path.join(src, "manifest.json"), encoding="utf-8")); names = [a["name"] for a in m["assets"][:3]]; P = make_plan.build([src], "/Game/_Staging/Orra", names); M = {"/Game/_Staging/Orra/Masters/" + q["parent"] for q in P["materials"]}
        ok.append(("plan holds the three meshes, no problems", len(P["meshes"]) == 3 and not P["problems"]))
        ok.append(("every slot has a material", all(set(q["slots"]) == set(q["materials"]) for q in P["meshes"])))
        ok.append(("other target folders are refused by the planner", all(stops(lambda r=r: make_plan.build([src], r, names)) for r in ("/Game/Orra", "/Game/_Staging/../Maps", "/Game"))))
        ue = fake(P, existing=M); r = I(ue, P).run(); ok.append(("a dry run creates nothing", set(ue.assets) == M and r["counts"]["import_"] > 0 and not r["created"]))
        ok.append(("--apply without the right project name stops", stops(lambda: I(fake(P), P, True, None)) and stops(lambda: I(fake(P, game="Orra"), P, True, "Sandbox"))))
        ue = fake(P, existing=M); r = I(ue, P, True, "Sandbox").run(); ok.append(("an import creates every entry of the plan and finds sizes, hulls and slots right", len(r["created"]) == 1 + sum(P["counts"][k] for k in ("textures", "materials", "meshes")) and r["counts"]["checked"] == 3 and not [x for x in r["log"] if x["result"] in ("WRONG", "FAILED", "BLOCKED")]))
        mats = [ue.assets[q["target"]].par for q in P["materials"]]; ok.append(("material instances have a parent and a tint", all("parent" in p and "Tint" in p for p in mats)))
        n = len(ue.assets); r = I(ue, P, True, "Sandbox").run(); ok.append(("a second run changes nothing", len(ue.assets) == n and not r["created"]))
        t = P["meshes"][0]["target"]; ue = fake(P, existing=M | {t}); I(ue, P, True, "Sandbox").run(); ok.append(("an existing asset is left alone", ue.assets[t].__dict__.get("old") is True))
        ue = fake(P, existing=M, cube=1.0); r = I(ue, P, True, "Sandbox").run(); ok.append(("a cube of the wrong size stops the import", len(r["created"]) == 1 and any(x["result"] == "STOP" for x in r["log"])))
        ue = fake(P); r = I(ue, P, True, "Sandbox").run(); ok.append(("missing master materials are reported, not made up", r["counts"]["blocked"] == P["counts"]["materials"]))
        Q = json.loads(json.dumps(P)); f = os.path.join(T, "x.fbx"); shutil.copy(Q["meshes"][0]["source"], f); open(f, "ab").write(b"x"); Q["meshes"][0]["source"] = f; r = I(fake(Q, existing=M), Q).run(); ok.append(("a file changed after planning is blocked", r["counts"]["blocked"] == 1))
        Q = json.loads(json.dumps(P)); Q["meshes"][1]["target"] = "/Game/Maps/Bellmouth"; ok.append(("a plan edited to point elsewhere is refused", stops(lambda: I(fake(Q), Q))))
        W = make_plan.build([os.path.join(repo, "Batch_044")], "/Game/_Staging/Orra"); G = [q for q in W["materials"] if q["slot"].startswith("M_BM_PaintedTimber")]; ok.append(("painted timber is never metallic and its tints are masked", bool(G) and all(not q["metallic_from_orm"] for q in G) and any(q["tint"] and q["tint"]["only_painted_area"] for q in G)))
    finally: shutil.rmtree(T)
    [print("ok  " if v else "FAIL", k) for k, v in ok]; print("%d of %d passed" % (sum(v for _, v in ok), len(ok))); return 0 if all(v for _, v in ok) else 1


if __name__ == "__main__": sys.exit(main())
