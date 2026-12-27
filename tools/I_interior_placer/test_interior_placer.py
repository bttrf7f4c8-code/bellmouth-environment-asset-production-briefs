#!/usr/bin/env python3
"""Tests of tool I.   python tools/I_interior_placer/test_interior_placer.py"""
import glob, json, math, os, sys, unittest
sys.dont_write_bytecode = True; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import interior_placer as I
O = I.O; P = I.Stock(); SPECS = {}
for f in sorted(glob.glob(os.path.join(HERE, "specs", "*.json"))):
    with open(f, encoding="utf-8") as h: SPECS[os.path.basename(f)[:-5]] = json.load(h)
BOX = dict(name="t", preset="kitchen", inner=[5., 4.], openings=[dict(wall="S", kind="door", at=1., width=1.), dict(wall="E", kind="window", at=2., width=1.)])


class Rooms(unittest.TestCase):
    def test_walls_must_close(s):
        with s.assertRaises(I.SpecError): I.Room(dict(shell=dict(S=["wall2", "door2"], N=["wall2"], E=["wall2"], W=["wall2"])))
    def test_needs_a_door(s):
        with s.assertRaises(I.SpecError): I.Room(dict(inner=[4, 4]))
    def test_unknown_module(s):
        with s.assertRaises(I.SpecError): I.Room(dict(shell=dict(S=["wall9"], N=["wall2"], E=["wall2"], W=["wall2"])))
    def test_left_to_right_from_outside(s):
        r = I.Room(dict(shell=dict(S=["door2", "wall2"], N=["window2", "wall2"], E=["wall2"], W=["wall2"]))); d, w = r.doors[0], r.windows[0]
        s.assertAlmostEqual(r.walls["S"].at(d["a"], 0)[0], 1.0); s.assertAlmostEqual(r.walls["N"].at(w["a"], 0)[0], 3.0)      # from behind, the left end is the far one
    def test_sun_only_through_the_sunny_side(s):
        for yaw in range(0, 360, 30):
            r = I.Room(dict(inner=[5, 5], yaw=yaw, openings=[dict(wall=k, kind="window", at=2.5, width=1.) for k in "SENW"] + [dict(wall="S", kind="door", at=.8, width=.9)]))
            for o in r.windows:
                n = I.spin(r.walls[o["wall"]].y, yaw); s.assertEqual(o["sun"], n[0] * I.SUN[0] + n[1] * I.SUN[1] > .05)
    def test_sun_patch_length(s):
        r = I.Room(dict(inner=[9, 9], yaw=math.degrees(math.atan2(-.55, .62)) + 90, openings=[dict(wall="S", kind="window", at=4.5, width=1., sill=1., top=2.), dict(wall="E", kind="door", at=1, width=.9)])); q = next(p for p in r.patches if p["window"].startswith("window") and p["on"] == "floor"); Y = [p[1] for p in q["points"]]; k = math.hypot(.62, .55) / .42      # sun straight on the front
        s.assertAlmostEqual(min(Y), k, 2); s.assertAlmostEqual(max(Y), 2 * k, 2)


class Furnishing(unittest.TestCase):
    def solve(s, spec, n=25): return I.solve(spec, P, n)
    def test_same_seed_same_room(s):
        a, b = (s.solve(dict(BOX, seed=3), 6) for _ in range(2)); s.assertEqual([(i.piece.name, i.x, i.y, i.yaw) for i in a.items], [(i.piece.name, i.x, i.y, i.yaw) for i in b.items])
        c = s.solve(dict(BOX, seed=4), 6); s.assertNotEqual([(i.piece.name, i.x, i.y) for i in a.items], [(i.piece.name, i.x, i.y) for i in c.items])
    def test_six_rooms(s):
        s.assertEqual({v["preset"] for v in SPECS.values()}, {"kitchen", "home", "shop", "workshop", "school", "clinic"})
        for n, spec in SPECS.items():
            with s.subTest(n):
                F = s.solve(spec, 80); s.assertFalse(F.must, F.left); s.assertFalse(F.narrow, [(q["name"], q["width_m"]) for q in F.narrow]); R = F.room
                for it in F.items:
                    s.assertTrue(R.x0 - .06 < it.box[0] and it.box[2] < R.x1 + .06 and R.y0 - .06 < it.box[1] and it.box[3] < R.y1 + .06, it.piece.name)
                    for d in R.doors:
                        w = R.walls[d["wall"]]
                        for a in (-.4, -.2, 0, .2, .4):
                            for b in (.1, .4, .7, .95): s.assertFalse(it.role != "rug" and it.z0 < 1.95 and I.inside(w.at(d["a"] + a * d["w"], b), it.foot), it.piece.name + " in a doorway")
                    for o in R.windows:
                        w = R.walls[o["wall"]]; p = w.at(o["a"], .10); s.assertFalse(it.role != "curtain" and it.z1 > o["z0"] + .1 and it.z0 < o["z1"] and I.inside(p, it.foot), it.piece.name + " before a window")
    def test_pieces_do_not_stand_in_each_other(s):
        F = s.solve(SPECS["workshop_slipway"], 40); I_ = [i for i in F.items if i.role != "rug"]
        for a in I_:
            for b in I_:
                if a is not b and b not in a.free and min(a.z1, b.z1) - max(a.z0, b.z0) > .01: s.assertTrue(O.apart(a.foot, b.foot, .02), (a.piece.name, b.piece.name))
    def test_width_of_a_way(s):      # a bar 3 m long leaves a gap of 1.0 m at one end
        F = I.Furnisher(I.Room(dict(inner=[4., 5.], openings=[dict(wall="S", kind="door", at=2., width=1.)])), {"roles": {}}, {}, P, 1, "plain"); q = next(p for p in P.values() if p.role == "primary" and p.name.startswith("ORRA-0306")); b = type("Box", (), dict(lo=(-1.5, -.1, 0), hi=(1.5, .1, 1.), size=(3., .2, 1.), name="wall", number=0, links={}))
        x = I.Item(b, 1.5, 1.5, 0, 0, "bar"); y = I.Item(q, 1., 4.4, 0, 0, "goal", zones=[[(.5, 2.8), (1.5, 2.8), (1.5, 3.4), (.5, 3.4)]]); F.items = [x, y]; w = F.walk()[-1]["width_m"]; s.assertAlmostEqual(w, .90, delta=.09)      # the grid rounds against the walker
    def test_light_shy_goods(s):
        F = s.solve(SPECS["clinic_town"], 40); s.assertFalse([i.role for i in F.items if F.T["roles"].get(i.role, {}).get("light") == "-" and F.lit(i)])
    def test_impossible_room_says_so(s):
        F = s.solve(dict(BOX, preset="school", inner=[3., 3.], openings=[dict(wall="S", kind="door", at=1.5, width=1.)]), 5); s.assertTrue(F.must); s.assertTrue(all(q["reason"] for q in F.left))


if __name__ == "__main__": unittest.main()
