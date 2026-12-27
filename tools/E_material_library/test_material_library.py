"""python -m unittest tools/E_material_library/test_material_library.py   (needs numpy and Pillow; no Blender, no Unreal)"""
import csv, glob, io, json, os, re, shutil, subprocess, sys, tempfile, unittest
import numpy as np
from PIL import Image
sys.dont_write_bytecode = True; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, HERE)
import material_graph as G
import material_library as L
import surface_state as W
import trim_sheets as T


def read(*p):
    with open(os.path.join(HERE, *p), encoding="utf-8") as f: return f.read()


def field(n, f, seed):
    """Height field that repeats in both directions."""
    y, x = np.meshgrid((np.arange(n) + .5) / n, (np.arange(n) + .5) / n, indexing="ij"); return sum(T.noise(x.astype(np.float32), y.astype(np.float32), f << o, f << o, seed + o) * .5 ** o for o in range(3))


def normal(H, k=20.): dx, dy = (np.roll(H, -1, 1) - np.roll(H, 1, 1)) * k, (np.roll(H, -1, 0) - np.roll(H, 1, 0)) * k; z = 1 / np.sqrt(dx ** 2 + dy ** 2 + 1); return ((np.stack([-dx * z, -dy * z, z], -1) * .5 + .5) * 255 + .5).astype(np.uint8)
def grey(v): return np.repeat((np.clip(v, 0, 1) * 255 + .5).astype(np.uint8)[..., None], 3, 2)


class Measurements(unittest.TestCase):
    """Do the checks find a fault that was put in on purpose, and stay quiet without one?"""
    H = field(256, 6, 5)

    def test_seam(self):
        a = grey(.5 + .4 * self.H); s = L.seam(a); self.assertTrue(all(v["ratio"] < L.LIMITS["seam"] and v["piece_ratio"] < L.LIMITS["seam_piece"] for v in s.values()), s)
        s = L.seam(a[:, :200]); self.assertGreater(s["left_right"]["ratio"], L.LIMITS["seam"]); self.assertLess(s["top_bottom"]["ratio"], L.LIMITS["seam"]); s = L.seam(a[:200]); self.assertGreater(s["top_bottom"]["ratio"], L.LIMITS["seam"]); self.assertLess(s["left_right"]["ratio"], L.LIMITS["seam"])

    def test_green_direction(self):
        n = normal(self.H); m = L.measure_N(n); self.assertEqual(m["green"], "directx"); self.assertLess(abs(m["length_mean"] - 1), .01); self.assertLess(max(map(abs, m["tilt_mean"])), .02); f = n.copy(); f[..., 1] = 255 - f[..., 1]; self.assertEqual(L.measure_N(f)["green"], "opengl")
        h = grey(.5 + .4 * self.H); self.assertGreater(min(L.height_agrees(n, h)), .8); self.assertLess(L.height_agrees(f, h)[1], -.8); self.assertGreater(min(L.height_agrees(n, h[::2, ::2])), .6)

    def test_broken_normal(self):
        n = normal(self.H); n[3:5] = 0; m = L.measure_N(n); self.assertLess(m["blue_min"], 0); self.assertGreater(m["blue_not_positive"], 0); t = normal(self.H); t[..., 0] = np.clip(t[..., 0].astype(int) + 20, 0, 255); self.assertGreater(L.measure_N(t)["tilt_mean"][0], L.LIMITS["tilt"])

    def test_baked_light(self):
        n = normal(self.H); v = n / 127.5 - 1; base = .45 + .05 * field(256, 11, 77); self.assertLess(L.measure_BC(grey(base), None, n)["light"]["r"], .1); lit = L.measure_BC(grey(base * (.6 + .6 * (v @ np.array((.6, -.5, .6))))), None, n)["light"]; self.assertGreater(lit["r"], L.LIMITS["light_r"] * 2); self.assertLess(abs(lit["direction_deg"] - 40), 25)      # light from the upper right

    def test_albedo_roughness_metal(self):
        a = np.full((64, 64, 3), 120, np.uint8); a[:16] = 10; a[16:32] = 250; m = L.measure_BC(a); self.assertAlmostEqual(m["too_dark"], .25, 3); self.assertAlmostEqual(m["too_bright"], .25, 3); o = np.full((64, 64, 3), 128, np.uint8); o[:32, :, 2] = 255; o[32:, :, 2] = 0; o[:8, :, 1] = 255
        r = L.measure_ORM(o); self.assertAlmostEqual(r["metal_high"], .5, 3); self.assertEqual(r["metal_between"], 0); self.assertAlmostEqual(r["rough_clipped"], .125, 3); self.assertAlmostEqual(L.measure_BC(a, o)["too_dark"], 0, 3)

    def test_srgb(self): v = np.arange(256); self.assertLess(np.abs(L.to_srgb(L.to_linear(v)) - v).max(), .05)


