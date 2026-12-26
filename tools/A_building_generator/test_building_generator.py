#!/usr/bin/env python3
"""Automated checks for Tool A. Run:  python test_building_generator.py   (needs numpy + bpy, or: blender -b --factory-startup -P test_building_generator.py)
Every example spec is built once and measured on the finished mesh, not on the numbers the spec asked for."""
import copy, glob, hashlib, json, os, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.argv = sys.argv[:1]
from building_generator import *
import coplanar, facecheck

SPECS = sorted(glob.glob(os.path.join(HERE, "specs", "*.json"))); CACHE = {}
def built(p):
    if p not in CACHE: c, i = build(p); V, F, *_ = c.b.arrays(); CACHE[p] = (c, i, V, np.concatenate([F[:, :3], F[F[:, 3] >= 0][:, [0, 2, 3]]]))
    return CACHE[p]
def digest(ctx): h = hashlib.sha256(); [h.update(np.round(a, 6).tobytes()) for a in ctx.b.arrays()]; return h.hexdigest()

def tri_hits_box(V, T, lo, hi):
    """Indices of triangles that really cut the box (clipping, not just bounding boxes)."""
    P = V[T]; c = np.flatnonzero((P.min(1) < hi).all(1) & (P.max(1) > lo).all(1)); out = []
    for i in c:
        q = P[i]
        for ax in range(3):
            for s, lim in ((1, hi[ax]), (-1, -lo[ax])):
                d = q[:, ax] * s - lim; n = []
                for k in range(len(q)):
                    a, b, da, db = q[k], q[(k + 1) % len(q)], d[k], d[(k + 1) % len(q)]
                    if da <= 0: n.append(a)
                    if da * db < 0: n.append(a + (b - a) * da / (da - db))
                q = np.array(n)
                if len(q) < 3: break
            if len(q) < 3: break
        if len(q) >= 3: out.append(i)
    return out

def hull_planes(pts):
    bm = bmesh.new(); [bm.verts.new(p) for p in pts]; bmesh.ops.convex_hull(bm, input=bm.verts[:]); bm.normal_update(); c = np.mean([v.co[:] for v in bm.verts], 0); N, D = [], []
    for f in bm.faces:
        n = np.array(f.normal); d = n @ np.array(f.verts[0].co)
        if n @ c > d: n, d = -n, -d
        N.append(n); D.append(d)
    bm.free(); return np.array(N), np.array(D)

def heights(V, T, xy):
    """All surface heights above each plan point (vertical ray against every triangle)."""
    P = V[T]; a, b, c = P[:, 0], P[:, 1], P[:, 2]; det = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (c[:, 0] - a[:, 0]) * (b[:, 1] - a[:, 1]); ok = np.abs(det) > 1e-10; a, b, c, det = a[ok], b[ok], c[ok], det[ok]; out = []
    for x, y in xy: u = ((x - a[:, 0]) * (c[:, 1] - a[:, 1]) - (c[:, 0] - a[:, 0]) * (y - a[:, 1])) / det; v = ((b[:, 0] - a[:, 0]) * (y - a[:, 1]) - (x - a[:, 0]) * (b[:, 1] - a[:, 1])) / det; m = (u >= 0) & (v >= 0) & (u + v <= 1); out.append(a[m, 2] + u[m] * (b[m, 2] - a[m, 2]) + v[m] * (c[m, 2] - a[m, 2]))
    return out

