"""python -m unittest tools/placement/test_orra_place.py"""
import csv, json, math, os, random, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import orra_place as O


def asset(name, lo, hi, links=(), role="primary"):
    return dict(name=name, bounds_min_m=lo, bounds_max_m=hi, triangles=12, category="Test", role=role, snap=dict(module_m=None, connections=[dict(name=n, pos_m=p, dir=d) for n, p, d in links]), collision=dict(hulls=1), files=dict(fbx="meshes/x.fbx"))


def unreal(pitch, yaw, roll):
    """The axes X, Y, Z of an Unreal rotator, as FRotationMatrix writes them."""
    P, Y, R = (math.radians(v) for v in (pitch, yaw, roll)); sp, cp, sy, cy, sr, cr = math.sin(P), math.cos(P), math.sin(Y), math.cos(Y), math.sin(R), math.cos(R)
    return (cp * cy, cp * sy, sp), (sr * sp * cy - cr * sy, sr * sp * sy + cr * cy, -sr * cp), (-(cr * sp * cy + sr * sy), cy * sr - cr * sp * sy, cr * cp)


class T(unittest.TestCase):
    def setUp(s):
        s.t = tempfile.TemporaryDirectory(); d = os.path.join(s.t.name, "Batch_001"); os.makedirs(d); box = ([0, -2, -.5], [4, 0, 0])
        json.dump(dict(assets=[asset("ORRA-0081_Deck", *box, [("x-", [0, -1, 0], [-1, 0, 0]), ("x+", [4, -1, 0], [1, 0, 0]), ("shore", [2, 0, 0], [0, 1, 0]), ("post", [2, -1, 0], [0, 0, -1])]), asset("ORRA-0083_Post", [-.2, -.2, -4], [.2, .2, 1], [("top", [0, 0, 0], [0, 0, 1])]), asset("ORRA-0083_Post_Ring", [-.1, -.1, 0], [.1, .1, .1], role="companion")]), open(os.path.join(d, "manifest.json"), "w")); s.P = O.Pieces(s.t.name); s.L = O.Layout(s.P)
    def tearDown(s): s.t.cleanup()
    def test_unreal_columns_are_the_same_rotation(s):
        r = random.Random(1)
        for _ in range(50):
            y, p, q = r.uniform(-180, 180), r.uniform(-60, 60), r.uniform(-60, 60); it = s.L.put("0081", (1, 2, 3), y, pitch=p, roll=q); w = it.row(); A = unreal(w["ue_pitch_deg"], w["ue_yaw_deg"], w["ue_roll_deg"])
            for k, e in enumerate(((1, 0, 0), (0, -1, 0), (0, 0, 1))):                      # Unreal's Y is our -Y
                v = O.turn(it.R, e); [s.assertAlmostEqual(a, b, 4) for a, b in zip((v[0], -v[1], v[2]), A[k])]
            s.assertEqual((w["ue_x_cm"], w["ue_y_cm"], w["ue_z_cm"]), (100, -200, 300))
    def test_join_in_a_row_and_round_a_corner(s):
        a = s.L.put("0081_Deck", (10, 5, 0), 30); b = s.L.join("0081", "x-", a, "x+"); c = s.L.join("0081", "shore", b, "x+"); s.assertAlmostEqual(b.yaw, 30); s.assertAlmostEqual(c.yaw, 120); s.assertLess(max(g["gap_mm"] for g in s.L.gaps()), .01); s.assertTrue(all(g["facing"] for g in s.L.gaps())); s.assertEqual(s.L.overlaps(), [])
    def test_post_under_deck(s): a = s.L.put("0081", (0, 0, 0), 45); p = s.L.join("0083", "top", a, "post"); s.assertAlmostEqual(p.pos[0], 3 / 2 ** .5); s.assertAlmostEqual(p.yaw, 45); s.assertEqual(s.L.overlaps(), [])
    def test_overlap_is_found(s): a = s.L.put("0081", (0, 0, 0)); b = s.L.put("0081", (3, 0, 0)); s.L.put("0081", (4, 0, 0)); s.L.put("0081", (0, 0, 5)); s.assertEqual([(x.id, y.id) for x, y in s.L.overlaps()], [(1, 2), (2, 3)]); s.L.allow(a, b); s.assertEqual(len(s.L.overlaps()), 1)
    def test_allow_named_allows_only_what_is_named(s):
        a, b = s.L.put("0081", (0, 0, 0)), s.L.put("0081", (3, 0, 0)); p = s.L.put("0083", (2, -1, 0)); s.L.allow_named([("^0083", "^0081", "post through the deck")]); s.assertEqual([(x.id, y.id) for x, y in s.L.overlaps()], [(a.id, b.id)])
        s.L.allow_named([]); s.assertEqual([(x.id, y.id) for x, y in s.L.overlaps()], [(a.id, b.id), (a.id, p.id)])
    def test_blanket_permission_is_noticed(s): s.assertTrue(O.everything_allowed(86, 86 * 85 // 2)); s.assertFalse(O.everything_allowed(86, 58)); s.assertFalse(O.everything_allowed(4, 6))
    def test_unknown_name(s): s.assertRaises(KeyError, s.P.find, "9999"); s.assertEqual(s.P.find("0083").name, "ORRA-0083_Post")
    def test_files(s):
        s.L.put("0081", (0, 0, 0), group="deck"); s.L.check("a test", True); o = os.path.join(s.t.name, "out"); D = s.L.write(o); R = list(csv.DictReader(open(o + "/placements.csv"))); s.assertEqual((len(R), R[0]["asset"], D["passed"]), (1, "ORRA-0081_Deck", True)); s.assertIn("<polygon", open(o + "/plan.svg").read())


if __name__ == "__main__": unittest.main()