class MiniRepository(unittest.TestCase):
    """A made-up repository of two batches with known faults."""
    def setUp(self):
        self.d = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, self.d); H = field(256, 6, 5); g = grey(.5 + .3 * H); orm = np.stack([np.full((256, 256), 250), np.full((256, 256), 180) + (H * 20).astype(int), np.zeros((256, 256), int)], -1).astype(np.uint8); n = normal(H, 6.)
        def batch(name, mats, assets, files, **k):
            p = os.path.join(self.d, name); os.makedirs(os.path.join(p, "textures"))
            for f, a in files.items(): T.write_png(os.path.join(p, "textures", f), a)
            with open(os.path.join(p, "manifest.json"), "w", encoding="utf-8") as f: json.dump(dict(schema="orra-batch-manifest/1", batch=name, materials=mats, assets=assets, **k), f)
        m = lambda name, t=None, **k: dict(name="M_BM_" + name, kind="surface", tile_size_m=1.0, texture_px=256, textures={c: "textures/T_BM_%s_%s.png" % (t or name, c) for c in ("BC", "N", "ORM")}, notes="", **k); s = lambda t, **k: {"T_BM_%s_%s.png" % (t, c): k.get(c, v) for c, v in (("BC", g), ("N", n), ("ORM", orm))}; a = lambda n, *q: dict(name=n, files=dict(fbx="meshes/%s.fbx" % n), category="x", material_slots=["M_BM_" + x for x in q]); cut = np.clip(g + np.linspace(0, 60, 256)[None, :, None], 0, 255).astype(np.uint8)      # brighter towards the right: left and right no longer meet
        batch("Batch_901", [m("GoodStone"), m("CutBrick"), m("OldTimber_Red", "OldTimber", tint=dict(textures_of="M_BM_OldTimber", multiply_linear_rgb=[2., .5, .5], only_painted_area=False))], [a("P1", "GoodStone", "CutBrick"), a("P2", "GoodStone")], {**s("GoodStone"), **s("CutBrick", BC=cut), **s("OldTimber"), "T_BM_Nobody_BC.png": g}, two_sided=["M_BM_GoodStone"])
        batch("Batch_902", [m("GoodStone"), m("CutBrick"), m("LostIron")], [a("P3", "GoodStone")], {**s("GoodStone"), **s("CutBrick", BC=grey(.5 + .2 * H))})
        self.rows, self.res, self.warn = L.run(self.d, os.path.join(self.d, "out"), log=None); self.r = {r["name"][5:]: r for r in self.rows}; self.c = {r["name"][5:]: {c["check"]: c for c in r["checks"]} for r in self.res}

    def test_index(self):
        r = self.r["GoodStone"]; self.assertEqual((r["class"], r["assets"], r["batches"], r["source"], r["px_per_m"], r["blend"]), ("stone", 3, ["901", "902"], "Batch_901", 256.0, "opaque")); self.assertTrue(r["two_sided"]); self.assertEqual(r["textures"]["BC"]["file"], "Batch_901/textures/T_BM_GoodStone_BC.png"); self.assertEqual(r["textures"]["BC"]["copies"], 2); t = self.r["OldTimber_Red"]; self.assertEqual((t["texture_set"], t["tint"]["multiply_linear_rgb"], t["class"]), ("T_BM_OldTimber", [2., .5, .5], "wood"))

    def test_faults_are_found(self):
        self.assertEqual(self.c["GoodStone"]["seam"]["level"], "ok"); self.assertEqual(self.c["CutBrick"]["seam"]["level"], "wrong"); self.assertEqual(self.c["GoodStone"]["texel density"]["level"], "look"); w = "\n".join(self.warn); [self.assertIn(x, w) for x in ("CutBrick: BC has 2 different contents", "LostIron: file missing", "T_BM_Nobody_BC.png lies in textures/ of 901")]

    def test_output_and_second_run(self):
        o = os.path.join(self.d, "out"); names = ("materials.json", "materials.csv", "materials.md", "checks.json", "checks.md", "measurements.json"); a = {}
        for n in names:
            with open(os.path.join(o, n), "rb") as f: a[n] = f.read()
            self.assertNotIn(self.d.encode(), a[n], n)
        L.run(self.d, o, log=None)
        for n in names:
            with open(os.path.join(o, n), "rb") as f: self.assertEqual(f.read(), a[n], n)