class Examples(unittest.TestCase):
    """Each test looks at every example and reports all findings together."""
    def each(self): return [(os.path.basename(p)[:-5], *built(p)) for p in SPECS]
    def none(self, L): self.assertFalse(L, "\n  " + "\n  ".join(L[:60]))
    def test_at_least_ten_distinct(self):
        self.assertGreaterEqual(len(SPECS), 10); self.assertEqual(len({digest(built(p)[0]) for p in SPECS}), len(SPECS))
    def test_mesh_is_finite(self): self.none([n for n, c, i, V, T in self.each() if not np.isfinite(V).all() or len(T) < 5000])
    def test_passages_are_open(self):
        """No triangle and no collision hull may reach into the clear volume of a door, arch or partition opening."""
        bad = []
        for n, c, i, V, T in self.each():
            H = [hull_planes(h) for h in c.hulls]
            if i["enterable"] and not c.clear: bad.append(f"{n}: enterable without an open door")
            for name, lo, hi in c.clear:
                lo, hi = np.array(lo) + .012, np.array(hi) - .012; k = tri_hits_box(V, T, lo, hi)
                if k: q = V[T[k]].reshape(-1, 3); bad.append(f"{n}/{name}: {len(k)} triangles in the opening, between {np.round(q.min(0), 2)} and {np.round(q.max(0), 2)}; opening {np.round(lo, 2)} to {np.round(hi, 2)}")
                S = np.stack(np.meshgrid(*[np.linspace(a, b, 5) for a, b in zip(lo, hi)]), -1).reshape(-1, 3)
                for q, (N, D) in enumerate(H):
                    if ((S @ N.T) < D - .004).all(1).any(): h = np.array(c.hulls[q]); bad.append(f"{n}/{name}: hull {q} from {np.round(h.min(0), 2)} to {np.round(h.max(0), 2)} blocks the opening")
        self.none(bad)
    def test_clear_size(self): self.none([f"{n}/{m}: {np.round(np.array(hi) - lo, 2)}" for n, c, i, V, T in self.each() for m, lo, hi in c.clear if hi[2] - lo[2] < 2.03 or min(hi[0] - lo[0], hi[1] - lo[1]) < .30 or max(hi[0] - lo[0], hi[1] - lo[1]) < .93])
    def test_wall_thickness(self):
        """Outer skin on the wall line, inner skin one wall thickness behind it."""
        bad = []
        for n, c, i, V, T in self.each():
            for w in i["walls"]:
                O, R = w["frame"]; q = (V - O) @ R; m = (q[:, 0] > .4) & (q[:, 0] < w["L"] - .4) & (q[:, 1] > w["z"][0] - .01) & (q[:, 1] < w["z"][1] + .01); d = q[m, 2]; k = f"{n} {w['wing']}.{w['side']}{w['floor']}"
                if not (np.abs(d) < .045).any(): bad.append(k + ": no outer skin")
                if i["enterable"] and not (np.abs(d + w["t"]) < .02).any(): bad.append(f"{k}: no inner skin at {w['t']} m")
        self.none(bad)
    def test_floor_heights(self):
        bad = []
        for n, c, i, V, T in self.each():
            for f in i["floors"] if i["enterable"] else []:
                if i["wings"][f["wing"]].get("open_floors") and f["k"]: continue
                x0, x1, y0, y1 = f["inner"]; r = np.random.default_rng(1); hit = np.mean([len(h) and np.abs(h - f["z"]).min() < .02 for h in heights(V, T, np.c_[r.uniform(x0 + .3, x1 - .3, 40), r.uniform(y0 + .3, y1 - .3, 40)])])
                if hit < .55: bad.append(f"{n} {f['wing']} floor {f['k']}: only {hit:.0%} of the plan has a walking surface at z = {f['z']}")
        self.none(bad)
    def test_roof_covers_footprint(self):
        bad = []
        for n, c, i, V, T in self.each():
            for k, r in i["roofs"].items():
                x0, x1, y0, y1 = r["rect"]; o = r["overhang"]; g = np.stack(np.meshgrid(np.linspace(x0 - o["W"], x1 + o["E"], 9), np.linspace(y0 - o["S"], y1 + o["N"], 9)), -1).reshape(-1, 2); top = np.array([h.max() if len(h) else -9 for h in heights(V, T, g)]); low = top < r["eave"] - .15
                if low.any(): bad.append(f"{n} {k} ({r['style']}): open at {np.round(g[low][:4], 2).tolist()}")
        self.none(bad)
    def test_nothing_pokes_through_the_roof(self):
        """No timber (truss, rafter, floor, partition) above the covering, apart from what belongs up there."""
        bad = []
        for n, c, i, V, T in self.each():
            Vm, F, _, _, M = c.b.arrays(); use = np.zeros(len(Vm), bool); use[np.unique(F[np.isin(M, [k for k, m in enumerate(c.b.mats) if m == TIMBER])].clip(0))] = True
            for f in i["spec"]["features"]:
                if f["type"] in ("turret", "chimney"): use &= np.abs(Vm[:, :2] - (f["x"], f["y"])).max(1) > f.get("size", 1.5) * .75
            for k, pl in i.get("planes", {}).items():
                if not pl: continue
                x0, x1, y0, y1 = i["roofs"][k]["rect"]; a_ = i["wings"][k]["attach"]; e = {s: .8 if s in a_ else .3 for s in SIDES}; m = use & (Vm[:, 0] > x0 + e["W"]) & (Vm[:, 0] < x1 - e["E"]) & (Vm[:, 1] > y0 + e["S"]) & (Vm[:, 1] < y1 - e["N"]); top = np.min([p.O[2] + ((Vm[m, :2] - p.O[:2]) @ p.u) * p.t + .055 / p.c for p in pl], 0); over = Vm[m, 2] - top; shingle = .06 if i["wings"][k]["roof"]["cover"] == "shingle" else .0
                if (over > .10 + shingle).any(): q = np.argmax(over); bad.append(f"{n} {k}: timber {over[q]:.2f} m above the roof at {np.round(Vm[m][q], 2)}")
        self.none(bad)
    def test_stairs(self):
        bad = []
        for n, c, i, V, T in self.each():
            S = list(i.get("stairs", [])) + [dict(rise=i["wings"][f["wing"]]["storey"] / stair_dims(i["wings"][f["wing"]]["storey"], .27, f.get("rise", .175))[0], tread=f.get("tread", .27)) for f in i["spec"]["features"] if f["type"] == "inner_stair"]; bad += [f"{n}: riser {s['rise']:.3f}, tread {s['tread']:.3f}" for s in S if not (.155 <= s["rise"] <= .195 and .235 <= s["tread"] <= .32 and .60 <= 2 * s["rise"] + s["tread"] <= .68)]
        self.none(bad)
    def test_hulls_are_solids(self): self.none([f"{n} hull {k}: {np.round(np.ptp(np.array(h), 0), 4)}" for n, c, i, V, T in self.each() for k, h in enumerate(c.hulls) if np.ptp(np.array(h), 0).min() < .004])

