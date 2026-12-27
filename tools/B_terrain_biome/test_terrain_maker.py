"""python tools/B_terrain_biome/test_terrain_maker.py      (plain Python 3 with numpy, about a minute)"""
import copy, glob, json, math, os, shutil, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import numpy as np
import terrain_core as T
import terrain_maker as M
SMALL = dict(name="small", seed=4, site=dict(tiles=[2, 2], quads_per_tile=126, sample_m=1., z_scale=50),
             land=[dict(plane=dict(z=8, slope=[.01, .05])), dict(noise=dict(h=10, size=90))], weather=dict(strength=.4),
             rivers=[dict(name="River", line=[[-140, -30], [-40, -44], [30, -20], [140, -36]], width=6, depth=1., bank=.3, meadow=2, **{"from": 2.5, "to": .8}),
                     dict(name="Side", line=[[20, 140], [10, 60], [6, 0], [2, -30]], width=2, depth=.5, bank=.35, into="River", **{"from": 9.})],
             flats=[dict(name="Yard", polygon=[[-90, 20], [-40, 20], [-40, 60], [-90, 60]], blend=14, max_slope_deg=4)],
             terraces=[dict(name="Fields", polygon=[[45, 10], [115, 10], [115, 110], [45, 110]], z=9., rise=.95, steps=4, blend=6, wall_top=.88, crops=[dict(polygon=[[50, 15], [110, 15], [110, 100], [50, 100]], kinds=[dict(piece="0207_LeafyVegetableRow", row=1.2)])])],
             roads=[dict(name="Road", width=3, grade=.12, line=[[-126, 90], [-65, 70], [-65, 40]]), dict(name="Path", width=1.6, grade=.2, **{"from": [-64, 62], "to": [-10, 126]})],
             biomes=[dict(biome="river", near_river=6), dict(biome="woodland", polygon=[[-126, -126], [126, -126], [126, -70], [-126, -70]]), dict(biome="meadow")],
             requirements=dict(extent_m=[252, 252], steps_allowed=[dict(why="terrace walls", polygon=[[38, 3], [122, 3], [122, 117], [38, 117]])]))
DIR = tempfile.mkdtemp(); OUT = os.path.join(DIR, "small"); LAND = M.Terrain(copy.deepcopy(SMALL)); DATA = LAND.build(OUT)


def height(folder):
    with open(os.path.join(folder, "terrain.json"), encoding="utf-8") as f: D = json.load(f)
    H = T.read_png(os.path.join(folder, D["height"]["file"])); return D, H, (H[::-1].astype(float) - 32768) * D["unreal"]["landscape_scale"][2] / 12800


def checks(folder):
    C = {}; M.verify(folder, lambda n, ok, t="": C.__setitem__(n, bool(ok))); return C


class Files(unittest.TestCase):
    def test_png_without_loss(s):
        r = np.random.default_rng(1)
        for A in (r.integers(0, 65536, (37, 53)).astype(np.uint16), r.integers(0, 256, (29, 41)).astype(np.uint8)): p = os.path.join(DIR, "a.png"); T.png(p, A); s.assertTrue((T.read_png(p) == A).all())

    def test_all_checks_pass(s): s.assertEqual([c for c in DATA["checks"] if not c["ok"]], [])

    def test_height_picture_is_the_land(s):
        D, H, Z = height(OUT); s.assertEqual(H.dtype, np.uint16); s.assertLessEqual(np.abs(Z - LAND.Z).max(), 50 / 12800 / 2 + 1e-9)

    def test_tiles_share_their_borders(s):
        D, H, _ = height(OUT); A = {(int(f["file"].split("_x")[1].split("_")[0]), int(f["file"].split("_y")[-1].split(".")[0])): T.read_png(os.path.join(OUT, f["file"])) for f in D["tiles"]["files"]}; n = D["tiles"]["samples"]
        s.assertEqual(len(A), 4)
        for (x, y), a in A.items():
            s.assertEqual(a.shape, (127, 127)); s.assertTrue((a == H[y * (n - 1):y * (n - 1) + n, x * (n - 1):x * (n - 1) + n]).all())
            if (x + 1, y) in A: s.assertTrue((a[:, -1] == A[x + 1, y][:, 0]).all())
            if (x, y + 1) in A: s.assertTrue((a[-1] == A[x, y + 1][0]).all())

    def test_same_spec_same_files_other_seed_other_land(s):
        a, b = os.path.join(DIR, "again"), os.path.join(DIR, "other"); M.Terrain(copy.deepcopy(SMALL)).build(a); M.Terrain(dict(copy.deepcopy(SMALL), seed=5)).build(b); names = [os.path.relpath(f, OUT) for f in glob.glob(os.path.join(OUT, "**", "*"), recursive=True) if os.path.isfile(f)]; s.assertGreater(len(names), 20)
        for n in names:
            with open(os.path.join(OUT, n), "rb") as f, open(os.path.join(a, n), "rb") as g: s.assertEqual(f.read(), g.read(), n)
        s.assertGreater(np.abs(height(OUT)[2] - height(b)[2]).max(), 1.)

    def test_layers_add_up(s):
        D = height(OUT)[0]; S = sum(T.read_png(os.path.join(OUT, m["file"])).astype(int) for k, m in D["masks"].items() if k.startswith("layer_")); s.assertTrue((S == 255).all())


