"""python -m unittest tools/O_lod_audit/test_lod_audit.py       Builds two tiny made-up batches in a temporary folder."""
import hashlib, json, os, struct, sys, tempfile, unittest, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lod_audit as L


def png(w, h, seed=0):
    c = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d)); return b"\x89PNG\r\n\x1a\n" + c(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 0, 0, 0, 0)) + c(b"IDAT", zlib.compress(bytes([0] + [seed] * w) * h)) + c(b"IEND", b"")


def asset(n, tri, slots, dim=(1., 1., 1.), geo=None, cat="Workshop and trades"):
    return dict(name=n, category=cat, role="primary", kind="static_mesh", triangles=tri, dimensions_m=list(dim), material_slots=slots, collision=dict(hulls=1), geometry_sha256=geo or n)


def batch(root, name, assets, textures):
    d = os.path.join(root, name, "textures"); os.makedirs(d); S = []
    for f, data in textures.items(): open(os.path.join(d, f), "wb").write(data); S.append(hashlib.sha256(data).hexdigest() + "  textures/" + f)
    json.dump(dict(assets=assets), open(os.path.join(root, name, "manifest.json"), "w")); open(os.path.join(root, name, "SHA256SUMS.txt"), "w").write("\n".join(S) + "\n")


class T(unittest.TestCase):
    def setUp(s):
        s.t = tempfile.TemporaryDirectory(); s.r = s.t.name; tex = {"T_BM_Oak_BC.png": png(64, 64)}
        batch(s.r, "Batch_001", [asset("a", 10000, ["M_BM_Oak"]), asset("b", 200, ["M_BM_Oak"]), asset("c", 9000, ["M_BM_Oak", "M_BM_PaneGlass"])], tex); batch(s.r, "Batch_002", [asset("d", 10000, ["M_BM_Oak_Tarred"], geo="a"), asset("e", 90000, ["M_BM_FoliageAtlas"]), asset("w", 900, ["M_BM_WaterFilm"])], tex)
    def tearDown(s): s.t.cleanup()
    def run_(s, **k): return L.audit(s.r, ["Batch_001", "Batch_002"], **k)
    def test_equal_texture_counts_once(s): _, tex, m = s.run_(); s.assertEqual((m["total"]["texture_files"], m["total"]["texture_files_different"], m["warnings"]), (2, 1, [])); s.assertEqual(tex[0]["batches"], ["Batch_001", "Batch_002"]); s.assertAlmostEqual(tex[0]["mib"], 64 * 64 * 4 / 3 / 2 ** 20)
    def test_same_name_other_content_warns(s):
        p = os.path.join(s.r, "Batch_002"); open(p + "/textures/T_BM_Oak_BC.png", "wb").write(png(64, 64, 9)); os.remove(p + "/SHA256SUMS.txt"); _, _, m = s.run_(); s.assertIn("T_BM_Oak_BC.png", m["warnings"][0])
    def test_same_geometry(s): s.assertEqual(s.run_()[2]["same_geometry"], [["Batch_001/a", "Batch_002/d"]])
    def test_nanite_advice(s): R = {r["name"]: r["nanite"] for r in s.run_()[0]}; s.assertEqual(R["a"], "on"); s.assertTrue(R["b"].startswith("either way")); s.assertIn("own mesh", R["c"]); s.assertIn("keep area", R["e"]); s.assertTrue(R["w"].startswith("off"))
    def test_distance_grows_with_size_and_resolution(s):
        a = dict(asset("x", 10000, []), _h=1080); b = dict(asset("y", 10000, [], (2., 2., 2.)), _h=1080); p = L.screen(1080, 90); s.assertAlmostEqual(L.advise(b, p)["d0"], 2 * L.advise(a, p)["d0"]); s.assertAlmostEqual(L.advise(a, 2 * p)["d0"], 2 * L.advise(a, p)["d0"])
    def test_triangle_is_four_pixels_at_d0(s):
        import math
        a = dict(asset("x", 10000, []), _h=1080); p = L.screen(1080, 90); d = L.advise(a, p)["d0"]; s.assertAlmostEqual(math.pi / 4 * (p * math.sqrt(3) / d) ** 2 / 5000, 4)
    def test_command_line_writes_reports(s): o = os.path.join(s.r, "out"); s.assertEqual(L.main(["--root", s.r, "--out", o]), 0); s.assertEqual(sorted(os.listdir(o)), ["assets.csv", "summary.json", "summary.md", "textures.csv"])


if __name__ == "__main__": unittest.main()
