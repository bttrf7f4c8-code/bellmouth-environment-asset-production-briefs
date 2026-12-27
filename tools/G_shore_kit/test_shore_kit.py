#!/usr/bin/env python3
"""Tests of the shore kit:   python tools/G_shore_kit/test_shore_kit.py      (needs bpy, about two minutes)"""
import copy, json, os, struct, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(os.path.dirname(HERE), "placement")]; sys.dont_write_bytecode = True
import bpy, numpy as np
import shore_kit as SK, shore_mesh as M, orra_place as O

SMALL = dict(name="small", seed=3, mask_step=.5, runs=[dict(id="brook", at=[0, 0, 0], yaw=0, pieces=["0641_Rill_TurfBanks", dict(gap=dict(length=4, fall=.06, turn=20)), "0141_StreamBedStraight"])], land=dict(box=[1, -6, 10, 8], rise=.05), debris=["bank_grass", "stones"])


def read(path, mode="rb"):
    with open(path, mode) as f: return f.read()
def build(spec, folder): bpy.ops.wm.read_factory_settings(use_empty=True); s = SK.Shore(copy.deepcopy(spec), folder); D = s.go(); return s, dict(D, placements=json.loads(read(os.path.join(folder, "layout.json")))["placements"])
def with_run(*pieces): q = copy.deepcopy(SMALL); q["runs"][0]["pieces"] = list(pieces); return q
def state(D, word): return next(c["ok"] for c in D["checks"] if word in c["check"])


class Shore(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.dir = tempfile.TemporaryDirectory(); cls.s, cls.D = build(SMALL, cls.dir.name)
    def at(self, f): return os.path.join(self.dir.name, f)
    @classmethod
    def tearDownClass(cls): cls.dir.cleanup()
    def test_small_shore_passes(self): self.assertTrue(self.D["passed"], [c for c in self.D["checks"] if not c["ok"]])
    def test_end_rows_are_the_neighbours_own_points(self):
        k = self.s.K; A = k.section(self.s.P.find("0641_Rill_TurfBanks"), "downstream", False, level=-.14); B = k.section(self.s.P.find("0141_StreamBedStraight"), "upstream", True, level=-.18); g = M.loft(A, B, 5., 30., .4, .1, 9); V = np.concatenate([np.asarray(v).reshape(-1, 3) for v in g["ground"].V]) if hasattr(g["ground"], "V") else None
        for S, f in ((A, lambda u, z: (0., u, z)),):
            for u, z in zip(S.u, S.z): self.assertLess(np.abs(np.array([p for p, _ in g["seam"]]) - f(u, z)).sum(1).min(), 1e-6)
        self.assertAlmostEqual(g["level"][0] - g["level"][1], .1, places=6); self.assertEqual(g["end"][1], 30.)
    def test_same_spec_same_result(self):
        with tempfile.TemporaryDirectory() as t:
            s, D = build(SMALL, t); self.assertEqual(json.dumps(D["placements"]), json.dumps(self.D["placements"]))
            for f in ("placements.csv", "water.json", "ground.json", "masks/height.png", "masks/shore_masks.png", "debris.csv"): self.assertEqual(read(os.path.join(t, f)), read(self.at(f)), f)
            self.assertTrue(np.array_equal(s.landmesh[0], self.s.landmesh[0]))
    def test_other_seed_other_banks(self):
        q = copy.deepcopy(SMALL); q["seed"] = 4
        with tempfile.TemporaryDirectory() as t: s, D = build(q, t); self.assertTrue(D["passed"]); self.assertNotEqual(read(os.path.join(t, "debris.csv")), read(self.at("debris.csv")))
    def test_pieces_that_do_not_fit_are_reported(self):
        with tempfile.TemporaryDirectory() as t: _, D = build(with_run("0641_Rill_TurfBanks", "0141_StreamBedStraight"), t); self.assertFalse(state(D, "same end section")); self.assertFalse(D["passed"])
    def test_step_in_the_water_is_reported(self):
        P = O.Pieces(); low = next(p.name for p in P.values() if p.number == 2141 and "Water" not in p.short and "Sheet" not in p.short); high = next(p.name for p in P.values() if p.number == 1641 and "Water" not in p.short and "Sheet" not in p.short)
        with tempfile.TemporaryDirectory() as t: _, D = build(with_run(high, low), t); self.assertFalse(state(D, "water is level"))
    def test_masks_match_their_description(self):
        m = json.loads(read(self.at("masks/masks.json"))); w, h = struct.unpack(">II", read(self.at("masks/height.png"))[16:24]); self.assertEqual([w, h], m["size"]); self.assertAlmostEqual((m["x_m"][1] - m["x_m"][0]) / m["metres_per_pixel"], w); self.assertEqual(m["ue_y_cm"], [-m["y_m"][1] * 100, -m["y_m"][0] * 100])
    def test_run_that_stops_inside_is_reported(self):
        q = copy.deepcopy(SMALL); q["land"]["box"] = [-1, -6, 11, 8]
        with tempfile.TemporaryDirectory() as t:
            s, D = build(q, t); bad = [c["check"] for c in D["checks"] if not c["ok"]]; self.assertFalse(D["passed"])
            self.assertIn("every run leaves the site or ends in a head piece", bad); self.assertIn("no opening along the edge of the land", bad)
    def test_tinted_ground_is_ground(self):
        """2641 has wet silt and peat (tinted materials) in its bed: its ends must still be as wide as those of 0141."""
        P = O.Pieces()
        for link in ("upstream", "downstream"):
            a, b = (M.Kit(P, self.dir.name).section(P.find(n), link, link == "upstream", level=0.) for n in ("0141_StreamBedStraight", "2641_StreamGreen_SedgeBanks"))
            self.assertAlmostEqual(np.ptp(a.u), np.ptp(b.u), 2)
    def test_water_data(self):
        q = json.loads(read(self.at("water.json"))); P = q["water"][0]["points"]; z = [p["level_m"] for p in P]; self.assertGreater(len(P), 4); self.assertTrue(all(a >= b - 1e-6 for a, b in zip(z, z[1:]))); self.assertTrue(all(.3 < p["width_m"] < 4 and 0 < p["depth_m"] < 1 for p in P)); self.assertTrue(all(v["use"] == "wading" for v in q["volumes"]))
    def test_debris_keeps_off_the_paths(self):
        q = copy.deepcopy(SMALL); q["keep_clear"] = [dict(name="path", line=[[0, 3.5], [10, 6]], width=1.6)]
        with tempfile.TemporaryDirectory() as t:
            _, D = build(q, t)
            for r in D["placements"]:
                if r["group"] in ("plant", "debris"): self.assertGreater(SK.G.to_line((r["x_m"], r["y_m"]), [[0, 3.5], [10, 6]]), .8)
    def test_unknown_piece_is_refused(self):
        with tempfile.TemporaryDirectory() as t, self.assertRaises(KeyError): build(with_run("9999_Nothing"), t)


if __name__ == "__main__": unittest.main()