class Damage(unittest.TestCase):
    """The checks read the files only. Damaged files must be found."""
    def broken(s, change):
        d = os.path.join(DIR, "broken"); shutil.rmtree(d, ignore_errors=True); shutil.copytree(OUT, d); D = height(d)[0]; change(d, D); a, b = checks(OUT), checks(d); return [n for n in b if not b[n] and a.get(n)]

    def edit(s, d, f, g): p = os.path.join(d, f); A = T.read_png(p).copy(); g(A); T.png(p, A)

    def test_tile_border(s): s.assertTrue(s.broken(lambda d, D: s.edit(d, D["tiles"]["files"][0]["file"], lambda A: A.__setitem__((50, -1), A[50, -1] + 40))))

    def test_layer_weight(s): s.assertTrue(s.broken(lambda d, D: s.edit(d, D["masks"]["layer_grass"]["file"], lambda A: A.__setitem__((9, 9), A[9, 9] // 2))))

    def test_bump_on_the_road(s):
        def f(d, D): s.edit(d, D["height"]["file"], lambda A: A.__setitem__((slice(126 - 72, 126 - 64), slice(126 - 68, 126 - 62)), 40000))
        q = s.broken(f); s.assertTrue(any("slope along the road" in n for n in q), q)


class Land(unittest.TestCase):
    def test_side_stream_ends_at_the_level_of_the_river(s):
        with open(os.path.join(OUT, "water.json"), encoding="utf-8") as f: R = {r["name"]: r for r in json.load(f)["rivers"]}
        e = R["Side"]["points"][-1]; k = min(R["River"]["points"], key=lambda p: math.dist((p["x_m"], p["y_m"]), (e["x_m"], e["y_m"]))); s.assertLess(math.dist((k["x_m"], k["y_m"]), (e["x_m"], e["y_m"])), 6.5); s.assertLess(abs(k["level_m"] - e["level_m"]), .05)
        for r in R.values(): z = [p["level_m"] for p in r["points"]]; s.assertEqual(z, sorted(z, reverse=True))

    def test_road_slope(s):
        _, _, Z = height(OUT)
        with open(os.path.join(OUT, "routes.json"), encoding="utf-8") as f: R = json.load(f)["routes"]
        for r in R:
            P = [(p["x_m"], p["y_m"]) for p in r["points"]]; z = [Z[int(round(y + 126)), int(round(x + 126))] for x, y in P]; g = [abs(b - a) / math.dist(p, q) for a, b, p, q in zip(z, z[4:], P, P[4:])]; s.assertLess(max(g), r["greatest_grade"] + .03, r["name"])          # nearest samples, so a little tolerance

    def test_gentle(s):
        r = np.random.default_rng(3)
        for _ in range(40):
            t = np.arange(80.); z = np.cumsum(r.normal(0, .6, 80)); fix = {0: float(z[0]), 79: float(np.clip(z[79], z[0] - 7, z[0] + 7))}; y = T.gentle(z, t, .1, fix, r.random()); s.assertLess(np.abs(np.diff(y)).max(), .1 + 1e-9); s.assertAlmostEqual(y[0], fix[0]); s.assertAlmostEqual(y[79], fix[79])

    def test_terrace_walls_close(s):
        W = [i for i in LAND.L.items if i.group == "terrace wall"]; s.assertGreater(len(W), 20); E = [i.link("end")[0] for i in W]; near = [min(math.dist(i.link("start")[0], e) for e in E) for i in W]; near = [d for d in near if d < 1.]; s.assertGreater(len(near), len(W) // 2); s.assertLess(max(near), .005)

    def test_crops_stand_on_the_beds(s):
        C = [i for i in LAND.L.items if i.group == "crop"]; s.assertGreater(len(C), 20)
        for i in C: a, x, y = math.radians(i.yaw), *((p + q) / 2 for p, q in zip(i.piece.lo[:2], i.piece.hi[:2])); x, y = i.pos[0] + x * math.cos(a) - y * math.sin(a), i.pos[1] + x * math.sin(a) + y * math.cos(a); s.assertLess(abs(i.pos[2] - float(LAND.at(x, y))), .02); s.assertGreater(float(LAND.at(x, y, LAND.field)), .5)

    def test_nothing_grows_on_roads_or_in_yards(s):
        for i in LAND.L.items:
            if i.group in ("tree", "shrub", "log", "rock"):
                s.assertLess(float(LAND.at(i.pos[0], i.pos[1], LAND.keep)), .8, i.piece.name)
                if i.group in ("log", "rock"): s.assertGreater(min(float(LAND.at(*p[:2], v["dist"])) for p in i.foot() for v in LAND.roads), -.1, i.piece.name)

    def test_included_town_keeps_its_ground(s):
        f = os.path.join(M.ROOT, "tools", "D_settlement_planner", "examples", "river_quarter")
        q = dict(name="town", seed=1, site=dict(tiles=[2, 2], quads_per_tile=126, sample_m=1., z_scale=50), land=[dict(plane=dict(z=9, slope=[0, .02])), dict(noise=dict(h=8, size=80))], biomes=[dict(biome="meadow")], include=[dict(layout="tools/D_settlement_planner/examples/river_quarter/layout.json", at=[-60, -40, 5.], yaw=0, areas=[dict(polygon=[[-1, 11], [121, 11], [121, 93], [-1, 93]], heights=True, blend=20)])]); t = M.Terrain(q); t.build(os.path.join(DIR, "town"))
        with open(os.path.join(f, "ground.json"), encoding="utf-8") as h: g = json.load(h)
        for x, y in ((10, 30), (60, 48), (100, 70), (40, 88)): z = g["z"][int((y - g["y0"]) / g["step"])][int((x - g["x0"]) / g["step"])]; s.assertAlmostEqual(float(t.at(x - 60, y - 40)), 5 + z, delta=.05)
        with open(os.path.join(f, "layout.json"), encoding="utf-8") as h: s.assertEqual(sum(i.group.startswith("set ") for i in t.L.items), json.load(h)["placed"])


class Refuse(unittest.TestCase):
    def test_wrong_specs(s):
        for k, v in (("site", dict(tiles=[1, 1], quads_per_tile=100, sample_m=1.)), ("land", [dict(volcano=1)]), ("biomes", [dict(biome="desert")]), ("rivers", [dict(name="A", line=[[-90, 0], [90, 0]], width=4, into="B", **{"from": 3})])):
            with s.assertRaises(M.SpecError, msg=k): M.Terrain(dict(copy.deepcopy(SMALL), **{k: v})).build(os.path.join(DIR, "no"))

    def test_folder_of_an_unreal_project(s):
        d = os.path.join(DIR, "Game"); os.makedirs(d, exist_ok=True); open(os.path.join(d, "Any.umap"), "w").close(); p = os.path.join(DIR, "spec.json")
        with open(p, "w", encoding="utf-8") as f: json.dump(SMALL, f)
        old, err = sys.argv, sys.stderr; sys.stderr = open(os.devnull, "w")
        try:
            for o in (d, os.path.join(DIR, "Content", "Maps")):
                sys.argv = ["terrain_maker.py", p, "--out", o]
                with s.assertRaises(SystemExit) as e: M.main()
                s.assertNotEqual(e.exception.code, 0)
        finally: sys.stderr.close(); sys.argv, sys.stderr = old, err
        s.assertEqual(os.listdir(d), ["Any.umap"])


class Examples(unittest.TestCase):
    def test_five_sites(s):
        E = sorted(glob.glob(os.path.join(HERE, "examples", "*", "terrain.json"))); s.assertEqual(len(E), 5)
        for f in E: C = checks(os.path.dirname(f)); s.assertEqual([n for n in C if not C[n]], [], f)


if __name__ == "__main__":
    try: unittest.main()
    finally: shutil.rmtree(DIR, ignore_errors=True)
