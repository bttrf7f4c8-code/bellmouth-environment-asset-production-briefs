#!/usr/bin/env python3
"""
Runs orra_validate.py on generated fixtures and checks that every deliberate defect is caught by the
check that is supposed to catch it, that the clean batch has no WARN/FAIL, and that inputs stay untouched.

    python test_orra_validate.py [--keep-examples]     (needs a Python with bpy)
--keep-examples also copies the two reports to ./examples/ (labelled synthetic).
"""
import sys, os, json, shutil, hashlib, subprocess, tempfile, unittest
from pathlib import Path
HERE = os.path.dirname(os.path.abspath(__file__)); KEEP = "--keep-examples" in sys.argv
if KEEP: sys.argv.remove("--keep-examples")


def tree(d):
    return {os.path.relpath(os.path.join(r, f), d): hashlib.sha256(Path(r, f).read_bytes()).hexdigest() for r, _, fs in os.walk(d) for f in fs}


def run(batch, out, *extra):
    p = subprocess.run([sys.executable, os.path.join(HERE, "orra_validate.py"), batch, "--out", out, "--label", "SYNTHETIC TEST DATA - not Bellmouth assets", *extra], capture_output=True, text=True)
    r = os.path.join(out, "validation_report.json")
    return p, json.loads(Path(r).read_text(encoding="utf-8")) if os.path.isfile(r) else None


class ValidatorTest(unittest.TestCase):
    @classmethod
    def setUpClass(c):
        c.tmp = tempfile.mkdtemp(prefix="orra_m_"); c.fx = os.path.join(HERE, "fixtures"); shutil.rmtree(c.fx, ignore_errors=True)
        subprocess.run([sys.executable, os.path.join(HERE, "make_fixtures.py"), c.fx], check=True, capture_output=True)
        c.before = tree(c.fx)
        c.pc, c.clean = run(f"{c.fx}/clean", f"{c.tmp}/clean"); c.pf, c.flawed = run(f"{c.fx}/flawed", f"{c.tmp}/flawed")
        if KEEP:
            for k in ("clean", "flawed"): shutil.copytree(f"{c.tmp}/{k}", os.path.join(HERE, "examples", f"synthetic_{k}"), dirs_exist_ok=True)

    @classmethod
    def tearDownClass(c): shutil.rmtree(c.tmp, ignore_errors=True)

    def test_clean_batch_has_no_findings(s):
        s.assertEqual(s.pc.returncode, 0, s.pc.stdout + s.pc.stderr)
        for a in s.clean["assets"]:
            s.assertEqual([c for c in a["checks"] if c["level"] in ("WARN", "FAIL")], [], a["name"])
        s.assertEqual([c for c in s.clean["batch_checks"] if c["level"] in ("WARN", "FAIL")], [])
        ran = {c["check"] for c in s.clean["assets"][0]["checks"] if c["level"] == "PASS"}
        s.assertTrue({"seam_x", "seam_y", "ucx_convex", "winding", "uv_area", "texel_density", "unit_scale"} <= ran, ran)

    def test_every_flaw_is_caught_by_its_check(s):
        s.assertEqual(s.pf.returncode, 1); exp = json.loads(Path(s.fx, "flawed/expected.json").read_text()); by = {a["name"]: a for a in s.flawed["assets"]}
        s.assertEqual(set(exp), set(by)); print()
        for n, e in exp.items():
            with s.subTest(n):
                hit = [c for c in by[n]["checks"] if c["check"] == e["check"] and c["level"] == e["level"]]
                other = sorted({c["check"] for c in by[n]["checks"] if c["level"] in ("WARN", "FAIL")} - {e["check"]})
                print(f"  {'caught' if hit else 'MISSED'}  {n:32s} {e['level']} {e['check']:22s}" + (f" (also: {', '.join(other)})" if other else ""))
                s.assertTrue(hit, by[n]["checks"])

    def test_climbing_module_matches_with_its_rise(s):
        c = next(c for c in s.clean["assets"][2]["checks"] if c["check"] == "seam_x"); s.assertEqual((c["level"], c["data"]["rise_m"]), ("PASS", 0.5))

    def test_seam_kinds(s):
        k = {a["name"][10:]: sorted(set(c["data"]) & {"open", "capped"}) for a in s.clean["assets"] for c in a["checks"] if c["check"] == "seam_x"}
        s.assertEqual((k["CleanTJunction"], k["CleanCappedEnds"]), (["open"], ["capped"]))

    def test_batch_level_flaws(s):
        t = {c["check"]: c for c in s.flawed["batch_checks"]}
        s.assertEqual(t["textures:M_BM_TestSoil"]["level"], "FAIL"); s.assertIn("missing", t["textures:M_BM_TestSoil"]["reason"])
        s.assertEqual(t["textures:M_BM_TestStone"]["level"], "FAIL"); s.assertIn("power of two", t["textures:M_BM_TestStone"]["reason"])
        s.assertEqual(t["unlisted_fbx"]["level"], "WARN"); s.assertIn("Stray.fbx", t["unlisted_fbx"]["reason"])

    def test_inputs_are_not_modified(s): s.assertEqual(s.before, tree(s.fx))

    def test_fingerprint_same_for_both_export_profiles(s):
        n = next(x for x in s.flawed["assets"] if "ConversionOnNode" in x["name"]); a, b = s.clean["assets"][0]["geometry_fingerprint"], n["geometry_fingerprint"]; s.assertEqual(a["triangles"], b["triangles"])
        for k in ("moments", "third", "shape"):
            for x, y in zip(a[k], b[k]): s.assertAlmostEqual(x, y, delta=2e-4 * max(1e-3, abs(x)) + 1e-6)

    def test_only_filter_and_bad_input(s):
        p, r = run(f"{s.fx}/clean", f"{s.tmp}/only", "--only", "ORRA-0002"); s.assertEqual((p.returncode, len(r["assets"]), r["partial"]), (0, 1, True))
        p, _ = run(f"{s.fx}/clean", f"{s.tmp}/only2", "--only", "ORRA-9999"); s.assertEqual(p.returncode, 2)
        p, _ = run(s.tmp, f"{s.tmp}/none"); s.assertEqual(p.returncode, 2)


if __name__ == "__main__": unittest.main(verbosity=2)
