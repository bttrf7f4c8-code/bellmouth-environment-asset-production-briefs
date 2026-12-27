"""python tools/K_wayfinding/test_wayfinding.py          needs numpy and Pillow, no Blender"""
import csv, hashlib, itertools, json, math, os, sys, tempfile, unittest, xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.dont_write_bytecode = True; sys.path.insert(0, HERE)
import numpy as np
import glyphs as G, sign_maker as S
SEE = dict(red_weak=[[.152286, 1.052583, -.204868], [.114503, .786281, .099216], [-.003882, -.048116, 1.051998]], green_weak=[[.367322, .860646, -.227968], [.280085, .672501, .047413], [-.01182, .04294, .968881]], blue_weak=[[1.255528, -.076749, -.178779], [-.078411, .930809, .147602], [.004733, .691367, .3039]])          # Machado, Oliveira, Fernandes 2009, strongest form
def seen(h, m): v = np.array([S.linear(c) for c in S.rgb(h)]); v = np.clip(np.array(m) @ v, 0, 1); return "#%02x%02x%02x" % tuple(int(round(255 * (12.92 * x if x <= .0031308 else 1.055 * x ** (1 / 2.4) - .055))) for x in v)
def small(name, n=28): F = S.Face(1.1, 1.1); L = F.layer("i", "#000000"); F.icon(L, name, 0, 0, 1.); return np.asarray(S.paint(F, n, n)[1], float) / 255
def digest(p):
    with open(p, "rb") as f: return hashlib.sha256(f.read()).hexdigest()
def load(*p):
    with open(os.path.join(HERE, *p), encoding="utf-8") as f: return json.load(f)


class Icons(unittest.TestCase):
    def test_inside_their_square(s):
        for n, g in G.G.items():
            st, ar = g(); P = [p for q, _ in st for p in q] + [p for q in ar for p in q]; s.assertTrue(P, n); s.assertLess(max(max(abs(a), abs(b)) for a, b in P), .53, n); s.assertTrue(G.ABOUT[n] and G.GROUP[n] in S.KIND)
    def test_told_apart_at_28_pixels(s):
        A = {n: small(n) for n in G.G}
        for a, b in itertools.combinations(A, 2): v = np.minimum(A[a], A[b]).sum() / np.maximum(A[a], A[b]).sum(); s.assertLess(v, .62, "%s and %s look alike (%.2f)" % (a, b, v))
    def test_sheet_and_table(s):
        with tempfile.TemporaryDirectory() as d:
            R = S.icons(d); s.assertEqual(len(R), len(G.G)); from PIL import Image
            with Image.open(os.path.join(d, "T_BM_WayfindingIcons_M.png")) as I: A = np.asarray(I)
            for r in R: q = A[int(r["v0"] * 2048):int(r["v1"] * 2048), int(r["u0"] * 2048):int(r["u1"] * 2048)]; s.assertGreater(q.mean(), 8, r["name"]); s.assertEqual(int(q[:6].max()) + int(q[-6:].max()) + int(q[:, :6].max()) + int(q[:, -6:].max()), 0, r["name"] + " touches its neighbour")
            for n in G.G: ET.parse(os.path.join(d, "svg", n + ".svg"))


class Letters(unittest.TestCase):
    def test_all_there(s):
        for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-.,:/'": s.assertTrue(G.text(c)[0], c)
        with s.assertRaises(ValueError): G.text("É")
    def test_width_grows(s): s.assertLess(G.text("BELL")[1], G.text("BELLMOUTH")[1])


class Colours(unittest.TestCase):
    def test_contrast_in_sun_and_shade(s):
        for k, (_, bg, fg, _) in S.KIND.items(): [s.assertGreater(S.contrast(bg, fg, l), 4., k) for l in S.LIGHT.values()]
    def test_contrast_for_eyes_that_see_colours_differently(s):
        for (k, (_, bg, fg, _)), m in itertools.product(S.KIND.items(), SEE.values()): s.assertGreater(S.contrast(seen(bg, m), seen(fg, m)), 4., k)
    def test_numbers_on_quarter_tiles(s):
        for q in S.QUARTER: s.assertGreater(S.contrast(q, "#efe7d2"), 3.8, q)
    def test_kinds_do_not_depend_on_colour_alone(s):
        for a, b in itertools.combinations(S.KIND, 2): s.assertTrue(S.SHAPE[a] != S.SHAPE[b] or S.contrast(S.KIND[a][1], S.KIND[b][1]) > 2.5, (a, b))
    def test_quarters_differ_in_their_notches(s):
        n = []
        for q in range(1, 10): F = S.Face(1.2, 1.2); S.quarter(F, q, 0, 0, 1.); A = np.asarray(S.paint(F, 240, 240, lambda x: "tile" in x)[1]); r = A[int(240 * (.6 + .44) / 1.2)] > 128; n.append(int((np.diff(r.astype(int)) == 1).sum()) - 1)
        s.assertEqual(n, list(range(1, 10)))


