#!/usr/bin/env python3
"""
Synthetic unit tests for orra_manifest_check.py. Standard library only; the "FBX" files here are plain bytes.

    python test_orra_manifest_check.py [--keep-examples]
--keep-examples writes ./examples/synthetic_clean and ./examples/synthetic_flawed (labelled synthetic).
"""
import copy, hashlib, json, os, shutil, sys, tempfile, unittest
from pathlib import Path
import orra_manifest_check as L

KEEP = "--keep-examples" in sys.argv
if KEEP: sys.argv.remove("--keep-examples")
HERE = Path(__file__).resolve().parent; LABEL = "SYNTHETIC TEST DATA - not Bellmouth assets, not real progress"
CAT = L.read_catalog(L.DEFAULT_CATALOG)
sha = lambda b: hashlib.sha256(b).hexdigest()


def fp(k, **o):
    d = dict(hash=f"h{k}", triangles=100 + k, vertices=60 + k, area_m2=1.0 + k, dims_m=[1.0 + k, 1, .2], moments=[.1 + k, .1, .01, 0, 0, 0], third=[0.01 * k, 0, 0], shape=[.05 + k, .4, .6, 8.0]); d.update(o); return d


def asset(aid, tail, role="primary", **o):
    r = CAT.get(aid, {}); n = f"{aid}_{tail}"
    a = dict(asset_id=aid, role=role, name=n, kind="static_mesh", files=dict(fbx=f"meshes/{n}.fbx", blend="source/B.blend", preview=f"previews/{n}.png"), material_slots=["M_BM_A"], provenance="original procedural work", status="validated",
             **{k: r.get(k, "x") for k in L.CATALOG_FIELDS}); a.update(o); return a


def batch(root, name, assets, prints=None, tex=b"shared texture", edit=None, drop=()):
    d = Path(root, name)
    files = {"README.md": f"# {name}".encode(), "generator.py": f"# {name}".encode(), "source/B.blend": b"blend", "licences/PROVENANCE.md": b"original procedural work", "textures/T_BM_A_BC.png": tex, "textures/T_BM_A_N.png": tex + b"n", "textures/T_BM_A_ORM.png": tex + b"o"}
    files["source/B.blend"] = f"blend {name}".encode(); blend = f"source/{name}.blend"; files[blend] = files.pop("source/B.blend"); rep = []
    for i, a in enumerate(assets):
        if a["files"]["blend"] == "source/B.blend": a["files"]["blend"] = blend
        c = f"fbx {a['name']}".encode(); files[a["files"]["fbx"]] = c; files[a["files"]["preview"]] = b"png" + c
        rep.append(dict(asset_id=a["asset_id"], name=a["name"], result="PASS", sha256=sha(c), geometry_fingerprint=(prints or {}).get(a["name"]) or fp(int(a["asset_id"][-4:]) * 10 + i)))
    files["status.csv"] = ("asset_id,name,status\n" + "".join(f"{a['asset_id']},{a['name']},{a['status']}\n" for a in assets)).encode()
    man = dict(schema="orra-batch-manifest/1", batch=name, units="m", materials=[dict(name="M_BM_A", tile_size_m=2, texture_px=4, textures={k: f"textures/T_BM_A_{k}.png" for k in ("BC", "N", "ORM")})], assets=assets)
    files["validation/validation_report.json"] = json.dumps(dict(assets=rep)).encode(); files["manifest.json"] = json.dumps(man, indent=1).encode()
    if edit: edit(files)
    for k, v in files.items():
        if k in drop: continue
        p = d / k; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(v)
    return str(d)


class Base(unittest.TestCase):
    def setUp(s): s.t = tempfile.mkdtemp(prefix="orra_l_"); s.addCleanup(shutil.rmtree, s.t, True)
    def check(s, *b): return L.Checker(list(b), CAT).run()
    def codes(s, r, level=None): return {f["code"] for f in r["findings"] if level in (None, f["level"])}
    def has(s, r, level, code, text=""): s.assertTrue(any(f["level"] == level and f["code"] == code and text in f["message"] + f["subject"] for f in r["findings"]), json.dumps(r["findings"], indent=1))


class Catalog(unittest.TestCase):
    def test_catalog_is_complete(s): s.assertEqual((len(CAT), CAT["ORRA-0601"]["family_id"], CAT["ORRA-0601"]["variant_id"]), (3000, "F101", "V2"))


