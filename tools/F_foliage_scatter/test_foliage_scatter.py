"""python tools/F_foliage_scatter/test_foliage_scatter.py   (plain Python 3, about one minute)"""
import copy, csv, json, math, os, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import foliage_scatter as F
G, O = F.G, F.O; P, S = O.Pieces(), F.species()
def spec(n):
    with open(os.path.join(HERE, "specs", n + ".json"), encoding="utf-8") as f: return json.load(f)
def make(d): return F.Site(d, P, S, os.path.join(HERE, "specs")).build()
FLAT = dict(name="flat", seed=3, boundary=[[0, 0], [30, 0], [30, 30], [0, 30]], biomes=[dict(biome="meadow")])


class Rules(unittest.TestCase):
    def test_every_species_exists_and_makes_sense(s):
        main = {p.number for p in P.values() if p.role == "primary"}
        for n, q in S.items(): s.assertIn(int(n), main); s.assertIn(q["layer"], F.LAYERS); s.assertLess(q["light"][0], q["light"][1]); s.assertLess(q["wet"][0], q["wet"][1]); s.assertTrue(set(q["biomes"]) <= set("chwmr")); s.assertIn(q["turn"], ("free", "sun", "wind", "water")); s.assertGreater(q["r"], 0)
    def test_every_biome_has_every_layer(s):
        for b in "chwm":
            for l in F.LAYERS: s.assertTrue(l == "litter" and b in "cm" or any(b in q["biomes"] and q["layer"] == l for q in S.values()), (b, l))


class Ground(unittest.TestCase):
    def test_normal_and_slope(s): g = G.Ground(dict(slope=[.5, 0])); s.assertAlmostEqual(g.slope(3, 3), math.degrees(math.atan(.5)), 3); s.assertLess(g.normal(0, 0)[0], 0)
    def test_lie_turns_the_up_axis_to_the_normal(s):
        g = G.Ground(dict(slope=[.3, -.2])); n = g.normal(1, 1)
        for yaw in (0, 40, 133, -90, 180):
            p, r = G.lie(n, yaw); up = O.turn(O.matrix(yaw, p, r), (0, 0, 1)); [s.assertAlmostEqual(a, b, 6) for a, b in zip(up, n)]
    def test_a_hill_throws_shade_away_from_the_sun(s):
        g = G.Ground(dict(hills=[dict(at=[0, 0], r=20, h=14)])); T = G.TO_SUN; s.assertFalse(g.sunny(-T[0] * 16, -T[1] * 16)); s.assertTrue(g.sunny(T[0] * 16, T[1] * 16))
    def test_noise_is_smooth_and_repeatable(s):
        a = [G.noise(i * .01, .3, 4) for i in range(400)]; s.assertLess(max(abs(x - y) for x, y in zip(a, a[1:])), .05); s.assertEqual(a[7], G.noise(.07, .3, 4)); s.assertGreater(max(a) - min(a), .3)


class Scatter(unittest.TestCase):
    @classmethod
    def setUpClass(c): c.made = {n: make(spec(n)) for n in ("wet_woodland", "windy_headland")}
    def test_examples_pass_every_check(s):
        for n, t in s.made.items(): L = t.layout(); s.assertTrue(all(c["ok"] for c in L.checks), (n, [c for c in L.checks if not c["ok"]]))
    def test_same_seed_same_plants(s):
        d = copy.deepcopy(FLAT); k = lambda t: [(i["n"], i["x"], i["y"], i["yaw"], i["scale"]) for i in t.items]; a = k(make(d)); s.assertEqual(a, k(make(d))); d["seed"] = 4; s.assertNotEqual(a, k(make(d)))
    def test_shade_plants_stay_out_of_the_sun(s):
        t = s.made["wet_woodland"]; n = 0
        for i in t.items:
            if i["n"] in ("184", "684", "1684", "1185"): s.assertLess(i["light"], .62); n += 1
            if i["n"] in ("183", "192", "2183"): s.assertGreater(i["light"], .4)
        s.assertGreater(n, 5)
    def test_reeds_stand_in_shallow_water_at_its_level(s):
        t = s.made["wet_woodland"]; R = [i for i in t.items if i["n"] in ("186", "686", "1686", "2186")]; s.assertGreater(len(R), 8)
        for i in R:
            if i["wet"] > 1: s.assertAlmostEqual(i["z"], -.75); s.assertLess(-.75 - t.G.z(i["x"], i["y"]), .8)
    def test_turning_rules(s):
        t = s.made["windy_headland"]; n = 0
        for i in t.items:
            r = S[i["n"]]["turn"]; a = {"sun": G.SUN_YAW, "wind": t.wind}.get(r)
            if a is not None: s.assertLess(abs(O.wrap(i["yaw"] - a)), 17.5); n += 1
        s.assertGreater(n, 20)
    def test_roads_buildings_and_exclusions_stay_free(s):
        d = copy.deepcopy(FLAT); d.update(roads=[dict(name="r", line=[[0, 15], [30, 15]], width=3)], exclusions=[dict(polygon=[[2, 2], [10, 2], [10, 10], [2, 10]])], buildings=[dict(polygon=[[18, 20], [26, 20], [26, 27], [18, 27]], height=6)]); t = make(d); s.assertGreater(len(t.items), 100)
        for i in t.items: p = i["x"], i["y"]; s.assertGreater(abs(p[1] - 15), 1.5); s.assertFalse(G.inside(p, d["exclusions"][0]["polygon"])); s.assertFalse(G.inside(p, d["buildings"][0]["polygon"]))
    def test_density(s):
        a, b = copy.deepcopy(FLAT), copy.deepcopy(FLAT); a["density"] = dict(ground=.3); s.assertLess(len([i for i in make(a).items if i["layer"] == "ground"]), .6 * len([i for i in make(b).items if i["layer"] == "ground"]))
    def test_pattern_check_finds_a_grid(s):
        t = s.made["windy_headland"]; keep = t.items; one = dict(keep[0], n="181"); t.items = [dict(one, x=2. * (k % 12), y=2. * (k // 12)) for k in range(144)]; w = t.patterns()
        t.items = keep; s.assertGreater(w[0][0], 9)
    def test_plants_thin_out_with_distance(s):
        t = s.made["windy_headland"]
        with tempfile.TemporaryDirectory() as d: F.write(t, t.layout(), d); r = list(csv.DictReader(open(os.path.join(d, "instances.csv"), encoding="utf-8")))
        s.assertEqual(len(r), len(t.items)); n = [sum(F.seen(i, (x, 10, 2)) for i in t.items if i["layer"] == "ground") for x in (0, -30, -70)]; s.assertGreater(n[0], n[1]); s.assertGreater(n[1], n[2]); s.assertTrue(all(F.seen(i, (-400, 0, 0)) for i in t.items if i["layer"] == "tree"))
    def test_unknown_biome(s):
        with s.assertRaises(F.SpecError): F.Site(dict(FLAT, biomes=[dict(biome="lava")]), P, S)


if __name__ == "__main__": unittest.main(warnings="ignore")