class Library(unittest.TestCase):
    """The delivered index against the repository."""
    @classmethod
    def setUpClass(c): c.D = json.loads(read("library", "materials.json")); c.M = c.D["materials"]

    def test_complete(self):
        names = {}
        for f in glob.glob(os.path.join(ROOT, "Batch_*", "manifest.json")):
            with open(f, encoding="utf-8") as q: man = json.load(q)
            for x in man["materials"]: names.setdefault(x["name"], set()).add(man["batch"][-3:])
        have = {m["name"]: set(m["batches"]) for m in self.M}; gone = sorted(set(have) - set(names)); self.assertEqual(gone, []); new = sorted(set(names) - set(have))
        if new: self.skipTest("batches have new materials since the index was written, run material_library.py: " + ", ".join(new[:5]))

    def test_entries(self):
        for m in self.M:
            self.assertIn(m["class"], L.CLASSES); self.assertNotEqual(m["sub_class"], "not sorted", m["name"]); self.assertTrue(m["shader_class"] in W.CLASSES or m["class"] == "other", m["name"])
            for c, t in m["textures"].items(): self.assertTrue(os.path.isfile(os.path.join(ROOT, t["file"])), t["file"]); self.assertEqual(len(t["sha256"]), 64)
            if m["px_per_m"]: self.assertAlmostEqual(m["px_per_m"], m["resolution"][0] / m["tile_size_m"], 0)
            if "PaintedTimber_" in (m["texture_set"] or "") + "_" and m["texture_set"] == "T_BM_PaintedTimber": self.assertFalse(m["metallic_from_orm"]); self.assertIn("paint mask", m["channels"]["ORM"])

    def test_tables_agree(self):
        rows = list(csv.DictReader(io.StringIO(read("library", "materials.csv")))); self.assertEqual([r["name"] for r in rows], [m["name"] for m in self.M]); md = read("library", "materials.md"); [self.assertIn("| %s |" % m["name"][5:], md) for m in self.M]; self.assertEqual(len(json.loads(read("library", "checks.json"))["results"]), len(self.M))


