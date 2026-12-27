"""python -m unittest tools/H_harbor_maker/test_harbor_maker.py      (plain Python; reads the manifests of the batches, needs no Blender)"""
import copy, csv, json, math, os, subprocess, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import harbor_maker as H
PIECES = H.O.Pieces(); NAMES = ("fishing_inlet", "cargo_quay", "ferry_town"); FILES = ("placements.csv", "layout.json", "plan.svg", "ground.json")


def text(*p):
    with open(os.path.join(*p), encoding="utf-8") as f: return f.read()
def spec(n): return json.loads(text(HERE, "specs", n + ".json"))
def small(**more): return dict(dict(name="small", seed=3, country=0, runs=[dict(name="west", yaw=-90, length=8), dict(name="quay", yaw=0, length=40), dict(name="bend", yaw=30, length=20)]), **more)
def make(d): return H.Harbour(copy.deepcopy(d), PIECES)
def files(d):
    with tempfile.TemporaryDirectory() as t: make(d).write(t); return {f: text(t, f) for f in FILES if os.path.exists(os.path.join(t, f))}


class Works(unittest.TestCase):
    def test_the_three_harbours(s):
        for n in NAMES:
            with s.subTest(n):
                h = make(spec(n)); names = [r[0] for r in h.reach]; s.assertTrue(all(c["ok"] for c in h.L.checks)); g = h.L.gaps(); s.assertLess(max(x["gap_mm"] for x in g), 10); s.assertTrue(all(x["facing"] for x in g)); s.assertTrue(h.ways and all(w["clear_width_m"] >= H.WALKWAY for w in h.ways))
                for w, t in h.named.items():
                    if t["kind"] in ("pier", "jetty", "gangway", "slip", "breakwater") or t["kind"] == "stair" and t["thing"].piece != "0587": s.assertTrue(any(r.startswith(w) for r in names), w + " is not on the walking list")
                for b in h.boats: s.assertTrue(b["takes_the_ground"] or b["under_keel_at_low_water_m"] >= H.KEEL)
    def test_the_three_differ(s):
        k = [{t["kind"] for t in make(spec(n)).named.values()} for n in NAMES]; s.assertIn("slip", k[0]); s.assertNotIn("slip", k[1]); s.assertIn("crane", k[1]); s.assertNotIn("crane", k[2]); s.assertEqual(sum(t["kind"] == "gangway" for t in make(spec("ferry_town")).named.values()), 2)
    def test_same_spec_same_files(s):
        for n in NAMES: s.assertEqual(files(spec(n)), files(spec(n)))
        a, b = spec("cargo_quay"), spec("cargo_quay"); b["seed"] += 1; s.assertNotEqual(files(a)["placements.csv"], files(b)["placements.csv"])
    def test_examples_are_up_to_date(s):
        for n in NAMES:
            f, d = files(spec(n)), os.path.join(HERE, "examples", n)
            for k in FILES: s.assertEqual(f[k], text(d, k), "%s/%s: make the example again" % (n, k))
            c = json.loads(text(d, "layout_check.json")); s.assertTrue(c["passed"]); s.assertEqual(c["pieces"], len(list(csv.DictReader(text(d, "placements.csv").splitlines())))); s.assertEqual(c["stand_in_each_other"], []); s.assertTrue(all(q["reached"] for q in c["walk"]["reach"]))
    def test_corners_close(s):
        h = make(small()); a, b, c = h.order; s.assertEqual([q["kind"] for q in h.corners], ["outer corner", "outer corner"]); x, y = h.corners[0]["at"]
        s.assertAlmostEqual(a.P(a.length)[1] - y, H.REBATE); s.assertAlmostEqual(b.P(0)[0] - x, H.REBATE)      # each wall stops short of the other's face
        for p, q in zip(b.P(b.length), c.P(0)): s.assertAlmostEqual(p, q)                                       # at a bend of 30 degrees the faces meet in one edge
        h = make(small(runs=[dict(name="a", yaw=0, length=20), dict(name="b", yaw=-90, length=20)])); a, b = h.order; at, back = a.local(b.P(0)); s.assertAlmostEqual(at, 20); s.assertAlmostEqual(back, 1)
    def test_rock_covers_the_end_of_a_wall(s):
        a, b = make(small(runs=[dict(name="rock", yaw=0, length=8, walls=["0621"]), dict(name="quay", yaw=90, length=16)])).order; at, back = a.local(b.P(0)); s.assertAlmostEqual(at, 7); s.assertAlmostEqual(back, .3)
        a, b = make(small(runs=[dict(name="quay", yaw=0, length=16), dict(name="rock", yaw=90, length=8, walls=["0621"])])).order; at, back = b.local(a.P(16)); s.assertAlmostEqual(at, 1); s.assertAlmostEqual(back, 0)
    def test_heights_are_never_moved(s):
        h = make(spec("ferry_town"))
        for it in h.L.items:
            if it.group == "quay wall" and it.piece.name[5:9] in ("0082", "1582", "2082"): s.assertIn(round(it.pos[2], 4), (0, -H.LAPPED))
            if it.group == "pontoon": s.assertAlmostEqual(it.pos[2], H.MEAN, 2)
            if it.piece.name[5:9] in ("0083", "0081", "0087", "1587", "1581"): s.assertAlmostEqual(it.pos[2], 0, 6)
    def test_unreal_columns(s):
        r = next(r for r in csv.DictReader(files(small())["placements.csv"].splitlines()) if r["group"] == "quay wall" and float(r["yaw_deg"]) == 30); s.assertAlmostEqual(float(r["ue_x_cm"]), float(r["x_m"]) * 100, 1); s.assertAlmostEqual(float(r["ue_y_cm"]), -float(r["y_m"]) * 100, 1); s.assertEqual(float(r["ue_yaw_deg"]), -30)
    def test_rail_stops_at_a_gangway(s):
        h = make(small(gangways=[dict(on="quay", at=20)], rails=[{"on": "quay", "from": 4, "to": 36}])); r = h.runs["quay"]
        for it in h.L.items:
            if it.piece.name[5:9] == "0097": at = r.local(it.pos)[0]; s.assertTrue(at + 2 <= 19.1 + 1e-6 or at >= 20.9 - 1e-6)
    def test_gangway_from_a_pier(s):
        h = make(small(piers=[dict(name="pier", on="quay", at=12, modules=4, rails=["left", "right", "sea"])], gangways=[{"name": "landing", "from": dict(pier="pier", module=4, side="left"), "pontoons": ["0088", "0088"]}])); c = h.named["landing"]["chain"]; s.assertAlmostEqual(c[0].pos[2], H.MEAN, 3); s.assertAlmostEqual(abs(c[0].yaw), 0, 6); s.assertLess(max(x["gap_mm"] for x in h.L.gaps()), 10); s.assertEqual(sum(i.piece.name[5:9] == "0097" for i in h.L.items), 8 + 6 + 2)
    def test_mole_has_a_closed_end(s):
        for sea, side in (("right", 1), ("left", -1)):
            h = make(small(breakwaters=[dict(name="mole", on="quay", at=20, segments=2, sea=sea, beacon=True)])); r = h.runs["quay"]; W = [i for i in h.L.items if i.note == "mole head" and i.piece.name[5:9] == "0082"]; s.assertEqual(len(W), 3)
            mid = sorted((round(side * (at - 20), 3), round(back, 3)) for at, back in (r.local(i.at((2, 0, 0))) for i in W)); s.assertEqual(mid, [(-1.24, -17.0), (.83, -19.07), (2.9, -17.0)])      # sea side, end, harbour side
            for i in W: x, y = (r.local(i.at((2, v, 0))) for v in (0, 1)); s.assertAlmostEqual(math.dist(x, (20 + side * .83, -17.)) - math.dist(y, (20 + side * .83, -17.)), 1, 3)                  # all faces look outwards
    def test_narrower_sweep_lets_the_crane_stand(s):
        d = small(cranes=[dict(on="quay", at=12)], frontage=[{"on": "quay", "from": 4, "back": 8, "row": ["0013"]}]); s.assertRaises(H.SpecError, make, d); d["cranes"][0]["sweep"] = [-90, 90]; make(d)