class Clean(Base):
    def test_two_clean_batches(s):
        a = batch(s.t, "Batch_001", [asset("ORRA-0101", "Cobble_A"), asset("ORRA-0101", "Cobble_B", "alternate"), asset("ORRA-0107", "Curb"), asset("ORRA-0107", "CurbStraight", "companion")]); b = batch(s.t, "Batch_002", [asset("ORRA-0121", "Cliff")])
        before = {str(p): p.read_bytes() for p in Path(s.t).rglob("*") if p.is_file()}; r = s.check(a, b)
        s.assertEqual([f for f in r["findings"] if f["level"] != "INFO"], []); s.has(r, "INFO", "shared_copy", "T_BM_A_BC.png"); p = r["progress"]
        s.assertEqual((p["completed"], p["completed_ids"], p["by_priority"]["P1_Map_Core"]["completed"]), (3, ["ORRA-0101", "ORRA-0107", "ORRA-0121"], 3))
        s.assertEqual(p["next_p1"][0]["asset_id"], "ORRA-0001"); s.assertNotIn("ORRA-0101", [x["asset_id"] for x in p["next_p1"]]); s.assertEqual(p["p1_remaining"], 477)
        s.assertEqual(before, {str(p): p.read_bytes() for p in Path(s.t).rglob("*") if p.is_file()})
        if KEEP: L.write_reports(str(HERE / "examples/synthetic_clean"), r, LABEL)

    def test_cli_expands_folder_and_exit_codes(s):
        batch(s.t, "Batch_001", [asset("ORRA-0101", "Cobble")]); s.assertEqual(L.main([s.t, "--out", s.t + "/r"]), 0); s.assertTrue(os.path.isfile(s.t + "/r/manifest_check.json"))
        batch(s.t, "Batch_002", [asset("ORRA-0101", "Cobble")]); s.assertEqual(L.main([s.t, "--out", s.t + "/r"]), 1); s.assertEqual(L.main([s.t + "/r"]), 2)

    def test_rerun_ignores_its_own_reports(s):
        a = batch(s.t, "Batch_001", [asset("ORRA-0101", "Cobble")]); L.main([a]); n = s.check(a)["summary"]["files"]; L.main([a]); s.assertEqual(n, s.check(a)["summary"]["files"])