class Repeatable(unittest.TestCase):
    def test_same_spec_same_mesh(self): p = SPECS[1]; self.assertEqual(digest(build(p)[0]), digest(build(p)[0]))
    def test_headroom_under_the_stair_opening(self):
        """Whatever the storey height, a 1.92 m tall body passes under the edge of the opening above the flight."""
        for H in np.arange(2.5, 4.01, .1):
            for rise in (.165, .175, .19):
                for tread in (.24, .27, .30): n, tr, run = stair_dims(H, tread, rise); a = stair_edge(H, n, tr); under = math.ceil((a + .20) / tr) * H / n; self.assertGreaterEqual(H - .2 - under, 1.92, f"storey {H:.1f}, riser {rise}, tread {tread}: edge at {a:.2f} m")
    def test_gable_against_a_gable_end(self):
        """A lower gable roof that meets the blind gable end of its neighbour stops at that wall (it once ran on for 40 m)."""
        g = dict(style="gable", axis="x", pitch_deg=40, cover="slate"); s = dict(name="join", seed=1, wings=[dict(name="a", x=0, y=0, w=7, d=5, storey=2.9, roof=dict(g)), dict(name="b", x=7, y=.5, w=4, d=4, storey=2.5, attach=["W"], roof=dict(g))], openings=[dict(type="door", side="S", u=2.0, w=1.15, h=2.25)])
        V = np.asarray(build(s)[0].b.arrays()[0]); self.assertGreater(V[:, 0].min(), -.6); self.assertLess(V[:, 0].max(), 11.8)
    def test_seed_changes_mesh(self): s = json.load(open(SPECS[1])); a = digest(build(s)[0]); s["seed"] += 1; self.assertNotEqual(a, digest(build(s)[0]))