class TrimSheets(unittest.TestCase):
    @classmethod
    def setUpClass(c):
        c.P, c.J = {}, {}
        for n in T.SHEETS:
            c.J[n] = json.loads(read("trims", n + ".json"))
            for s in ("BC", "N", "ORM"): c.P[n, s] = L.load(os.path.join(HERE, "trims", "textures", "T_BM_%s_%s.png" % (n, s)))

    def test_layout(self):
        for n, j in self.J.items():
            y = 0
            for b in j["bands"]: self.assertEqual(b["pixels"][0], y + T.GUT, b["name"]); y = b["pixels"][1] + T.GUT; self.assertAlmostEqual(b["height_m"], (b["pixels"][1] - b["pixels"][0]) / j["px_per_m"], 3); self.assertAlmostEqual(b["v_unreal"][0] + b["v_blender"][0], 1, 5); self.assertTrue(b["use"])
            self.assertEqual(y, T.PX); [self.assertEqual(self.P[n, s].shape, (T.PX, T.PX, 3)) for s in ("BC", "N", "ORM")]

    def test_every_band_repeats_along_u(self):
        for (n, s), a in self.P.items():
            for b in self.J[n]["bands"]: q = L.seam(a[slice(*b["pixels"])])["left_right"]; self.assertLess(q["ratio"], L.LIMITS["seam"], (n, s, b["name"], q))

    def test_maps_are_plausible(self):
        for n in T.SHEETS:
            bc, nm, orm = (self.P[n, s] for s in ("BC", "N", "ORM")); q, o, c = L.measure_N(nm), L.measure_ORM(orm), L.measure_BC(bc, orm, nm); self.assertAlmostEqual(q["length_mean"], 1, 2); self.assertGreater(q["blue_min"], .25); self.assertEqual(q["green"], "directx"); self.assertEqual(o["rough_clipped"], 0); self.assertGreater(o["ao"][1], .7); self.assertLess(c["light"]["r"], L.LIMITS["light_r"]); self.assertLess(c["too_dark"], .08); self.assertEqual(c["too_bright"], 0)
            if n != "TrimIronCopper": self.assertEqual(o["metal_mean"], 0)
            else: self.assertGreater(c["metal_mean_srgb"], 100); self.assertLess(o["metal_between"], .12)

    def test_same_bytes_again(self):
        """The narrowest band of each sheet, computed again, matches the delivered pictures."""
        for n in T.SHEETS:
            b = min(self.J[n]["bands"], key=lambda b: b["height_m"]); *im, lay = T.build(n, [b["name"]]); self.assertEqual(json.loads(json.dumps(lay)), self.J[n]); y0, y1 = b["pixels"]
            for s, a in zip(("BC", "N", "ORM"), im): d = np.abs(a[y0:y1].astype(int) - self.P[n, s][y0:y1]).max(); self.assertLessEqual(d, 1, (n, b["name"], s))

    def test_demonstration_pieces(self):
        man = json.loads(read("trims", "manifest.json")); self.assertEqual(len(man["assets"]), 3)
        for a, n in zip(man["assets"], T.SHEETS):
            self.assertEqual(a["status"], "validated", a["name"]); self.assertEqual(a["validation"]["failures"], []); self.assertEqual(set(a["bands_used"]), {b["name"] for b in self.J[n]["bands"]}); r = L.uv_ranges(os.path.join(HERE, "trims", a["files"]["fbx"])); self.assertEqual(sorted(r), sorted(a["material_slots"])); q = r["M_BM_" + n]; self.assertGreaterEqual(q[2], 0); self.assertLessEqual(q[3], 1); self.assertGreater(q[1] - q[0], 1)

    def test_staging_plan(self):
        """Tool N reads the folder like a batch, without a problem."""
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "plan.json"); r = subprocess.run([sys.executable, "-B", os.path.join(ROOT, "tools", "N_unreal_staging", "make_plan.py"), os.path.join(ROOT, "Batch_016"), os.path.join(HERE, "trims"), "--only", "ORRA-0461,TRIM-01,TRIM-02,TRIM-03", "--out", p], capture_output=True, text=True); self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            with open(p, encoding="utf-8") as f: j = json.load(f)
            self.assertEqual(j["problems"], []); self.assertEqual(j["warnings"], []); self.assertGreaterEqual(j["counts"]["meshes"], 4)