class Signs(unittest.TestCase):
    def test_writing_stays_on_the_board(s):
        for q in load("examples", "signs.json") + [r["sign"] for r in load("examples", "street.json")["signs"]]:
            F, d = S.make(q); m = .02 * min(F.w, F.h)
            for n, c, st, ar in F.layers:
                if n in ("board", "rim"): continue
                for P, w in st:
                    for x, y in P: s.assertLess(abs(x) + w / 2, F.w / 2 - m, d["name"]); s.assertLess(abs(y) + w / 2, F.h / 2 - m, d["name"])
            if "frame" not in q:
                A = np.asarray(S.paint(F, 400, int(400 * F.h / F.w), lambda n: n == "board")[1]); B = np.asarray(S.paint(F, 400, int(400 * F.h / F.w), lambda n: n not in ("board", "rim"))[1]); s.assertEqual(int(((B > 60) & (A < 200)).sum()), 0, d["name"] + ": writing beside the board")
            s.assertGreater(d["contrast_worst_light"], 3.5)
    def test_long_words_get_smaller_not_cut(s): a, b = (S.make(dict(name="a", kind="way", size=[1., .2], rows=[dict(icon="water", text=t)]))[1]["capital_height_m"] for t in ("PUMP", "PUMP HOUSE AND SPRING")); s.assertLess(b, a)
    def test_small_letters_are_reported(s): s.assertTrue(S.make(dict(name="a", kind="way", size=[.3, .06], rows=[dict(text="A VERY LONG LINE FOR A SMALL SIGN")]))[1]["remarks"])
    def test_reading_distance(s): s.assertAlmostEqual(S.reads_to(.1, 2560, 90), .1 * 1280 / 12, 6); s.assertGreater(S.reads_to(.1, 3440), S.reads_to(.1))
    def test_wrong_signs(s):
        good = dict(name="a", kind="way", size=[1., .2], rows=[dict(text="A")]); S.make(good)
        for bad in (dict(kind="castle"), dict(name="a b"), dict(rows=[]), dict(rows=[dict(icon="dragon")]), dict(rows=[dict(text="É")]), dict(rows=[dict(arrow="north")]), dict(rows=[dict(quarter=12)]), dict(rows=[dict(txt="A")]), dict(rows=[dict(icon="water", quarter=1)]), dict(frame="ORRA-0483_MarketDirectionSign_Blank"), dict(colour="#000000")):
            with s.assertRaises(S.Wrong, msg=str(bad)): S.make({**good, **bad})
        q = {k: v for k, v in good.items() if k != "size"}
        with s.assertRaises(S.Wrong): S.make(dict(q, frame="ORRA-0001_Nothing"))
    def test_files(s):
        q = load("examples", "signs.json")[0]; H = []
        for _ in range(2):
            with tempfile.TemporaryDirectory() as d:
                S.save_sign(q, d); h = {f: digest(os.path.join(d, f)) for f in sorted(os.listdir(d))}; H.append(h); s.assertEqual(len(h), 4); ET.parse(os.path.join(d, "T_BM_Sign_%s.svg" % q["name"])); from PIL import Image
                with Image.open(os.path.join(d, "T_BM_Sign_%s_BC.png" % q["name"])) as I: s.assertEqual(I.mode, "RGBA"); s.assertEqual([v % 4 for v in I.size], [0, 0]); s.assertAlmostEqual(I.size[0] / I.size[1], q["size"][0] / q["size"][1], delta=.05); A = np.asarray(I); s.assertGreater(int(A[..., :3].max(2).min()), 20)          # no black under the clear parts
        s.assertEqual(*H)


class Frames(unittest.TestCase):
    def test_fields_lie_on_their_signs(s):
        F = S.frames(); s.assertGreater(len(F), 35); M = {}
        for n, r in F.items():
            if r["batch"] not in M:
                with open(os.path.join(ROOT, r["batch"], "manifest.json"), encoding="utf-8") as f: M[r["batch"]] = {a["name"]: a for a in json.load(f)["assets"]}
            a = M[r["batch"]][n]; lo, hi = a["bounds_min_m"], a["bounds_max_m"]; x, y, z, w, h = (float(r[k]) for k in ("x_m", "y_m", "z_m", "field_w_m", "field_h_m")); s.assertIn(r["material"], [m if isinstance(m, str) else m.get("name", m.get("material")) for m in a["material_slots"]], n)
            for v, l, g in ((x - w / 2, lo[0], hi[0]), (x + w / 2, lo[0], hi[0]), (y, lo[1], hi[1]), (z - h / 2, lo[2], hi[2]), (z + h / 2, lo[2], hi[2])): s.assertTrue(l - .02 <= v <= g + .02, n)
    def test_writing_can_be_read_on_every_frame(s):
        for n in S.frames(): d = S.make(dict(name="a", kind="way", frame=n, rows=[dict(text="PUMP")]))[1]; s.assertGreater(d["contrast_worst_light"], 2.8, n)
    def test_place_in_unreal(s): d = S.make(dict(name="a", kind="way", frame="ORRA-0483_MarketDirectionSign_Blank", rows=[dict(text="A")]))[1]["place_in_frame"]; m, u = d["from_pivot_m"], d["unreal_cm"]; [s.assertAlmostEqual(a, b, 1) for a, b in zip(u, (100 * m[0], -100 * m[1], 100 * m[2]))]


if __name__ == "__main__": unittest.main()
