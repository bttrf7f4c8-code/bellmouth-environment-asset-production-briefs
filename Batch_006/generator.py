#!/usr/bin/env python3
"""ORRA Batch_006 - Road integration set: answers to the first Unreal test of Batch_001.

    python generator.py --previews
    blender -b --factory-startup -P generator.py -- --previews
Options: --only 2101,1610 or --only PitchRoad_1m_A   --skip-textures   --samples 40   --threads 2   --out DIR

* everything along a street is cut in 1.0 m pieces whose stones end on the joint, so a run can follow a slope piece by piece
* kerb, gutter and grate are one mesh; crossing ramps use the same kerb and gutter
* stone uses a calm material pair and a narrow brightness spread per stone
* the heavy bridges and stairs come back as light versions (roads_v1.py = first edition, used as a library)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from orra_core import *
import orra_core as _core
import roads_v1 as R1
from mathutils.bvhtree import BVHTree

CAT = "Roads, pathways and circulation"; KERB_H, KERB_W = .12, .16
CH_W, KD_W = .34, .50                  # gutter width, gutter + kerb width (same section as ORRA-0110 + ORRA-0107)

# ------------------------------------------------------------------ calm stone and joint maps
def tex_sett(out, n=1024):
    lo, mid, fine = fbm(n, 3, 3, 5, 611), fbm(n, 12, 12, 6, 612, .56), fbm(n, 150, 150, 2, 613); hi = fbm(n, 44, 44, 4, 614, .6)
    F1, _, I = worley(n, 120, 615); wx, wy = fbm(n, 60, 60, 3, 616) * .008, fbm(n, 60, 60, 3, 617) * .008; pit = sstep(.32, .10, warp(F1, wx, wy)) * (warp(I, wx, wy) > .84)
    H = lo * .9 + mid * 1.3 + hi * .7 + fine * .25 - pit * .6; t = np.clip(.5 + .40 * lo + .34 * mid + .22 * hi, 0, 1)
    rgb = ramp(t, [(0, (.360, .356, .343)), (.5, (.418, .412, .394)), (1, (.480, .472, .448))]) * (1 + fine * .07)[..., None]
    rgb = mix(rgb, col(.40, .365, .315), sstep(.15, .7, fbm(n, 5, 5, 4, 618)) * .22); rgb = mix(rgb, col(.31, .30, .28), pit * .35)
    finish(out, "SettCalm", 1.0, rgb, H, .74 + .07 * mid + .05 * pit)

def tex_joint(out, n=1024):
    lo, fine = fbm(n, 4, 4, 6, 621), fbm(n, 180, 180, 2, 622); H = lo * 4; ID = np.zeros((n, n), np.float32) - 1; H, ID = pebble_layer(n, 9000, 1.4, 4, 623, H, ID, .35); s = ID >= 0
    dust = ramp(np.clip(.5 + .5 * lo + .3 * fine, 0, 1), [(0, (.300, .291, .270)), (1, (.364, .353, .328))]); peb = ramp(np.clip(ID, 0, 1), [(0, (.315, .307, .286)), (1, (.400, .389, .362))])
    rgb = np.where(s[..., None], peb, dust); rgb = mix(rgb, col(.265, .285, .185), sstep(.05, .45, fbm(n, 5, 5, 5, 624)) * .45)
    finish(out, "JointCalm", 1.0, rgb, H * 1000 / n * .6 + fine * .25, np.where(s, .84, .93), ao_k=.7)

SETT, JOINT = register_material("M_BM_SettCalm", 1., tex_sett), register_material("M_BM_JointCalm", 1., tex_joint)

# ------------------------------------------------------------------ helpers
def calm(b, k=.35, grime=.8):
    """Narrow the per-stone brightness spread (vertex colour A) around its middle and soften cavity dirt."""
    return b.paint(lambda V, C: np.c_[C[:, :2], C[:, 2] * grime, .5 + (C[:, 3] - .5) * k])

def lean(fn, detail, k=.45):
    """First-edition asset at a lower tessellation, with the calm brightness spread."""
    def build(seed, **kw):
        set_detail(detail); d = fn(seed, **kw); set_detail(1.); calm(d["buf"], k); return d
    return build

CULL = set()
_to_mesh = _core.to_mesh
def to_mesh_culled(name, *a, **k):
    """Drops stone and timber faces that no ray can leave: they sit inside the masonry. Backing (grit) stays, so nothing becomes see-through."""
    me = _to_mesh(name, *a, **k)
    if name not in CULL: return me
    n0 = len(me.polygons); vs = [v.co.copy() for v in me.vertices]; tree = BVHTree.FromPolygons(vs, [p.vertices[:] for p in me.polygons]); keepm = {i for i, m in enumerate(me.materials) if m.name in (GRIT, JOINT, EARTH)}
    g = np.random.default_rng(6); D = g.normal(size=(40, 3)); D /= np.linalg.norm(D, axis=1)[:, None]; dirs = [Vector(d) for d in D]; bad = []
    for p in me.polygons:
        if p.material_index in keepm: continue
        nr = p.normal; c = p.center; e = [vs[i] for i in p.vertices]; m = [(a + q) / 2 for a, q in zip(e, e[1:] + e[:1])]; far = max((a - c).length for a in e); pts = [c] + [c.lerp(a, .93) for a in e + m] + [c.lerp(a, .5) for a in e + m]
        if far > .05: pts += [c.lerp(a, t) for a in e + m for t in (.25, .75)]          # large faces may peep out between two parts
        if not any(tree.ray_cast(q + nr * 4e-4, d if d.dot(nr) > 0 else -d, 12.)[0] is None for q in pts for d in dirs): bad.append(p.index)
    B_ = set(bad); near = {v for p in me.polygons if p.index not in B_ for v in p.vertices}; bad = [i for i in bad if not near.intersection(me.polygons[i].vertices)]      # safety margin: whatever touches a visible face stays
    if bad:
        bm = bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[bm.faces[i] for i in bad], context="FACES"); lv = [v for v in bm.verts if not v.link_faces]; bmesh.ops.delete(bm, geom=lv, context="VERTS") if lv else None; bm.to_mesh(me); bm.free(); me.update()
    print(f"  culled {len(bad)} of {n0} buried faces in {name}", flush=True); return me
_core.to_mesh = to_mesh_culled

def sett(b, poly, h, mat, sid, n=12, rr=.013, dome=.003, amp=.0018, moss=.15, wet=.08, tilt=.012, depth=.034, corner=.016):
    """Light paving stone: worn top, rounded shoulder, sides down into the joint; about 7 n triangles."""
    r = np.random.default_rng(sid); per = np.hypot(*(np.roll(poly, -1, 0) - poly).T).sum(); q = smooth_outline(poly, corner, per / n, 8); N = len(q); c = poly_centroid(poly); d = q - c; R = np.hypot(*d.T); e = d / R[:, None]; off = r.uniform(-50, 50, 3)
    R = R * (1 + .018 * noise3(np.c_[e * 1.6, 0 * R] + off, 3)); rr = min(rr, R.min() * .5); tx, ty = r.uniform(-tilt, tilt, 2)
    rings = [(R, -depth, R + depth, 1.), (R, -rr, R + .6 * rr, .8), (R - .32 * rr, -.28 * rr, R - .1 * rr, .35), (R - rr, 0., R - rr, .08)]
    V = np.vstack([np.c_[c + e * rad[:, None], np.full(N, z)] for rad, z, _, _ in rings] + [[[*c, dome]]]); L = np.vstack([e * l[:, None] for _, _, l, _ in rings] + [[[0, 0]]]); cav = np.r_[np.repeat([q_[3] for q_ in rings], N), .03]; Vn = V - [*c, 0]
    nz = noise3(Vn * 17 + off, 1) + .4 * noise3(Vn * 41 + off, 2); V[:, 2] += nz * amp * (V[:, 2] > -rr * .9) + (Vn[:, 0] * tx + Vn[:, 1] * ty) + h; I = np.arange(4 * N).reshape(4, N); F = [np.stack([I[k], np.roll(I[k], -1), np.roll(I[k + 1], -1), I[k + 1]], 1) for k in range(3)] + [np.stack([I[3], np.roll(I[3], -1), np.full(N, 4 * N), np.full(N, -1)], 1)]; F = np.vstack(F)
    a = r.uniform(0, 6.283); uv = (L @ np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]])) / TILE_M[mat] + r.random(2)
    C = np.stack([np.full(len(V), wet), np.clip(moss * (.25 + cav) + .2 * moss * noise3(Vn * 14 + off, 7), 0, 1), np.clip(cav * .75 + .08 * noise3(Vn * 9 + off, 8), 0, 1), np.full(len(V), r.random())], 1); b.add(V, F, uv[np.where(F >= 0, F, 0)], np.clip(C, 0, 1), mat)

def und(X, Y, seed): return .0045 * fbm3(np.stack([np.ravel(X) * 1.9, np.ravel(Y) * 1.3, 0 * np.ravel(X) + seed % 97], 1), 63, 2).reshape(np.shape(X)) * np.sin(np.pi * np.clip(X, 0, 1))      # zero at both joints

def bed(b, L, y0, y1, seed, z=-.0125, skirt=.22):
    field(b, 0, L, y0, y1, .125, lambda X, Y: z + und(X, Y, seed), JOINT, lambda X, Y, Z: np.stack([0 * X + .12, .28 + .5 * fbm3(np.stack([X.ravel() * 3, Y.ravel() * 3, 0 * X.ravel() + 3], 1), seed % 911, 2).reshape(X.shape), 0 * X + .35, 0 * X + .5], -1), skirt=skirt)

def rows(b, x0, x1, n, W, seed, lo, hi, mat=SETT, **k):
    """n courses across the road between x0 and x1; every stone ends on the course line and on the road edge."""
    w = (x1 - x0) / n
    for i in range(n):
        y = -W / 2
        for j, l in enumerate(split_len(W, lo, hi, np.random.default_rng(key_seed(seed, "row", i)))):
            sid = key_seed(seed, i, j); r = np.random.default_rng(sid); p = inset_poly(rect(x0 + i * w, x0 + (i + 1) * w, y, y + l), r.uniform(.0025, .0050)); cx, cy = poly_centroid(p); sett(b, p, float(und(np.array([cx]), np.array([cy]), seed)[0]) + r.uniform(-.0025, .0025), mat, sid, moss=.34 if r.random() < .18 else .10, wet=.10, **k); y += l

ROAD_CON = [("start", (0, 0, 0), (-1, 0, 0)), ("end", (1, 0, 0), (1, 0, 0))]
PITCH = "Pitch it about its own pivot (start joint at road level) and put the next piece at its end point. Up to 5 degrees between two pieces: the road surface stays closed, kerb and pavement joints 0.12 m higher open or close by at most 11 mm."

# ------------------------------------------------------------------ 2101 pitchable road, 2103 pitchable crossing
def pitch_road(seed, W=4., var=0):
    b = Buf(); s = key_seed(seed, var); bed(b, 1., -W / 2, W / 2, s); rows(b, 0, 1, 9, W, s, .15, .235); calm(b)
    return dict(buf=b, hulls=[box_hull(0, 1, -W / 2, W / 2, -.22, 0)], module=(1, W, 0), tiles=("x",), pivot="start joint on the centre line, z = 0 at the walking surface", connections=ROAD_CON + [("left edge", (.5, W / 2, 0), (0, 1, 0)), ("right edge", (.5, -W / 2, 0), (0, -1, 0))], view=dict(ground_z=-.05, fill=.62, az=-168, eye=1.9), close=dict(at=(.5, 0, 0), dist=1.5),
        notes="Nine courses across the road, no stone crosses a joint. " + PITCH + " A, B and C can follow each other in any order. Butts against ORRA-0101 tiles at x = +/-2 m.")

def flags(b, x0, x1, n, W, seed, lo, hi, tag):
    w = (x1 - x0) / n; polys = []
    for i in range(n):
        y = -W / 2
        for j, l in enumerate(split_len(W, lo, hi, np.random.default_rng(key_seed(seed, tag, i)))): polys.append((rect(x0 + i * w, x0 + (i + 1) * w, y, y + l), key_seed(seed, tag, i, j))); y += l
    R1.lay_slabs(b, polys, thick=.05, joint=.009, moss=.14, wet=.10, rr=.009, chips=.007, amp=.0022)

def crossing_road(seed, W=4., edge=False):
    b = Buf(); s = key_seed(seed, "edge" if edge else "walk"); bed(b, 1., -W / 2, W / 2, s); set_detail(.7)
    if edge: flags(b, 0, .20, 1, W, s, .46, .80, "e"); rows(b, .20, 1., 7, W, s, .15, .235)
    else: flags(b, 0, 1, 3, W, s, .44, .78, "w")
    set_detail(1.); calm(b); what = "Edge piece: pale stone edging at the start, then road courses. Use it at the start of a crossing, and turned by 180 degrees at the end." if edge else "Pale flagged walking strip. Repeat it for a wider crossing."
    return dict(buf=b, hulls=[box_hull(0, 1, -W / 2, W / 2, -.22, 0)], module=(1, W, 0), tiles=("x",), pivot="start joint on the centre line, z = 0 at the road surface; people cross along Y", connections=ROAD_CON + [("walk left", (.5, W / 2, 0), (0, 1, 0)), ("walk right", (.5, -W / 2, 0), (0, -1, 0))], view=dict(ground_z=-.05, fill=.62, az=-168, eye=1.9), close=dict(at=(.5, 0, 0), dist=1.5), notes=what + " " + PITCH)

def pitch_pave(seed, var=0):
    b = Buf(); s = key_seed(seed, var); set_detail(.7); field(b, 0, 1, 0, 2, .125, lambda X, Y: 0 * X - .017, JOINT, lambda X, Y, Z: np.stack([0 * X + .1, .35 + 0 * X, 0 * X + .35, 0 * X + .5], -1), skirt=.24); r = np.random.default_rng(s); hs = split_len(2., .28, .44, r); y = 0; polys = []
    for i, h in enumerate(hs):
        x = 0
        for j, l in enumerate(split_len(1., .38, .62, np.random.default_rng(key_seed(s, i))) if (i + var) % 3 else [1.]): polys.append((rect(x, x + l, y, y + h), key_seed(s, i, j))); x += l
        y += h
    R1.lay_slabs(b, polys, thick=.05, joint=.009, moss=.16, chips=.007, amp=.0022); set_detail(1.); calm(b)
    return dict(buf=b, hulls=[box_hull(0, 1, 0, 2, -.24, 0)], module=(1, 2, 0), tiles=("x",), pivot="start joint on the kerb side (y = 0), z = 0 at the walking surface; place it at y = 0.5, z = 0.12 of a KerbDrain piece", connections=ROAD_CON + [("kerb", (.5, 0, 0), (0, -1, 0)), ("house side", (.5, 2, 0), (0, 1, 0))], view=dict(ground_z=-.05, fill=.8, az=-150, eye=1.6), close=dict(at=(.5, 1., 0), dist=1.5), notes="Pavement that follows the slope with the road. In a run it keeps the pitch of its road piece. A and B can follow each other in any order. " + PITCH)

# ------------------------------------------------------------------ 0101 calm cobbles
def same_start(p):
    """The two copies of a stone on opposite tile edges can list their corners from a different one. Start both at the same corner, so the coarse outline is sampled alike."""
    p = p[np.hypot(*(p - np.roll(p, 1, 0)).T) > 1e-5]; return np.roll(p, -int(np.argmax(np.round((p - poly_centroid(p)) @ np.array([.8, .37]), 6))), 0)

def calm_cobble(seed, var=None):
    b = Buf(); L = 4.; field(b, -2, 2, -2, 2, .1, lambda X, Y: -.0145 + R1.road_undulation(X, Y), JOINT, R1.bed_colour(L, 903), skirt=.09)
    for poly, i in periodic_cells(L, .150, 101, relax=1, var_seed=var):
        c = poly_centroid(poly); r = np.random.default_rng(key_seed(1010, i)); h = float(R1.road_undulation(*np.array(((c + 2) % 4 - 2))[:, None])[0]) + r.uniform(-.004, .003); q = inset_poly(poly, r.uniform(.0025, .0050))
        if q is None or poly_area(q) < .002: continue
        sett(b, same_start(q), h, SETT, key_seed(1010, i, "s"), n=12, rr=r.uniform(.012, .018), dome=r.uniform(.001, .004), moss=.34 if r.random() < .2 else .10, wet=float(np.clip(.16 - h * 9, 0, .5)), corner=.022, tilt=.03)
    calm(b)
    return dict(buf=b, clips=tile_clips(-2, 2, -2, 2), hulls=[box_hull(-2, 2, -2, 2, -.15, 0)], module=(4, 4, 0), tiles=("x", "y"), pivot="centre of the 4 x 4 m tile, z = 0 at the mean walking surface", connections=[("x-", (-2, 0, 0), (-1, 0, 0)), ("x+", (2, 0, 0), (1, 0, 0)), ("y-", (0, -2, 0), (0, -1, 0)), ("y+", (0, 2, 0), (0, 1, 0))], view=dict(ground_z=-.05, fill=.66), close=dict(at=(0, 0, 0), dist=1.6),
        notes="Replaces ORRA-0101_CobbleRoad_A/B one to one: same stone layout, one stone type, brightness spread per stone cut to about a third, flatter tops. A and B interlock on all sides.")

# ------------------------------------------------------------------ 1610 / 1611 / 1607 kerb + gutter in one
def dish(y): return .062 * np.clip(np.sin(np.pi * np.clip(np.asarray(y, float) / CH_W, 0, 1)), 0, 1) ** .85

def gutter_stone(b, x0, x1, y0, y1, sid):
    g = Buf(); block(g, (x1 - x0 - .007, y1 - y0 - .004, .16), ((x0 + x1) / 2, (y0 + y1) / 2, -.08), mat=LIME, seed=sid, r=.009, step=(.09, .034, .16), amp=.0022, freq=9, chips=.007, grime=.45, skip="z-"); b.merge(g.deform(lambda V: np.c_[V[:, :2], V[:, 2] - dish(V[:, 1]) * np.clip((V[:, 2] + .16) / .16, 0, 1)]))

def kerb_stone(b, x0, x1, sid, topfn=None):
    r = np.random.default_rng(sid); g = Buf(); h = .28; block(g, (x1 - x0 - .007, KERB_W, h), ((x0 + x1) / 2, KD_W - KERB_W / 2 + r.uniform(-.002, .002), KERB_H - h / 2 + r.uniform(-.002, .002)), mat=LIME, seed=sid, r=.015, step=(.08, .05, .09), amp=.0030, freq=8, chips=.011, moss=.18, grime=.5, wet=.06, skip="z-")
    if topfn is not None: g.deform(lambda V: np.c_[V[:, :2], V[:, 2] + (topfn(V[:, 0]) - KERB_H) * np.clip((V[:, 2] + .16) / .28, 0, 1)])
    b.merge(g)

def kd_bed(b, L, x0=0.): prism(b, rect(x0, x0 + L, .004, KD_W - .004), (np.array([0, 0, -.074]), np.eye(3)), .146, JOINT, 7, grime=.9, wet=.5)

def silt(b, x0, x1, L, seed):
    zf = lambda X, Y: -.0605 + .020 * np.sin(np.pi * np.clip((X - x0) / (x1 - x0), 0, 1)) ** .6 * fbm3(np.stack([X.ravel() * 4, Y.ravel() * 8, 0 * X.ravel()], 1), seed % 997, 3).reshape(X.shape) - .016 * ((Y - CH_W / 2) / .07) ** 2; field(b, x0, x1, CH_W / 2 - .07, CH_W / 2 + .07, .025, zf, JOINT, lambda X, Y, Z: np.stack([0 * X + .75, 0 * X, 0 * X + .3, 0 * X + .4], -1))

def damp(b): return b.paint(lambda V, C: C + np.stack([.80 * sstep(-.018, -.052, V[:, 2]) * (V[:, 1] < CH_W) * (V[:, 2] > -.080), (.16 * sstep(-.010, -.042, V[:, 2]) * (V[:, 2] > -.080)) * (V[:, 1] < CH_W) + .22 * sstep(.05, .0, V[:, 2]) * (V[:, 1] > CH_W), .15 * sstep(-.02, -.06, V[:, 2]), 0 * V[:, 0]], 1))

def kd_hulls(L=1., f=lambda V: V, n=1):
    ys = [0, .07, .27, CH_W]; out = []; q = np.linspace(0, L, n + 1)
    for a, c in zip(q[:-1], q[1:]): out += [f(np.array([(x, y, z) for x in (a, c) for y, z in ((u, -.18), (v, -.18), (u, -float(dish(u))), (v, -float(dish(v))))])) for u, v in zip(ys[:-1], ys[1:])] + [f(np.array(box_hull(a, c, CH_W, KD_W, -.18, KERB_H)))]
    return out

KD_PIV = "start joint on the road edge (y = 0), z = 0 road level; pavement joins at y = 0.5, z = 0.12"; KD_CON = [("start", (0, 0, 0), (-1, 0, 0)), ("end", (1, 0, 0), (1, 0, 0)), ("pavement", (.5, KD_W, KERB_H), (0, 1, 0))]
def cuts(L, lo, hi, seed): return np.r_[0, np.cumsum(split_len(L, lo, hi, np.random.default_rng(seed)))]

def kerb_drain(seed, var=0):
    b = Buf(); s = key_seed(seed, var); kd_bed(b, 1.)
    for k, (a, c) in enumerate(zip(*(lambda q: (q[:-1], q[1:]))(cuts(1., .44, .56, s)))): gutter_stone(b, a, c, 0, CH_W, key_seed(s, "g", k))
    for k, (a, c) in enumerate(zip(*(lambda q: (q[:-1], q[1:]))(cuts(1., .40, .60, s + 1) if var != 1 else np.array([0, 1.])))): kerb_stone(b, a, c, key_seed(s, "k", k))
    silt(b, 0, 1, 1., s); calm(damp(b))
    return dict(buf=b, hulls=kd_hulls(), module=(1, 0, 0), tiles=("x",), pivot=KD_PIV, connections=KD_CON, view=dict(ground_z=-.215, az=-118, fill=1.0, eye=1.25, refs=False), close=dict(at=(.5, .2, 0), az=-105, dist=1.1), notes="Replaces 1 m of ORRA-0110 plus ORRA-0107 straight kerb with one mesh and the same section: gutter 0.34 m wide and 62 mm deep, kerb 0.16 x 0.12 m. " + PITCH)

def kerb_grate(seed):
    b = Buf(); kd_bed(b, .25); kd_bed(b, .25, .75); s = seed; gutter_stone(b, 0, .25, 0, CH_W, s + 1); gutter_stone(b, .75, 1., 0, CH_W, s + 2); gy0, gy1 = .05, .29
    gutter_stone(b, .25, .75, 0, gy0 - .002, s + 3); gutter_stone(b, .25, .75, gy1 + .002, CH_W, s + 4); prism(b, rect(.25, .75, CH_W, KD_W - .004), (np.array([0, 0, -.074]), np.eye(3)), .146, JOINT, 7, grime=.9); set_detail(.5); g = R1.drain_grate(seed)["buf"]; set_detail(1.); g.deform(lambda V: np.c_[V[:, 0] + .25, gy0 + V[:, 1] * (gy1 - gy0) / .34, V[:, 2] - .050]); b.merge(g)
    for k, (a, c) in enumerate(((0, .25), (.25, .75), (.75, 1.))): kerb_stone(b, a, c, key_seed(s, "k", k))
    silt(b, 0, .245, 1., s); silt(b, .755, 1., 1., s + 1); calm(damp(b))
    return dict(buf=b, hulls=kd_hulls(), module=(1, 0, 0), tiles=(), pivot=KD_PIV, connections=KD_CON, sharp=40., view=dict(ground_z=-.215, az=-118, fill=1.0, eye=1.25, refs=False), close=dict(at=(.5, .17, 0), az=-100, dist=.9, pitch=48), notes="Kerb and gutter with a cast grate set into the bottom of the dish, so water really runs to it. Slots 15 to 21 mm. Dark sump included: no hole in the ground needed. One every 8 to 12 m, and at low points. " + PITCH)

def kerb_drain_curve(seed, R=2.):
    a = math.pi / 4; Lm = (R + .25) * a; b = Buf(); kd_bed(b, Lm)
    for k, (u, v) in enumerate(zip(*(lambda q: (q[:-1], q[1:]))(cuts(Lm, .38, .50, seed)))): gutter_stone(b, u, v, 0, CH_W, key_seed(seed, "g", k))
    for k, (u, v) in enumerate(zip(*(lambda q: (q[:-1], q[1:]))(cuts(Lm, .40, .60, seed + 1)))): kerb_stone(b, u, v, key_seed(seed, "k", k))
    silt(b, 0, Lm, 1., seed); calm(damp(b))
    def bend(V): V = np.asarray(V, float); t = V[:, 0] / Lm * a; rad = R + KD_W - V[:, 1]; return np.c_[rad * np.sin(t), R + KD_W - rad * np.cos(t), V[:, 2]]
    # the bedding prism has corners only: cut it into short pieces before bending
    g = Buf(); [kd_bed(g, Lm / 12, k * Lm / 12) for k in range(12)]; keep = [i for i in range(len(b.V)) if b.mats[b.M[i][0]] != JOINT or len(b.V[i]) > 24]; h = Buf()
    for i in keep: h.add(b.V[i], np.where(b.F[i] >= 0, b.F[i] - b.F[i][b.F[i] >= 0].min(), -1), b.U[i], b.C[i], b.mats[b.M[i][0]])
    calm(g); h.merge(g); h.deform(bend); e = bend([[Lm, 0, 0.]])[0]; d = (math.cos(a), math.sin(a), 0); p = bend([[Lm / 2, KD_W, KERB_H]])[0]
    return dict(buf=h, hulls=kd_hulls(Lm, bend, 4), module=None, pivot=KD_PIV + "; tangent along +X", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", tuple(np.round(e, 4)), tuple(np.round(d, 4))), ("pavement", tuple(np.round(p, 4)), tuple(np.round((-math.sin(a / 2), math.cos(a / 2), 0), 4)))], view=dict(ground_z=-.215, az=-105, fill=1.0, eye=1.5, refs=False), notes=f"45 degree street corner, pavement inside the bend, back-edge radius {R} m: two pieces make 90 degrees and ORRA-0102_FlagPath_QuarterR2 fills the corner. Lay it flat or tilt whole corners; do not pitch the two halves against each other.")

# ------------------------------------------------------------------ 1609 crossing ramps with kerb and gutter
RUN = 1.44
def crossing_ramp(seed, side=0):
    """side 0 = middle piece, -1 = left flare (kerb comes down along +X), +1 = right flare."""
    b = Buf(); drop = (lambda x: 0 * np.asarray(x, float)) if side == 0 else (lambda x: 1 - np.clip(x, 0, 1)) if side < 0 else (lambda x: np.clip(x, 0, 1) * 1.); zf = lambda X, Y: np.minimum(np.maximum(np.clip((np.asarray(Y) - KD_W) / RUN, 0, 1), drop(X)), 1.) * KERB_H; s = key_seed(seed, side); kd_bed(b, 1.)
    for k in range(2): gutter_stone(b, k * .5, k * .5 + .5, 0, CH_W, key_seed(s, "g", k)); kerb_stone(b, k * .5, k * .5 + .5, key_seed(s, "k", k), topfn=lambda x: np.maximum(.005, drop(x) * KERB_H))
    silt(b, 0, 1, 1., s)
    if side == 0:
        for k in range(2):
            for q, (y0, y1) in enumerate(((.004, .162), (.178, .337))): block(b, (.493, y1 - y0, .038), (k * .5 + .25, (y0 + y1) / 2, -.019), mat=LIME, seed=key_seed(s, "cv", k, q), r=.006, step=(.09, .05, .04), amp=.0016, chips=.006, grime=.4, wet=.15)
    damp(b); field(b, 0, 1, KD_W, KD_W + 2., .125, lambda X, Y: zf(X, Y) - .018, JOINT, lambda X, Y, Z: np.stack([0 * X + .1, .35 + 0 * X, 0 * X + .35, 0 * X + .5], -1), skirt=.16); set_detail(.7); y = KD_W; polys = []
    for i, h in enumerate((.48, .32, .32, .32, .28, .28)):
        ls = [.5, .5] if i % 2 == 0 else [.32, .36, .32]; x = 0.
        for j, l in enumerate(ls): polys.append((rect(x, x + l, y, y + h), key_seed(s, "f", i, j))); x += l
        y += h
    R1.lay_slabs(b, polys, zfn=zf, thick=.05, joint=.009, moss=.16, chips=.007, amp=.0022); set_detail(1.)
    if side == 0:
        for j in range(7): yy = KD_W + .06 + j * .06; [block(b, (.44, .024, .011), (.25 + .5 * k, yy, float(zf(.5, yy)) + .003), rot("x", math.atan(KERB_H / RUN)), LIME, key_seed(s, "rib", k, j), r=.0045, step=(.12, .02, .02), amp=.0006, chips=.003, grime=.25, skip="z-") for k in range(2)]
    calm(b); lo = lambda P: P + [(p[0], p[1], -.16) for p in P]; Z = lambda x, y_: (x, y_, float(zf(x, y_))); D, Y1 = KD_W + 2., KD_W + RUN
    if side == 0: hulls = [box_hull(0, 1, 0, KD_W, -.18, .003), lo([Z(0, KD_W), Z(1, KD_W), Z(0, Y1), Z(1, Y1)]), box_hull(0, 1, Y1, D, -.16, KERB_H)]
    else: hi, lw = (0., 1.) if side < 0 else (1., 0.); hulls = kd_hulls()[:3] + [lo([(hi, CH_W, KERB_H), (hi, KD_W, KERB_H), (lw, CH_W, .003), (lw, KD_W, .003)]), lo([(hi, KD_W, KERB_H), (lw, KD_W, 0), (lw, Y1, KERB_H), (hi, Y1, KERB_H)]), box_hull(0, 1, Y1, D, -.16, KERB_H)]
    nt = "Middle piece: gutter bridged by flush cover stones with a 16 mm drain slot, kerb down to 5 mm, ramp 1:12, ribbed warning strip. Repeat it for a wider crossing." if side == 0 else f"{'Left' if side < 0 else 'Right'} flare: the kerb {'comes down' if side < 0 else 'rises'} over 1 m (1:8.3) and the gutter stays open."
    return dict(buf=b, hulls=hulls, module=(1, 2.5, 0), tiles=("x",) if side == 0 else (), pivot="start joint on the road edge (y = 0), z = 0 road level; pavement grid continues at y = 2.5, z = 0.12", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (1, 0, 0), (1, 0, 0)), ("pavement", (.5, 2.5, KERB_H), (0, 1, 0)), ("road", (.5, 0, 0), (0, -1, 0))], view=dict(ground_z=-.17, az=-125, fill=.95, eye=1.6, refs=False), close=dict(at=(.5, .5, 0), az=-105, dist=1.5), notes=nt + " Order along +X: FlareL, Mid (any number), FlareR. Fits between KerbDrain pieces and replaces the first 2 m of pavement. " + PITCH)

# ------------------------------------------------------------------ 2115 boardwalk with separate piles
def deck(seed, L=1.):
    b = Buf(); n = int(round(L * 6)); p = L / n; r = np.random.default_rng(seed); set_detail(.7)
    for k in range(n):
        ln = 2.0 + r.uniform(-.03, .015); block(b, (ln, p - r.uniform(.008, .014), .042), (p * (k + .5), r.uniform(-.012, .012), -.021 + r.uniform(-.002, .002)), rot("z", math.pi / 2) @ rot("x", r.uniform(-.010, .010)), TIMBER, key_seed(seed, k), r=.006, step=(.10, .05, .04), amp=.0018, freq=14, chips=.006, bow=.005, grime=.5, moss=.16 if r.random() < .4 else .05)
        for y in (-.72, 0, .72): [blob(b, (p * (k + .5) + dx, y + r.uniform(-.006, .006), .0005), (.006, .006, .0025), IRON, key_seed(seed, k, y, dx), 1, amp=.05, grime=.8) for dx in (-.03, .03)]
    for y in (-.72, 0, .72): block(b, (L - .002, .09, .17), (L / 2, y, -.129), mat=TIMBER, seed=key_seed(seed, "j", y), r=.006, step=(.2, .05, .05), amp=.002, grime=.8)
    for y in (-.95, .95): beam(b, (.004, y, .125), (L - .004, y, .125), .09, .09, seed=key_seed(seed, "kick", y), chips=.008, bow=.003); [beam(b, (x, y, 0), (x, y, .08), .09, .09, seed=key_seed(seed, "kb", x, y)) for x in ((.5,) if L < 1.5 else (.35, 1.65))]
    set_detail(1.); calm(b, .6, 1.)
    return dict(buf=b, hulls=[box_hull(0, L, -1, 1, -.22, 0)] + [box_hull(0, L, y - .05, y + .05, 0, .17) for y in (-.95, .95)], module=(L, 0, 0), tiles=("x",), pivot="start of the run on the centre line, z = 0 at the deck surface", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (L, 0, 0), (1, 0, 0))], view=dict(az=-140, ground_z=-.22, eye=2.0), notes="Deck only, no piles. Put a PileBent under every joint, or at least every 2 m. " + (PITCH if L < 1.5 else "For level runs; use the 1 m deck on slopes and curves."))

def pile(b, x, y, top, bot, seed): n = max(8, int((top - bot) / .3)); z = np.linspace(bot, top, n); tube(b, np.stack([x + .015 * np.sin(z * 1.3 + y * 3), y + .010 * np.sin(z * .9 + 1), z], 1), np.linspace(.125, .100, n), TIMBER, 12, seed, amp=.010, freq=4, grime=.7, moss=.05)

def pile_bent(seed, H=3.):
    b = Buf(); beam(b, (0, -1.02, -.302), (0, 1.02, -.302), .18, .17, seed=key_seed(seed, "cap"), grime=.7, chips=.01, step=(.2, .06, .06))
    for sg in (-1, 1): pile(b, 0, sg * .80, -.375, -H, key_seed(seed, "p", sg)); [blob(b, (sx * .094, sg * .80, -.302), (.012, .022, .022), IRON, key_seed(seed, "bolt", sg, sx), 2, amp=.05, grime=.7) for sx in (-1, 1)]
    if H > 4:
        for sx, sg in ((.13, 1), (-.13, -1)): beam(b, (sx, -sg * .92, -.62), (sx, sg * .92, -2.25), .055, .15, seed=key_seed(seed, "x", sg), grime=.7, chips=.008, step=(.25, .05, .06)); [blob(b, (sx * 1.24, y, z), (.012, .020, .020), IRON, key_seed(seed, "xb", sg, y), 2, amp=.05, grime=.7) for y, z in ((-sg * .80, -.725), (sg * .80, -2.144))]
    calm(b, .6, 1.); hulls = [box_hull(-.09, .09, -1.02, 1.02, -.39, -.217)] + [box_hull(-.12, .12, sg * .8 - .12, sg * .8 + .12, -H, -.385) for sg in (-1, 1)]
    return dict(buf=b, hulls=hulls, module=None, pivot="deck centre line, z = 0 at the deck surface (same height as the deck pieces)", connections=[("deck", (0, 0, 0), (0, 0, 1))], view=dict(az=-150, ground_z=-H + .5, eye=1.7, fill=1.12), notes=f"Cap beam and two piles reaching z = -{H:.0f} m. Adjust: keep the pivot at deck height and let the ground hide the rest; scaling Z between 0.8 and 1.5 is safe because the cap is at the pivot." + (" Cross braces between z = -0.6 and -2.3 for tall trestles." if H > 4 else "") + " Tide marks are left to the material (height band), since the water level differs per place.")

def pile_single(seed):
    b = Buf(); pile(b, 0, 0, 0., -6., seed); calm(b, .6, 1.); return dict(buf=b, hulls=[box_hull(-.12, .12, -.12, .12, -6, 0)], module=None, pivot="centre of the pile head, z = 0 at its top", view=dict(ground_z=-5., az=-130, fill=1.12), notes="Loose 6 m pile for corners, mooring and odd widths. Sink it to the length you need, or scale Z between 0.8 and 1.5.")

import orra_core, orra_dock, dock_list
orra_dock.named(orra_core, dock_list.PARTS)          # parts that hung in the air (named one by one in dock_list.py)
def main():
    B = Batch("Batch_006", "Road integration set (answers to the first Unreal test)", __file__); A, C = "alternate", "companion"; add = lambda n, d, a, f, **k: B.add(n, d, a, CAT, f, **{"priority": "P2_Map_Variation" if n > 1000 else "P1_Map_Core", **k})
    n = "Uneven cobblestone road tile"; add(2101, "PitchRoad_1m_A", n, pitch_road); add(2101, "PitchRoad_1m_B", n, pitch_road, role=A, var=1); add(2101, "PitchRoad_1m_C", n, pitch_road, role=A, var=2); add(2101, "PitchRoad_1m_W2_A", n, pitch_road, role=A, var=3, W=2.); add(2101, "PitchRoad_1m_W2_B", n, pitch_road, role=A, var=4, W=2.)
    n = "Flat stone pedestrian path tile"; add(2102, "PitchPave_1m_A", n, pitch_pave); add(2102, "PitchPave_1m_B", n, pitch_pave, role=A, var=1)
    n = "Wet setts street crossing"; add(2103, "CrossingRoad_Walk1m", n, crossing_road); add(2103, "CrossingRoad_Edge1m", n, crossing_road, role=C, edge=True); add(2103, "CrossingRoad_Walk1m_W2", n, crossing_road, role=C, W=2.); add(2103, "CrossingRoad_Edge1m_W2", n, crossing_road, role=C, edge=True, W=2.)
    n = "Curb cut accessibility ramp"; add(1609, "CrossingRamp_Mid1m", n, crossing_ramp); add(1609, "CrossingRamp_FlareL", n, crossing_ramp, role=C, side=-1); add(1609, "CrossingRamp_FlareR", n, crossing_ramp, role=C, side=1)
    add(1610, "KerbDrain_1m_A", "Roadside drainage channel", kerb_drain); add(1610, "KerbDrain_1m_B", "Roadside drainage channel", kerb_drain, role=A, var=1); add(1611, "KerbDrain_Grate1m", "Cast drainage grate", kerb_grate); add(1607, "KerbDrain_CurveR2", "Curved curb segment", kerb_drain_curve)
    n = "Timber boardwalk section"; add(2115, "Boardwalk_Deck1m", n, deck); add(2115, "Boardwalk_Deck2m", n, deck, role=C, L=2.); add(2115, "Boardwalk_PileBent3m", n, pile_bent, role=C); add(2115, "Boardwalk_PileBent6m", n, pile_bent, role=C, H=6.); add(2115, "Boardwalk_Pile6m", n, pile_single, role=C)
    add(101, "CobbleRoad_Calm_A", "Uneven cobblestone road tile", calm_cobble, role=A); add(101, "CobbleRoad_Calm_B", "Uneven cobblestone road tile", calm_cobble, role=A, var=2)
    lite = [(106, "MossySteps_Light", "Mossy stairs path tile", R1.mossy_steps, .45, {}), (116, "StoneFootbridge_Light", "Stone footbridge span", R1.footbridge, .25, {}), (117, "RopeDeck_Span8m_Light", "Suspended footbridge deck", R1.rope_deck, .35, dict(span=8., sag=.45, posts=True)), (118, "CoveredBridgePortal_Light", "Covered bridge entrance", R1.bridge_portal, .35, {}), (120, "StairRestLanding_Light", "Public stair rest landing", R1.stair_landing, .40, {})]
    for num, d, a, f, dt, k in lite: add(num, d, a, lean(f, dt), role=A, **k)
    CULL.update(f"{catalog_ids(i['num'])[0]}_{i['desc']}" for i in B.items if i["desc"].endswith("_Light") or i["desc"].startswith(("CrossingRamp", "KerbDrain_1m", "KerbDrain_Curve")))
    # light versions keep the seed of the first edition, so stones sit in the same places
    old = {106: "MossySteps", 116: "StoneFootbridge", 117: "RopeDeck_Span8m", 118: "CoveredBridgePortal", 120: "StairRestLanding"}
    for i in B.items:
        if i["num"] in old and i["desc"].endswith("_Light"): f0 = i["fn"]; s0 = key_seed(catalog_ids(i["num"])[0], old[i["num"]]); i["fn"] = lambda seed, f0=f0, s0=s0, o=old[i["num"]], **k: (lambda d: {**d, "notes": f"Light version of {o}: same stones, same size, pivot, joints and collision, so it swaps one to one. " + d.get("notes", "")})(f0(s0, **k))
    import cut_caps; cut_caps.wrap(B, ("CobbleRoad_Calm_A", "CobbleRoad_Calm_B", "StoneFootbridge_Light",))
    return B.run()

if __name__ == "__main__": main()