class Rejects(unittest.TestCase):
    base = dict(name="t", wings=[dict(name="main", x=0, y=0, w=6, d=5, floors=2)], openings=[dict(type="door", side="S", u=1)], features=[])
    def bad(self, text, fn):
        s = copy.deepcopy(self.base); fn(s)
        with self.assertRaises(SpecError) as e: load_spec(s)
        self.assertIn(text, str(e.exception))
    def test_good_base(self): load_spec(self.base)
    def test_messages(self):
        o, w = (lambda s: s["openings"][0]), (lambda s: s["wings"][0])
        for text, fn in (("0.95 m minimum", lambda s: o(s).update(w=.9)), ("2.10 m minimum", lambda s: o(s).update(h=2.0)), ("clear at each corner", lambda s: o(s).update(u=5.5)), ("only 2 floor(s)", lambda s: o(s).update(floor=4)), ("unknown opening type", lambda s: o(s).update(type="portal")), ("needs side", lambda s: o(s).pop("side")),
            ("leave", lambda s: s["openings"].append(dict(type="window", side="S", u=2.2))), ("does not fit a", lambda s: s["openings"].append(dict(type="window", side="S", u=3.5, h=2.4))), ("too small to be a room", lambda s: w(s).update(w=1)), ("outside 2.4-6.0", lambda s: w(s).update(storey=9)), ("unknown wall style", lambda s: w(s).update(walls=["glass"])),
            ("clay tiles need", lambda s: w(s).update(roof=dict(cover="clay", pitch_deg=12))), ("stands in the stair", lambda s: s.update(enterable=True, features=s["features"] + [dict(type="inner_stair", x=.9, y=1.5, dir="+x", w=1., tread=.24), dict(type="chimney", x=1.6, y=1.9)])), ("unknown roof style", lambda s: w(s).update(roof=dict(style="onion"))), ("overlap in plan", lambda s: s["wings"].append(dict(x=3, y=2, w=6, d=5))), ("touches no other wing", lambda s: w(s).update(attach=["E"])), ("does not fit inside the walls", lambda s: s["features"].append(dict(type="inner_stair", x=4, y=1))),
            ("unknown feature", lambda s: s["features"].append(dict(type="moat"))), ("unknown spec keys", lambda s: s.update(colour="red")), ("unknown footprint shape", lambda s: (s.pop("wings"), s.update(footprint=dict(shape="star", w=9, d=9)))), ("ground heights", lambda s: s.update(ground=dict(front=-9)))):
            with self.subTest(message=text): self.bad(text, fn)
    def test_passage_minimum(self):
        s = dict(name="t", wings=[dict(name="main", x=0, y=0, w=6, d=6, floors=2, storey=3.2, recess=dict(S=1.5))], openings=[], features=[dict(type="arcade", side="S", n=5)])
        with self.assertRaises(SpecError) as e: build(s)
        self.assertIn("1.2 m passage minimum", str(e.exception))

