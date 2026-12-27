"""python tools/P_matched_views/test_matched_views.py          (Python 3 with numpy and Pillow)
The pictures and frame times in here are made up inside a temporary folder. They are never results."""
import json, math, os, shutil, sys, tempfile, unittest
sys.dont_write_bytecode = True; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import matched_views as M
import unreal_capture as U
from PIL import Image
CAM = dict(schema="orra-cameras/1", map="test_lane", cameras=[dict(id="street_a", kind="street", **M.unreal([0, 0, 1.7], [10, 0, 1.7]), fov_deg=90), dict(id="over_all", kind="skyline", **M.unreal([-200, -200, 80], [0, 0, 0]), fov_deg=60)])


class Case(unittest.TestCase):
    def setUp(s): s.d = tempfile.mkdtemp(); s.addCleanup(shutil.rmtree, s.d, True)
    def j(s, *p): return os.path.join(s.d, *p)
    def text(s, *p):
        with open(s.j(*p), encoding="utf-8") as f: return f.read()
    def make(s, state, shift=0, size=(320, 180), card="card one", origin="blender"):
        M.plan(CAM, size, state, s.d, origin)
        for n in M.shots(s.j(state)):
            p = s.j(state, n); i = Image.new("RGB", size, (90, 80, 70)); i.paste((180 + shift, 150, 110), (40, 40, 160, 140)); i.save(p + ".png"); d = M.load(p + ".json"); d.update(taken_utc="2026-12-27T17:00:00Z", engine="Blender 5.2", graphics_card=card); M.save(p + ".json", d)

    def test_unreal_axes(s):
        q = M.unreal([1, 2, 3], [1, 12, 3]); s.assertEqual((q["ue_cm"], q["ue_yaw_deg"], q["ue_pitch_deg"]), ([100, -200, 300], -90, 0)); s.assertAlmostEqual(M.unreal([0, 0, 0], [1, 0, 1])["ue_pitch_deg"], 45); s.assertAlmostEqual(M.fov(18), 90)

    def test_cameras_from_a_layout(s):
        C = M.cameras(os.path.join(HERE, "..", "D_settlement_planner", "examples", "river_quarter", "layout.json"), "River Quarter"); s.assertEqual(C["map"], "river_quarter"); s.assertEqual({c["kind"] for c in C["cameras"]}, {"street", "skyline"}); s.assertEqual(len(M.test_cameras(C)), 2)
        C = M.cameras(os.path.join(HERE, "..", "O_lod_audit", "benchmark_cameras.csv"), "benchmark"); s.assertEqual(len(C["cameras"]), 5); M.test_cameras(C)

    def test_wrong_cameras(s):
        for k, v in (("map", "Test Lane"), ("cameras", CAM["cameras"] + CAM["cameras"][:1]), ("cameras", [dict(CAM["cameras"][0], kind="hero")]), ("cameras", [dict(CAM["cameras"][0], fov_deg=170)])): s.assertRaises(M.Wrong, M.test_cameras, dict(CAM, **{k: v}))

    def test_names_are_the_same_every_time_and_nothing_is_overwritten(s):
        M.plan(CAM, (2560, 1440), "before", s.d); M.plan(CAM, (2560, 1440), "after", s.d); s.assertEqual(sorted(os.listdir(s.j("before"))), sorted(os.listdir(s.j("after")))); s.assertIn("test_lane__street_a__2560x1440.json", os.listdir(s.j("before"))); s.assertRaises(M.Wrong, M.plan, CAM, (2560, 1440), "before", s.d)

    def test_check_finds_faults(s):
        s.make("before"); s.assertEqual([e for _, e, _ in M.check(s.j("before"))], [[], []]); n = "test_lane__street_a__320x180"; Image.new("RGB", (200, 100), (9, 9, 9)).save(s.j("before", n + ".png")); d = M.load(s.j("before", n + ".json")); d.update(taken_utc=None, origin="unreal_editor", graphics_card=None); M.save(s.j("before", n + ".json"), d)
        e = " ".join(dict((k, " ".join(v)) for k, v, _ in M.check(s.j("before")))[n].split()); [s.assertIn(w, e) for w in ("200x100", "one single tone", "no date", "graphics card")]

    def test_compare(s):
        s.make("before"); s.make("after", 60); R, only = M.compare(s.j("before"), s.j("after"), s.j("r")); s.assertEqual((len(R), only), (2, [])); s.assertAlmostEqual(R[0]["changed_share"], 120 * 100 / (320 * 180), 3); s.assertGreater(R[0]["brightness"][1], R[0]["brightness"][0]); t = s.text("r", "comparison.md"); s.assertIn("not gameplay", t); s.assertIn("not measured", t); s.assertTrue(os.path.exists(s.j("r", "test_lane__street_a__320x180__compare.png")))

    def test_moved_camera_is_refused(s):
        s.make("before"); s.make("after"); p = s.j("after", "test_lane__street_a__320x180.json"); d = M.load(p); d["camera"]["ue_cm"][0] += 5; M.save(p, d); R, _ = M.compare(s.j("before"), s.j("after"), s.j("r")); r = [q for q in R if not q["compared"]]; s.assertEqual(len(r), 1); s.assertIn("camera", r[0]["why"])

    def profile(s, name, ms):
        with open(s.j(name), "w") as f: f.write("FrameTime,GameThreadTime,RenderThreadTime,GPUTime\n" + "".join("%f,4,5,%f\n" % (200 if i < 60 else ms * (2 if i % 100 == 0 else 1), ms - 1) for i in range(1000)) + "[HasHeaderRowAtEnd],1\n")
        return s.j(name)

    def test_frame_times(s):
        b = M.bench(s.profile("a.csv", 12.5)); s.assertEqual((b["frames"], b["frame_ms"]["median"], b["frame_ms"]["p95"], b["frame_ms"]["worst"], b["gpu_ms"]["median"]), (940, 12.5, 12.5, 25, 11.5))
        with open(s.j("short.csv"), "w") as f: f.write("FrameTime\n" + "12\n" * 100)
        s.assertRaises(M.Wrong, M.bench, s.j("short.csv"))

    def test_speed_of_different_computers_is_not_compared(s):
        s.make("before", origin="unreal_game"); s.make("after", origin="unreal_game", card="card two"); p = s.profile("a.csv", 10)
        for st in ("before", "after"): s.assertEqual(M.main(["bench", p, "--shot", s.j(st, "test_lane__street_a__320x180.json")]), 0)
        R, _ = M.compare(s.j("before"), s.j("after"), s.j("r")); s.assertEqual([r["speed_comparable"] for r in R], [False, False]); s.assertIn("not comparable", s.text("r", "comparison.md"))

    def test_no_frame_times_for_blender_pictures(s):
        s.make("before"); e, sys.stderr = sys.stderr, open(os.devnull, "w")
        try: s.assertEqual(M.main(["bench", s.profile("a.csv", 10), "--shot", s.j("before", "test_lane__street_a__320x180.json")]), 2)
        finally: sys.stderr.close(); sys.stderr = e

    def test_capture_refuses_the_wrong_level(s):
        M.plan(CAM, (320, 180), "before", s.d); W = M.load(s.j("before", "worklist.json")); S = list(M.shots(s.j("before")).values()); s.assertEqual(U.problems(W, s.j("before"), "test_lane", S), []); s.assertTrue(U.problems(W, s.j("before"), "bellmouth", S)); Image.new("RGB", (4, 4)).save(s.j("before", S[0]["picture"])); s.assertTrue(U.problems(W, s.j("before"), "test_lane", S))


if __name__ == "__main__": unittest.main()