class Flaws(Base):
    def one(s, *a, **k): return s.check(batch(s.t, "Batch_001", list(a) or [asset("ORRA-0101", "Cobble")], **k))
    def test_unknown_id(s): s.has(s.one(asset("ORRA-9999", "Nope")), "FAIL", "id_not_in_catalog")
    def test_catalog_fields(s):
        for k in L.CATALOG_FIELDS: s.has(s.one(asset("ORRA-0101", "Cobble", **{k: "wrong"})), "FAIL", "catalog_mismatch", k)
    def test_name_format(s): s.has(s.one(asset("ORRA-0101", "Cobble", name="SM_Cobble")), "FAIL", "name_format")
    def test_two_primaries(s): s.has(s.one(asset("ORRA-0101", "A"), asset("ORRA-0101", "B")), "FAIL", "primary_repeated")
    def test_two_primaries_across_batches(s): s.has(s.check(batch(s.t, "Batch_001", [asset("ORRA-0101", "A")]), batch(s.t, "Batch_002", [asset("ORRA-0101", "B")])), "FAIL", "primary_repeated")
    def test_no_primary(s): s.has(s.one(asset("ORRA-0101", "A", "alternate")), "WARN", "primary_missing")
    def test_primary_in_another_batch(s):
        r = L.Checker([str(batch(s.t, "Batch_009", [asset("ORRA-0101", "A", "alternate")]))], CAT, 5, {"ORRA-0101": "Batch_001"}).run(); s.assertIn(("INFO", "primary_elsewhere"), {(f["level"], f["code"]) for f in r["findings"]}); s.assertNotIn("primary_missing", {f["code"] for f in r["findings"]})
    def test_name_collision_across_batches(s): s.has(s.check(batch(s.t, "Batch_001", [asset("ORRA-0101", "A")]), batch(s.t, "Batch_002", [asset("ORRA-0102", "B")], tex=b"other pixels")), "FAIL", "name_collision", "T_BM_A_BC.png")
    def test_exact_duplicate_mesh(s): s.has(s.one(asset("ORRA-0101", "A"), asset("ORRA-0102", "B"), edit=lambda f: f.update({"meshes/ORRA-0102_B.fbx": f["meshes/ORRA-0101_A.fbx"]})), "FAIL", "duplicate_file")
    def test_missing_provenance(s): s.has(s.one(asset("ORRA-0101", "A", provenance=" ")), "FAIL", "provenance_missing")
    def test_external_source_without_licence(s): s.has(s.one(asset("ORRA-0101", "A", provenance="from https://example.org/rock")), "WARN", "licence_unclear")
    def test_missing_licence_folder(s): s.has(s.one(drop=("licences/PROVENANCE.md",)), "FAIL", "licence_missing")
    def test_listed_but_missing(s): s.has(s.one(drop=("textures/T_BM_A_N.png",)), "FAIL", "file_missing", "T_BM_A_N")
    def test_wrong_letter_case(s): s.has(s.one(edit=lambda f: f.update({"textures/t_bm_a_n.png": f.pop("textures/T_BM_A_N.png")})), "FAIL", "file_missing", "letter case")
    def test_on_disk_but_unlisted(s): s.has(s.one(edit=lambda f: f.update({"meshes/Stray.fbx": b"stray"})), "WARN", "file_unlisted", "Stray")
    def test_absolute_path(s): a = asset("ORRA-0101", "A"); a["files"]["fbx"] = "../up/A.fbx"; s.has(s.one(a), "FAIL", "path_not_portable")
    def test_unknown_material(s): s.has(s.one(asset("ORRA-0101", "A", material_slots=["M_BM_Z"])), "FAIL", "material_unknown")
    def test_status_csv_disagrees(s): s.has(s.one(edit=lambda f: f.update({"status.csv": b"asset_id,name,status\nORRA-0101,ORRA-0101_Cobble,failed\n"})), "WARN", "status_csv")
    def test_claim_without_report(s):
        r = s.one(drop=("validation/validation_report.json",)); s.has(r, "FAIL", "claim_unsupported"); s.assertEqual((r["progress"]["completed"], r["progress"]["made_not_validated"]), (0, 1))
    def test_stale_report(s): r = s.one(edit=lambda f: f.update({"meshes/ORRA-0101_Cobble.fbx": b"edited later"})); s.has(r, "FAIL", "report_stale"); s.assertEqual(r["progress"]["completed"], 0)
    def test_generated_is_not_completed(s): r = s.one(asset("ORRA-0101", "A", status="generated")); s.assertEqual((r["progress"]["completed"], r["progress"]["made_not_validated"], r["summary"]["FAIL"]), (0, 1, 0))
    def geo(s, **o): g = fp(5); h = copy.deepcopy(g); h.update(hash="other", **o); return s.one(asset("ORRA-0101", "A"), asset("ORRA-0102", "B"), prints={"ORRA-0101_A": g, "ORRA-0102_B": h})
    def test_repeated_geometry(s): s.has(s.geo(area_m2=6.0001), "FAIL", "repeated_geometry", "same mesh")
    def test_scaled_copy(s): s.has(s.geo(area_m2=24.0, dims_m=[12, 2, .4], moments=[20.4, .4, .04, 0, 0, 0]), "WARN", "repeated_geometry", "scaled")
    def boards(s, k2="material_sample", m2=("M_BM_B",)):
        g = fp(5); return s.one(asset("ORRA-0101", "A", kind="material_sample"), asset("ORRA-0102", "B", kind=k2, material_slots=list(m2)), prints={"ORRA-0101_A": g, "ORRA-0102_B": copy.deepcopy(g)})
    def test_sample_boards_may_share_a_shape(s): r = s.boards(); s.assertNotIn("repeated_geometry", s.codes(r)); s.has(r, "INFO", "shared_sample_mesh")
    def test_a_model_may_not_hide_behind_a_sample_board(s): s.has(s.boards(k2="static_mesh"), "FAIL", "repeated_geometry")
    def test_two_boards_with_the_same_material_still_fail(s): s.has(s.boards(m2=("M_BM_A",)), "FAIL", "repeated_geometry")
    def test_same_counts_but_different_shape(s): s.assertNotIn("repeated_geometry", s.codes(s.geo(area_m2=9.0, shape=[.2, .3, .5, 3.0])))

    def test_example_with_many_flaws(s):
        g = fp(3); a = batch(s.t, "Batch_001", [asset("ORRA-0101", "A"), asset("ORRA-0102", "B", provenance=""), asset("ORRA-0103", "C", priority="P2_Map_Variation")], prints={"ORRA-0101_A": g, "ORRA-0102_B": g})
        b = batch(s.t, "Batch_002", [asset("ORRA-0101", "A2"), asset("ORRA-9999", "X")], tex=b"other", drop=("licences/PROVENANCE.md",)); r = s.check(a, b)
        s.assertTrue({"primary_repeated", "id_not_in_catalog", "catalog_mismatch", "provenance_missing", "licence_missing", "name_collision", "repeated_geometry"} <= s.codes(r, "FAIL"), s.codes(r))
        if KEEP: L.write_reports(str(HERE / "examples/synthetic_flawed"), r, LABEL)


if __name__ == "__main__": unittest.main(verbosity=2)