class Surface(unittest.TestCase):
    """Wetness and wear."""
    def pixel(self, n=4000, seed=1, **k):
        r = np.random.default_rng(seed); v = r.normal(size=(3, n)); v /= np.linalg.norm(v, axis=0); c = lambda lo, hi, m: tuple(r.uniform(lo, hi, (m, n))); I = dict(BC=c(.02, .7, 3), MossBC=c(.02, .2, 3), ORM=c(0, 1, 3), VC=c(0, 1, 4), N=tuple(v), P=c(-100, 250, 3), Z=r.uniform(-100, 300, n), Curv=r.uniform(0, 3, n), Streak=r.uniform(0, 1, n)); I.update({q: tuple(np.full(n, w) for w in x) if isinstance(x, tuple) else np.full(n, x) for q, x in k.items()}); return I

    def test_defaults_give_the_old_master(self):
        I = self.pixel(); r, g, b, a = I["VC"]; ao, ro, me = I["ORM"]; sat = lambda x: np.clip(x, 0, 1); C, R, M, _, _ = W.shade(I, W.params()); m = I["MossBC"]; lum = m[0] * .2126 + m[1] * .7152 + m[2] * .0722; moss = sat((g + lum * 1.6 - .42) * 3.2) * (g > .02)
        for i, (gr, we) in enumerate(((.42, .36), (.36, .36), (.29, .38))): c = I["BC"][i] * (a * .42 + .78); c = c + (c * gr - c) * sat(b * .55); c = c + (m[i] - c) * moss; c = c + (c * we - c) * sat(r * .62); np.testing.assert_allclose(C[i], c, atol=1e-9)
        q = ro + (.93 - ro) * moss; np.testing.assert_allclose(R, q + (.12 - q) * sat(r * .75), atol=1e-9); np.testing.assert_allclose(M, me * (1 - moss), atol=1e-9)

    def test_everything_stays_in_range(self):
        for s, c in enumerate(W.CLASSES): r = np.random.default_rng(s); p = W.params(c, **{n: float(r.uniform(a, b)) for n, k, d, a, b, u, t in W.INPUTS if not isinstance(d, tuple) and b == 1}, TideLevelZ=60.); C, R, M, f, m = W.shade(self.pixel(seed=s), p); self.assertTrue(all(np.all((q >= -1e-9) & (q <= 1 + 1e-9)) for q in (R, M, f, *m.values())), c); self.assertTrue(all(np.all((q >= 0) & (q < 1.5)) for q in C))

    def test_behaviour(self):
        base = dict(BC=(.4, .37, .3), ORM=(1., .8, 0.), VC=(0., 0., 0., .5), MossBC=(.05, .06, .02), Curv=0., P=(0., 0., 105.), Z=105.); at = lambda N, p, **k: W.shade(self.pixel(1, N=N, **{**base, **k}), p); up, side, down = (0., 0., 1.), (1., 0., 0.), (0., 0., -1.); st = lambda **k: W.params("stone", **k)
        dry, damp, wet = (at(up, st(RainWetness=x)) for x in (0., .5, 1.)); self.assertGreater(dry[0][0][0], damp[0][0][0]); self.assertGreater(damp[0][0][0], wet[0][0][0]); self.assertGreater(damp[1][0], .55); self.assertLess(wet[1][0], .35); self.assertLess(at(down, st(RainWetness=1.))[4]["Rain"][0], .03); self.assertEqual(at(up, st(RainWetness=1., RainExposure=0.))[1][0], dry[1][0])       # soaked stone shines, damp stone is only dark, undersides and indoors stay dry
        iron = lambda x: at(up, W.params("metal, painted", RainWetness=x)); self.assertLess(iron(.5)[1][0], .56); self.assertGreater(iron(1.)[0][0][0] / iron(0.)[0][0][0], .9)
        use = lambda N, **k: at(N, st(UseAmount=1., **{q: k.pop(q) for q in list(k) if q in W.DEFAULTS}), **k)[4]["Use"][0]; self.assertGreater(use(side), .95); self.assertLess(use(side, P=(0., 0., 10.)), .01); self.assertLess(use(side, VC=(0., 0., 1., .5)), .35); self.assertLess(use(side, ORM=(.3, .8, 0.)), .01); self.assertGreater(use(up, UseByFeet=1.), .95); self.assertLess(use(up, UseByFeet=1., P=(90., 0., 0.)), .01)      # hands at hand height, feet on the path, never in hollows
        tide = lambda z: at(side, st(TideExposed=1., TideLevelZ=50., TideBand=60.), Z=z)[4]["Tide"][0]; self.assertEqual((tide(20.), tide(120.)), (1., 0.)); self.assertTrue(0 < tide(80.) < 1); e = at(side, W.params("wood, painted", EdgeWear=1.), Curv=1 / 1.2); self.assertGreater(e[4]["Bare"][0], .9); self.assertEqual(at(side, W.params("wood, painted", EdgeWear=1.))[4]["Bare"][0], 0)

    def test_recipe_lines_are_the_tested_formulas(self):
        """The lines C to E of UNREAL_RECIPE.md are read, computed as they stand there and compared with surface_state.py."""
        t = read("UNREAL_RECIPE.md"); code = [x.split("//")[0].strip() for b in re.findall(r"```\n(.*?)```", t, re.S) if "Hollow" in b or "Film" in b for x in b.strip().split("\n")]; self.assertEqual(len(code), 6 + 11 + 9); n = 500; p = W.params("stone", UseAmount=.8, UseByFeet=.4, EdgeWear=.9, SunBleach=.6, DripAmount=.7, RainWetness=.6, TideExposed=1., TideLevelZ=40., Tint=(.6, .9, 1.2), TintOnlyPaint=.5, MetallicFromORM=.8, WornMetallic=.3, GrimeAmount=.4, MossAmount=.7, Wetness=.8); I = self.pixel(n, 9)
        class V(dict): __getattr__ = dict.__getitem__
        v3 = lambda q: np.stack(np.broadcast_arrays(*q)); col = lambda q: v3(q); N, P_, O, VC = v3(I["N"]), I["P"], I["ORM"], I["VC"]; env = {k: (np.array(x)[:, None] if isinstance(x, tuple) else x) for k, x in p.items()}
        env.update(ORM=V(r=O[0], g=O[1], b=O[2]), VC=V(r=VC[0], g=VC[1], b=VC[2], a=VC[3]), P=V(x=P_[0], y=P_[1], z=P_[2]), WorldPos=V(z=I["Z"]), Up=I["N"][2], VertexNormalWS=N, BC=V(rgb=col(I["BC"])), MossBC=V(rgb=col(I["MossBC"])), saturate=lambda x: np.clip(x, 0, 1), lerp=lambda a, b, t: a + (b - a) * t, exp=np.exp, abs=np.abs, max=np.maximum, smoothstep=lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1)), dot=lambda a, b: (a * b).sum(0), luminance=lambda c: np.tensordot((.2126, .7152, .0722), c["rgb"] if isinstance(c, dict) else c, 1), vec=lambda *a: np.array(a)[:, None])
        for x in code:
            x = re.sub(r"^[DE]\d+\s+", "", x)
            for s in filter(None, (q.strip() for q in x.split(";"))):
                k, e = (q.strip() for q in s.split("=", 1))
                if k in ("Curv", "Streak"): env[k] = I[k]; continue
                if k == "Normal": self.assertEqual(e, "FlattenNormal(N, Flatness = Film * 0.45)"); continue
                e = e.replace("^2", "**2"); e = re.sub(r"\(([^()?]+) \? 1 : 0\)", r"((\1) * 1.)", e); e = re.sub(r"(?<![\w])\((\d[\d.]*, \d[\d.]*, \d[\d.]*)\)", r"vec(\1)", e); env[k] = eval(e, {"__builtins__": {}}, env)
        C, R, M, f, m = W.shade(I, p); [np.testing.assert_allclose(env[k], m[k], atol=1e-9, err_msg=k) for k in ("Use", "Edge", "Bare", "Sun", "Drip", "Moss", "Rain", "Tide", "Wet", "Soak", "Film")]; np.testing.assert_allclose(env["C"], np.stack(C), atol=1e-9); np.testing.assert_allclose(env["R"], R, atol=1e-9); np.testing.assert_allclose(env["M"], M, atol=1e-9)


