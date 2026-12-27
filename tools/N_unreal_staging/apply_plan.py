"""Tool N, part 2: carry out a plan from make_plan.py INSIDE the Unreal Editor (Python Editor Script Plugin). Dry run unless APPLY is switched on.

STATUS: never run in Unreal. The build environment has no editor; only the logic was tested, against a stand-in `unreal` module (test_plan.py). Class and property names come from memory of the
documented editor API and may need a change in 5.9. Use an empty sandbox project first. Do not run it on the live project without the map integrator's permission.

    In the editor's Python console:   import sys; sys.argv = ["apply_plan.py", "D:/staging/plan.json"]; exec(open("D:/staging/apply_plan.py").read())
    Really import:                    sys.argv = ["apply_plan.py", "D:/staging/plan.json", "--apply", "--project", "<name of the sandbox project>"]

What it never does: overwrite, move, rename or delete an asset; touch anything outside /Game/_Staging/; open or save a level; build the master materials (they must exist, see below).
"""
import hashlib, json, os, sys

STAGING = "/Game/_Staging/"


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""): h.update(c)
    return h.hexdigest()


def split(target): return target.rsplit("/", 1)


class Importer:
    def __init__(self, ue, plan, apply=False, project=None, masters=STAGING + "Orra/Masters", limit=None):
        self.ue, self.plan, self.apply, self.masters, self.limit = ue, plan, apply, masters.rstrip("/"), limit; self.log, self.made = [], []; self.count = dict(import_=0, skip_existing=0, blocked=0, failed=0, checked=0)
        targets = [q["target"] for k in ("textures", "materials", "meshes") for q in plan[k]] + [masters + "/"]
        bad = [t for t in targets if not t.startswith(STAGING) or ".." in t]
        if bad: raise RuntimeError("STOP: %d targets lie outside %s, first: %s" % (len(bad), STAGING, bad[0]))
        if plan.get("problems"): raise RuntimeError("STOP: the plan has %d problems, first: %s" % (len(plan["problems"]), plan["problems"][0]))
        if apply:
            name = ue.SystemLibrary.get_game_name()
            if not project or name != project: raise RuntimeError("STOP: this project is '%s', but --project says '%s'. Nothing was changed." % (name, project))

    def say(self, kind, target, text=""): self.log.append(dict(result=kind, target=target, text=text)); self.ue.log("%s  %s  %s" % (kind, target, text))
    def there(self, target): return self.ue.EditorAssetLibrary.does_asset_exist(target)

    def source_ok(self, q):
        if not os.path.isfile(q["source"]): self.count["blocked"] += 1; self.say("BLOCKED", q["target"], "source file is missing: " + q["source"]); return False
        if sha(q["source"]) != q["sha256"]: self.count["blocked"] += 1; self.say("BLOCKED", q["target"], "source file changed since the plan was written"); return False
        return True

    def task(self, q, options=None):
        """One import that must not replace anything."""
        if self.there(q["target"]): self.count["skip_existing"] += 1; self.say("SKIP", q["target"], "exists already, left as it is"); return None
        if not self.source_ok(q): return None
        if not self.apply: self.count["import_"] += 1; self.say("WOULD IMPORT", q["target"], os.path.basename(q["source"])); return None
        ue = self.ue; folder, name = split(q["target"]); t = ue.AssetImportTask(); t.set_editor_property("filename", q["source"]); t.set_editor_property("destination_path", folder); t.set_editor_property("destination_name", name)
        t.set_editor_property("automated", True); t.set_editor_property("replace_existing", False); t.set_editor_property("save", True)
        if options is not None: t.set_editor_property("options", options)
        ue.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t]); a = ue.EditorAssetLibrary.load_asset(q["target"]) if self.there(q["target"]) else None
        if a is None: self.count["failed"] += 1; self.say("FAILED", q["target"], "the import gave no asset with this name"); return None
        self.made.append(q["target"]); self.count["import_"] += 1; self.say("IMPORTED", q["target"]); return a

    def mesh_options(self):
        ue = self.ue; o = ue.FbxImportUI()
        for k, v in dict(import_mesh=True, import_as_skeletal=False, import_animations=False, import_materials=False, import_textures=False, automated_import_should_detect_type=False).items(): o.set_editor_property(k, v)
        o.set_editor_property("mesh_type_to_import", ue.FBXImportType.FBXIT_STATIC_MESH); d = o.get_editor_property("static_mesh_import_data")
        for k, v in dict(combine_meshes=False, auto_generate_collision=False, generate_lightmap_u_vs=False, build_nanite=False, import_uniform_scale=1.0, normal_import_method=ue.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS, vertex_color_import_option=ue.VertexColorImportOption.REPLACE).items(): d.set_editor_property(k, v)
        return o

    def cube(self):
        """The 1 m cube goes first. If it does not measure 100 x 100 x 100, nothing else is imported."""
        q = self.plan["reference_cube"]; a = self.task(q, self.mesh_options() if self.apply else None)
        if not self.apply: return True
        a = a or self.ue.EditorAssetLibrary.load_asset(q["target"]); s = self.size(a)[2] if a else None; ok = s is not None and all(abs(x - y) < .1 for x, y in zip(s, q["expect_size_cm"])); self.say("CHECK" if ok else "STOP", q["target"], "size %s" % (s,)); return ok

    def size(self, mesh): b = mesh.get_bounding_box(); lo, hi = [[getattr(p, k) for k in "xyz"] for p in (b.min, b.max)]; return lo, hi, [h - l for l, h in zip(lo, hi)]

    def textures(self):
        for q in self.plan["textures"]:
            a = self.task(q)
            if a is None: continue
            a.set_editor_property("srgb", q["srgb"]); a.set_editor_property("compression_settings", getattr(self.ue.TextureCompressionSettings, q["compression"])); self.save(q["target"])

    def save(self, target): self.ue.EditorAssetLibrary.save_asset(target)

    def materials(self):
        """Instances of the hand-made master materials. Parameter names expected on the masters: BC, N, ORM, H (textures), Tint (vector), TintOnlyPaint, MetallicFromORM, TileSize (scalars)."""
        ue = self.ue
        for q in self.plan["materials"]:
            parent = "%s/%s" % (self.masters, q["parent"])
            if self.there(q["target"]): self.count["skip_existing"] += 1; self.say("SKIP", q["target"], "exists already, left as it is"); continue
            if not self.there(parent): self.count["blocked"] += 1; self.say("BLOCKED", q["target"], "master material %s is missing: build it by hand first (UNREAL_IMPORT.md, 4)" % parent); continue
            if not self.apply: self.count["import_"] += 1; self.say("WOULD CREATE", q["target"], q["parent"]); continue
            folder, name = split(q["target"]); m = ue.AssetToolsHelpers.get_asset_tools().create_asset(name, folder, ue.MaterialInstanceConstant, ue.MaterialInstanceConstantFactoryNew()); E = ue.MaterialEditingLibrary
            if m is None: self.count["failed"] += 1; self.say("FAILED", q["target"], "could not be created"); continue
            E.set_material_instance_parent(m, ue.EditorAssetLibrary.load_asset(parent)); t = q.get("tint") or {}; rgb = t.get("multiply_linear_rgb", [1, 1, 1])
            for ch, path in q["textures"].items(): E.set_material_instance_texture_parameter_value(m, ch, ue.EditorAssetLibrary.load_asset(path))
            E.set_material_instance_vector_parameter_value(m, "Tint", ue.LinearColor(rgb[0], rgb[1], rgb[2], 1.0))
            for k, v in (("TintOnlyPaint", 1.0 if t.get("only_painted_area") else 0.0), ("MetallicFromORM", 1.0 if q["metallic_from_orm"] else 0.0), ("TileSize", q["tile_size_m"] or 1.0)): E.set_material_instance_scalar_parameter_value(m, k, v)
            E.update_material_instance(m); self.save(q["target"]); self.made.append(q["target"]); self.count["import_"] += 1; self.say("CREATED", q["target"], q["parent"])

    def meshes(self):
        ue = self.ue; o = self.mesh_options() if self.apply else None
        for q in self.plan["meshes"][:self.limit]:
            a = self.task(q, o)
            if a is None: continue
            wrong = [s for s in q["slots"] if a.get_material_index(s) < 0]
            for s in q["slots"]:
                i = a.get_material_index(s); t = q["materials"][s]
                if i >= 0 and self.there(t): a.set_material(i, ue.EditorAssetLibrary.load_asset(t))
            n = a.get_editor_property("nanite_settings"); n.set_editor_property("enabled", q["nanite"]); n.set_editor_property("preserve_area", q["nanite_preserve_area"]); a.set_editor_property("nanite_settings", n); self.save(q["target"])
            lo, hi, _ = self.size(a); off = max(abs(x - y) for x, y in zip(lo + hi, q["expect_min_cm"] + q["expect_max_cm"])); hulls = ue.get_editor_subsystem(ue.StaticMeshEditorSubsystem).get_convex_collision_count(a); self.count["checked"] += 1; P = []
            if off > .5: P.append("bounds differ by %.1f cm from the manifest" % off)
            if hulls != q["hulls"]: P.append("%d collision hulls instead of %d" % (hulls, q["hulls"]))
            if wrong: P.append("slots not found: " + ", ".join(wrong))
            self.say("WRONG" if P else "CHECK", q["target"], "; ".join(P) or "bounds, hulls and slots are right")

    def run(self):
        self.say("APPLY" if self.apply else "DRY RUN", self.plan["target_root"], "%(meshes)d meshes, %(textures)d textures, %(materials)d materials in the plan" % self.plan["counts"])
        if self.cube(): self.textures(); self.materials(); self.meshes()
        self.say("DONE", self.plan["target_root"], ", ".join("%s %d" % (k.strip("_"), v) for k, v in self.count.items())); return dict(applied=self.apply, counts=self.count, created=self.made, log=self.log)


def main(argv):
    import unreal                                     # exists only inside the editor
    if len(argv) < 2: raise RuntimeError("STOP: give the path of plan.json")
    opt = lambda k: argv[argv.index(k) + 1] if k in argv and argv.index(k) + 1 < len(argv) else None; plan = json.load(open(argv[1], encoding="utf-8")); n = opt("--limit")
    r = Importer(unreal, plan, "--apply" in argv, opt("--project"), opt("--masters") or STAGING + "Orra/Masters", int(n) if n else None).run(); out = os.path.splitext(argv[1])[0] + ("_applied.json" if r["applied"] else "_dryrun.json"); json.dump(r, open(out, "w", encoding="utf-8"), indent=1); unreal.log("report: " + out)


if __name__ == "__main__": main(sys.argv)
