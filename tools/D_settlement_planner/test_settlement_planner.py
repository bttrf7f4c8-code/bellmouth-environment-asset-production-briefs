"""python tools/D_settlement_planner/test_settlement_planner.py   (plain Python 3, about one minute)"""
import copy, csv, json, os, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import settlement_planner as D
STOCK = D.Stock()
def spec(n):
    with open(os.path.join(HERE, "specs", n + ".json"), encoding="utf-8") as f: return json.load(f)
def make(s): T = D.Town(s, STOCK).build(); return T, T.layout()
SMALL = dict(name="small", seed=5, boundary=[[0, 0], [60, 0], [60, 50], [0, 50]], streets=[dict(name="Lane", kind="lane", width=5, line=[[0, 25], [60, 25]])], districts=[dict(name="All", polygon=[[0, 0], [60, 0], [60, 50], [0, 50]], mix=dict(home=1, shop=1))])


class Geometry(unittest.TestCase):
    def test_gap(s):
        A = [(0, 0), (4, 0), (4, 4), (0, 4)]; s.assertAlmostEqual(D.gap(A, [(6, 0), (8, 0), (8, 4)]), 2); s.assertEqual(D.gap(A, [(1, 1), (2, 1), (2, 2)]), 0); s.assertEqual(D.gap(A, [(3, 3), (9, 3), (9, 9)]), 0)
    def test_gap_of_a_bent_outline(s):
        U = [(0, 0), (6, 0), (6, 6), (4, 6), (4, 2), (2, 2), (2, 6), (0, 6)]; s.assertAlmostEqual(D.gap(U, [(2.5, 4), (3.5, 4), (3.5, 5), (2.5, 5)]), .5)          # stands in the notch
    def test_frames_turn_the_front_to_the_street(s):
        T, _ = make(copy.deepcopy(SMALL))
        for p in T.plots:
            if "house" in p: q = p["house"]; a, b = q.p(0, 0), q.p(0, -1); s.assertLess(abs(b[1] - 25), abs(a[1] - 25))


class Plans(unittest.TestCase):
    @classmethod
    def setUpClass(c): c.made = {n: make(spec(n)) for n in ("river_quarter", "hill_hamlet")}
    def test_examples_pass_every_check(s):
        for n, (T, L) in s.made.items(): s.assertTrue(all(c["ok"] for c in L.checks), "%s: %s" % (n, [c for c in L.checks if not c["ok"]]))
    def test_same_seed_same_plan(s):
        T, L = make(spec("hill_hamlet")); key = lambda T: [(q.piece.name, round(q.x, 6), round(q.y, 6), round(q.yaw, 6)) for q in T.solids]; s.assertEqual(key(T), key(s.made["hill_hamlet"][0])); o = spec("hill_hamlet"); o["seed"] = 99; s.assertNotEqual(key(make(o)[0]), key(T))
    def test_plots_miss_everything_that_is_taken(s):
        for T, _ in s.made.values():
            for p in T.plots:
                for a in T.areas: s.assertGreater(D.gap(p["poly"], a["poly"]), 0, (p["id"], a["name"]))
                for w in T.water: s.assertGreaterEqual(D.gap(p["poly"], w["poly"]), 1.4)
                for g in [g for g in T.lanes if g["street"] != p["street"]]: s.assertGreater(D.gap(p["poly"], g["poly"]), 0, (p["id"], g["street"]))
    def test_player_land_stays_empty(s):
        for T, _ in s.made.values():
            a = next(a for a in T.areas if a["use"] == "player"); s.assertGreaterEqual(len(a["cells"]), 5)
            for q in T.solids:
                if D.gap(q.foot, a["poly"]) == 0: s.assertEqual((q.group, q.piece.number), ("player land", 498))
            for R in a["cells"]: s.assertTrue(all(D.inside(p, a["poly"]) for p in R))
    def test_hill_houses_stand_only_where_their_ground_fits(s):
        T, _ = s.made["hill_hamlet"]; n = 0
        for p in T.plots:
            if p["use"] != "hill": continue
            q = p["house"]; f, b = D.GROUND[q.piece.number]; x = (q.piece.lo[0] + q.piece.hi[0]) / 2; s.assertAlmostEqual(T.Z(*q.p(x, q.piece.lo[1] + .1)) - q.z, f, delta=.02); s.assertAlmostEqual(T.Z(*q.p(x, -.1)) - q.z, f, delta=.02); s.assertAlmostEqual(T.Z0(*q.p(x, q.piece.hi[1])) - q.z, b, delta=1.); n += 1
        s.assertGreater(n, 5)
    def test_nothing_that_needs_sun_stands_in_permanent_shade(s):
        for T, _ in s.made.values():
            for p in T.plots:
                if p.get("sun", 1) == 0:
                    for q in p["items"]: s.assertNotIn(q.piece.number, (201, 202, 701, 703, 707, 1201, 2701, 277, 1777), p["id"])
    def test_a_building_throws_shade_away_from_the_sun(s):
        T, _ = make(copy.deepcopy(SMALL)); q = next(p["house"] for p in T.plots if "house" in p); T.solids = [q]; c = D.centre(q.foot); r = max(q.piece.size[:2]); s.assertFalse(T.lit(c[0] - D.TO_SUN[0] * r, c[1] - D.TO_SUN[1] * r)); s.assertTrue(T.lit(c[0] + D.TO_SUN[0] * r, c[1] + D.TO_SUN[1] * r))
    def test_plot_on_an_existing_building_is_reported(s):
        T, _ = make(copy.deepcopy(SMALL)); p = T.plots[0]; T.areas.append(dict(name="old hall", use="existing", poly=p["poly"], civic=True)); L = T.layout(); s.assertFalse(next(c for c in L.checks if c["check"].startswith("plots stay off"))["ok"])
    def test_files(s):
        T, L = s.made["river_quarter"]
        with tempfile.TemporaryDirectory() as d:
            D.write(T, L, d)
            with open(os.path.join(d, "plots.csv"), encoding="utf-8") as f: r = list(csv.DictReader(f))
            s.assertEqual(len(r), len(T.plots)); p, q = T.plots[-1], r[-1]; x, y = q["ue_corners_cm"].split()[0].split("/"); s.assertAlmostEqual(float(x), p["poly"][0][0] * 100, places=0); s.assertAlmostEqual(float(y), -p["poly"][0][1] * 100, places=0)
            with open(os.path.join(d, "ground.json"), encoding="utf-8") as f: g = json.load(f)
            s.assertEqual((len(g["z"]), len(g["z"][0]), len(g["kind"]), len(g["kind"][0])), (g["ny"], g["nx"], g["ny"] - 1, g["nx"] - 1))


class Mistakes(unittest.TestCase):
    def test_unknown_use(s):
        o = copy.deepcopy(SMALL); o["districts"][0]["mix"] = dict(castle=1)
        with s.assertRaises(D.SpecError): D.Town(o, STOCK)
    def test_no_streets(s):
        o = copy.deepcopy(SMALL); o["streets"] = []
        with s.assertRaises(D.SpecError): D.Town(o, STOCK)
    def test_too_steep_ground_stays_empty(s):
        o = copy.deepcopy(SMALL); o["ground"] = dict(z=0, slope=[0, .6]); T, L = make(o); s.assertEqual([p for p in T.plots if "house" in p], []); s.assertFalse(all(c["ok"] for c in L.checks))


if __name__ == "__main__": unittest.main()