class Surfaces(unittest.TestCase):
    """Faults that Blender's two-sided previews hide and a game engine shows."""
    def test_jambs_face_the_opening(self):
        c = Ctx(1); reveal(c, frame((0, 0, 0), (0, -1, 0)), dict(x0=1., x1=2., z0=0., z1=2.), .3, PLASTER); N = [np.cross(v[1] - v[0], v[2] - v[0]) for v in c.b.V]
        for n, want in zip(N, ((1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1))): np.testing.assert_allclose(n / np.linalg.norm(n), want, atol=1e-6)
    def test_no_turned_faces(self):
        for p in SPECS:
            c, i, V, T = built(p); F = c.b.arrays()[1]; M = c.b.arrays()[4]; M = np.concatenate([M, M[F[:, 3] >= 0]]); R = facecheck.faces(V, T, M, c.b.mats, 1500, 24)
            with self.subTest(spec=os.path.basename(p)): self.assertLess(sum(r[3] for r in R if r[0] == "turned") / 1.0, .35, [(r[1], r[2].tolist()) for r in R if r[0] == "turned"][:4])
    def test_stair_must_end_on_a_landing(self):
        for d, x, y, ok in (("+y", .35, 2.2, False), ("+y", .35, 1.5, True), ("-y", .35, 1.0, False), ("+x", 1.2, .35, False)):
            sp = dict(name="landing", wings=[dict(name="main", x=0, y=0, w=6, d=7, floors=2, storey=3., walls=["rubble", "rubble"], roof=dict(style="gable", axis="x", pitch_deg=35, cover="slate"))], features=[dict(type="inner_stair", x=x, y=y, dir=d, tread=.26)])
            if ok: load_spec(sp)
            else: self.assertRaisesRegex(Exception, "landing of at least", load_spec, sp)
    def test_overlap_finder_sees_a_known_fault(self):
        for tilt in (np.eye(3), rot("z", .4)):                      # exactly axis-aligned and turned: both must be found
            b = Buf(); [bx(b, (tilt @ np.array([0, 0, 0.]), tilt @ frame((0, 0, 0), (0, -1, 0))[1]), a, a + 1., 0, 1, -.2, 0, LIME, 1, r=0) for a in (0., .5)]; self.assertGreater(sum(o[0] for o in coplanar.overlaps(b)), .45)
    def test_no_flickering_overlaps(self):
        for p in SPECS:
            o = coplanar.overlaps(built(p)[0].b)
            with self.subTest(spec=os.path.basename(p)): self.assertLess(sum(q[0] for q in o), .05, [(round(q[0], 3), q[3].tolist()) for q in o[:4]])

class Export(unittest.TestCase):
    def test_fbx_axis_and_units(self):
        """Export, re-import: same size in metres, door side still faces -Y, one mesh plus its UCX hulls."""
        c, i, V, T = built(next(p for p in SPECS if "granary" in p)); bpy.ops.wm.read_factory_settings(use_empty=True); core_get, d = core.get_material, tempfile.mkdtemp()
        core.get_material = lambda n, t: bpy.data.materials.get(n) or bpy.data.materials.new(n); globals_ = core.to_mesh.__globals__; old = globals_["get_material"]; globals_["get_material"] = core.get_material
        try:
            me = to_mesh("T", c.b, d, (), SHARP); o = bpy.data.objects.new("T", me); bpy.context.scene.collection.objects.link(o); hs = []
            for k, h in enumerate(c.hulls): m = hull_mesh(f"UCX_T_{k:02d}", h); q = bpy.data.objects.new(m.name, m); bpy.context.scene.collection.objects.link(q); hs.append(q)
            export_fbx(f"{d}/t.fbx", [o] + hs)
        finally: core.get_material = core_get; globals_["get_material"] = old
        bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.wm.fbx_import(filepath=f"{d}/t.fbx"); bpy.context.view_layer.update(); obs = {o.name: o for o in bpy.data.objects if o.type == "MESH"}; self.assertEqual(len(obs), 1 + len(c.hulls)); t = obs["T"]; W = np.array([t.matrix_world @ v.co for v in t.data.vertices])
        np.testing.assert_allclose(W.min(0), V.min(0), atol=.002); np.testing.assert_allclose(W.max(0), V.max(0), atol=.002); self.assertLess(W[:, 1].min(), -1.0, "the steps must still be on the -Y side")

if __name__ == "__main__": unittest.main(argv=[sys.argv[0], "-v"])