class Refused(unittest.TestCase):
    """Every harbour here cannot be built. The sentence has to name the reason."""
    CASES = (
        ("no runs", dict(runs=[]), "no quay"),
        ("length off the wall grid", dict(runs=[dict(name="quay", yaw=0, length=42)]), "end at 40 or 44 m"),
        ("corner too sharp", dict(runs=[dict(name="a", yaw=0, length=20), dict(name="b", yaw=120, length=20)]), "120 degrees"),
        ("two kinds of wall in a run", dict(runs=[dict(name="quay", yaw=0, length=40, walls=["0082", "1082"])]), "different faces"),
        ("not a wall", dict(runs=[dict(name="quay", yaw=0, length=40, walls=["0085"])]), "0085 is not a quay wall"),
        ("bank on a deep bed", dict(runs=[dict(name="quay", yaw=0, length=40, walls=["2582"])]), "give a shoal"),
        ("unknown word", dict(peirs=[]), "unknown word \"peirs\""),
        ("missing field", dict(piers=[dict(on="quay", modules=2)]), "\"at\" is missing"),
        ("unknown run", dict(piers=[dict(on="key", at=4, modules=2)]), "no run \"key\""),
        ("off the grid", dict(piers=[dict(on="quay", at=4.2, modules=2)]), "nearest place is 4"),
        ("past the end", dict(piers=[dict(on="quay", at=38, modules=2)]), "only 40.0 m long"),
        ("same edge twice", dict(piers=[dict(on="quay", at=8, modules=2)], stairs=[dict(on="quay", at=10)]), "same stretch"),
        ("slip in the middle of a wall", dict(slips=[dict(on="quay", at=10)]), "possible are 8 or 12 m"),
        ("slip too short", dict(slips=[dict(on="quay", at=8, inside=3, outside=1)]), "above low water"),
        ("slip in the air", dict(slips=[dict(on="quay", at=8, inside=2, outside=4)]), "above the sea bed"),
        ("stair on a leaning bank", dict(runs=[dict(name="quay", yaw=0, length=40, walls=["2582"])], shoals=[dict(points=[[-9, -20], [60, -20], [60, 5], [-9, 5]], z=-2.7)], stairs=[dict(on="quay", at=4)]), "upright quay walls"),
        ("gangway without a pontoon", dict(gangways=[dict(on="quay", at=8, pontoons=[])]), "ends in the water"),
        ("wrong pontoon", dict(gangways=[dict(on="quay", at=8, pontoons=["1088"])]), "does not reach pontoon"),
        ("gangway from no pier", dict(gangways=[{"from": {"pier": "north"}}]), "no pier of that name"),
        ("pontoon on the bed", dict(gangways=[dict(on="quay", at=8)], shoals=[dict(points=[[-9, -40], [60, -40], [60, 5], [-9, 5]], z=-2.9)]), "sit on the sea bed"),
        ("too little water", dict(boats=[dict(piece="2905", beside="quay", at=20)], shoals=[dict(points=[[-9, -40], [60, -40], [60, 5], [-9, 5]], z=-3.3)]), "water under the keel"),
        ("boat in a pier", dict(piers=[dict(on="quay", at=16, modules=2)], boats=[dict(piece="0906", beside="quay", at=20)]), "would lie in"),
        ("boat beside nothing", dict(boats=[dict(piece="0906", beside="jetty", at=20)]), "no run, pier"),
        ("boat for the yard", dict(boats=[dict(piece="1906", beside="quay", at=20)]), "stand ashore"),
        ("stake too short", dict(place=[dict(piece="0583", on="quay", at=20, back=-5, group="piles")]), "only 0.2 m in"),
        ("jib meets a house", dict(cranes=[dict(on="quay", at=12)], frontage=[{"on": "quay", "from": 4, "back": 8, "row": ["0013"]}]), "cannot swing"),
        ("way blocked", dict(frontage=[{"on": "quay", "from": 4, "back": 2.5, "row": ["0013"]}], land_depth=14), "1.8 m are needed"),
        ("house in a house", dict(frontage=[{"on": "quay", "from": 4, "back": 9, "row": ["0013"]}, {"on": "quay", "from": 8, "back": 9, "row": ["0513"]}]), "stand in each other"),
        ("row too long", dict(frontage=[{"on": "quay", "from": 20, "back": 9, "row": ["0013*4"]}]), "past the end"),
        ("no such piece", dict(place=[dict(piece="9999", on="quay", at=20, back=6)]), "no such piece"),
        ("two of one name", dict(stairs=[dict(name="x", on="quay", at=4), dict(name="x", on="quay", at=12)]), "two things are called"),
        ("text for a number", dict(runs=[dict(name="quay", yaw="north", length=40)]), "\"yaw\" has to be a number"),
        ("absurd length", dict(runs=[dict(name="quay", yaw=0, length=1e6)]), "between -1000 and 1000"),
        ("half a deck", dict(piers=[dict(on="quay", at=8, modules=2.5)]), "\"modules\" has to be a whole number"),
        ("lamps every 0 m", dict(lamps=[dict(on="quay", every=0, back=5)]), "at least 0.5 m"),
        ("rail for the wrong deck", dict(piers=[dict(on="quay", at=8, modules=1, kind="cargo", rails=["left"])]), "timber deck"),
    )
    def test_refused_with_a_reason(s):
        for name, change, say in s.CASES:
            with s.subTest(name):
                with s.assertRaises(H.SpecError) as e: make(small(**change))
                s.assertIn(say, str(e.exception))
    def test_command_line(s):
        with tempfile.TemporaryDirectory() as t:
            def run(words):
                with open(os.path.join(t, "s.json"), "w") as f: f.write(words)
                return subprocess.run([sys.executable, os.path.join(HERE, "harbor_maker.py"), os.path.join(t, "s.json"), os.path.join(t, "out")], capture_output=True, text=True)
            r = run(json.dumps(small(runs=[]))); s.assertEqual(r.returncode, 2); s.assertIn("cannot be built", r.stderr); s.assertFalse(os.path.exists(os.path.join(t, "out"))); r = run("{\"name\": }"); s.assertEqual(r.returncode, 2); s.assertIn("not valid JSON", r.stderr); r = run(json.dumps(small())); s.assertEqual((r.returncode, sorted(os.listdir(os.path.join(t, "out")))), (0, sorted(FILES[:3])))


if __name__ == "__main__": unittest.main()