class Documents(unittest.TestCase):
    def test_generated_files_are_current(self):
        self.assertEqual(json.loads(read("shader_inputs.json")), json.loads(json.dumps(W.inputs_json()))); self.assertEqual(read("SHADER_INPUTS.md"), W.inputs_md())
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "g.svg"); G.main(p)
            with open(p, encoding="utf-8") as f: self.assertEqual(f.read(), read("material_graph.svg"))

    def test_every_input_is_explained(self):
        t, g = read("UNREAL_RECIPE.md"), read("material_graph.svg"); [self.assertIn(i[0], t) for i in W.INPUTS]; [self.assertIn(i[0], g) for i in W.INPUTS if i[0] != "TileSize"]

    def test_nothing_private_in_the_files(self):
        for d, _, fs in os.walk(HERE):
            self.assertFalse(d.endswith("__pycache__"), d)
            for f in fs:
                if f.endswith((".py", ".md", ".json", ".csv", ".svg", ".fbx")):
                    with open(os.path.join(d, f), "rb") as q: b = q.read()
                    for w in (b"/ho" + b"me/", b"/tm" + b"p/", b"/ro" + b"ot/", b"C:\\" + b"Users"): self.assertNotIn(w, b, f)

    def test_size(self): self.assertLess(sum(os.path.getsize(os.path.join(d, f)) for d, _, fs in os.walk(HERE) for f in fs), 40e6)


if __name__ == "__main__": unittest.main()
