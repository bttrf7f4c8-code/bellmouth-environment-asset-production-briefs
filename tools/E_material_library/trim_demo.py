"""Tool E, part 3: one demonstration piece per trim sheet, built from few flat strips that use the bands. FBX with UCX hulls, plus pictures.

    python tools/E_material_library/trim_demo.py [--out tools/E_material_library/trims] [--no-render]

Needs Blender's Python module (bpy). The mesh and export code is the shared kit of tools/A_building_generator (orra_core.py). The pieces show how to put the bands on geometry; they are not catalogue assets.
"""
import argparse, glob, json, math, os, shutil, subprocess, sys, tempfile
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path[:0] = [HERE, os.path.join(ROOT, "tools"), os.path.join(ROOT, "tools", "A_building_generator")]
import bpy
import orra_core as K
from PIL import Image
from small_previews import small
A3 = lambda *p: np.array(p, float)


class Kit:
    """Mesh buffer that knows the bands of one trim sheet."""
    def __init__(s, sheet, folder, seed=1):
        with open(os.path.join(folder, sheet + ".json"), encoding="utf-8") as f: s.L = json.load(f)
        s.mat = K.register_material("M_BM_" + sheet, 2., lambda out: None); s.b = K.Buf(); s.band = {b["name"]: b for b in s.L["bands"]}; s.hulls = []; s.used = set(); s.r = np.random.default_rng(seed)
    def v(s, band, mm):
        """Height in the band (mm from its upper edge) -> V coordinate as FBX and Blender count it."""
        b = s.band[band]; s.used.add(band); h = b["height_m"] * 1000; mm = np.asarray(mm, float); assert mm.min() > -.5 and mm.max() < h + .5, (band, mm, h); return 1 - (b["pixels"][0] + mm / 1000 * s.L["px_per_m"]) / s.L["size_px"]
    def grid(s, P, U, V, moss=0., grime=.12, mat=None, tone=None):
        """P = points [i][j] (3D), U, V = coordinates of the same shape. The normal is dP/dj x dP/di: walk along i with the outside of the strip on your right-hand side."""
        P, U, V = np.asarray(P, float), np.asarray(U, float), np.asarray(V, float); n, m = P.shape[:2]; k = np.arange(n * m).reshape(n, m); f = np.stack([k[:-1, :-1], k[:-1, 1:], k[1:, 1:], k[1:, :-1]], -1).reshape(-1, 4); uv = np.stack([U, V], -1).reshape(-1, 2); q = P.reshape(-1, 3); c = np.empty((len(q), 4)); c[:, 0] = 0; c[:, 1] = np.clip(moss * (1 - q[:, 2] / .5), 0, 1); c[:, 2] = grime; c[:, 3] = s.r.uniform(.40, .62) if tone is None else tone
        s.b.add(q, f, uv[f], c, mat or s.mat); return s
    def strip(s, band, prof, mm, p0, p1, u0=0., step=.5, **k):
        """Flat or bent strip. prof = 3D offsets of the profile points, mm = their place in the band, pulled from p0 to p1. Outside = (direction of the profile) x (direction of the pull)."""
        p0, p1 = A3(*p0), A3(*p1); L = np.linalg.norm(p1 - p0); t = np.linspace(0, 1, max(2, int(math.ceil(L / step)) + 1)); P = p0 + (p1 - p0) * t[:, None]; pr = np.asarray(prof, float); G = P[:, None] + pr[None]; vv = np.broadcast_to(s.v(band, mm), G.shape[:2]); uu = np.broadcast_to((u0 + t * L / 2.)[:, None], G.shape[:2]); return s.grid(G, uu, vv, **k)
    def loop(s, band, path, prof, mm, u0=0., closed=True, **k):
        """Moulding round a ground plan, mitred at the corners. path = (x, y) corners, anticlockwise seen from above; prof = (out, up) pairs from top to bottom."""
        p = np.asarray(path, float); n = len(p); d = np.roll(p, -1, 0) - p; L = np.linalg.norm(d, axis=1); d /= L[:, None]; o = np.stack([d[:, 1], -d[:, 0]], 1); u = u0
        for i in range(n if closed else n - 1):
            j = (i + 1) % n; a, b = (i - 1) % n, j; w0 = (o[a] + o[i]) / (1 + o[a] @ o[i]) if closed or i else o[i]; w1 = (o[i] + o[b]) / (1 + o[i] @ o[b]) if closed or i < n - 2 else o[i]; ends = []
            for q, w in ((p[i], w0), (p[j], w1)): ends.append([A3(*(q + w * e), z) for e, z in prof])
            along = [[u + ((g[:2] - p[i]) @ d[i]) / 2. for g in e] for e in ends]; s.grid(ends, along, np.broadcast_to(s.v(band, mm), (2, len(prof))), **k); u += L[i] / 2.
        return s
    def face(s, band, corners, uvmm, **k):
        """One flat quad: corners in 3D anticlockwise seen from outside, uvmm = (metres along U, mm from the upper band edge) of each corner."""
        g = lambda q: [[q[0], q[1]], [q[3], q[2]]]; return s.grid(g([A3(*c) for c in corners]), g([u / 2. for u, _ in uvmm]), g([float(s.v(band, m)) for _, m in uvmm]), **k)
    def wall(s, band, a, b, z0, z1, ua, mm, up=True, **k):
        """Upright flat strip whose U runs up the wall (corner stones, stiles, posts): plan points a -> b with the outside on the right, mm = place in the band at a and at b."""
        u = [ua + z / 2. * (1 if up else -1) for z in (z0, z1)]; return s.grid([[A3(*a, z), A3(*b, z)] for z in (z0, z1)], [[q, q] for q in u], [[float(s.v(band, m)) for m in mm]] * 2, **k)
    def cap(s, band, pts, uvmm, **k):
        """Flat polygon (convex, anticlockwise seen from outside) as a fan round its middle."""
        c = np.array([A3(*p) for p in pts]); n = len(c); q = np.vstack([c, c.mean(0)]); uv = np.array([(u / 2., float(s.v(band, m))) for u, m in uvmm]); uv = np.vstack([uv, uv.mean(0)]); f = np.array([(i, (i + 1) % n, n) for i in range(n)]); s.b.add(q, f, uv[f], np.tile((0, 0, k.get("grime", .12), .5), (n + 1, 1)), s.mat); return s
    def box(s, *b): s.hulls.append(K.box_hull(*b))


def lintel(s, band, x0, x1, y0, y1, z0, z1, r=.012, u0=0., v0=0., ends="end_grain", cell=0):
    """Beam along X with real bevels; the four faces take one band, the bevels its edge, the ends one cell of the end grain."""
    w, h = y1 - y0, z1 - z0; H = s.band[band]["height_m"] * 1000
    for prof, mm in (([(y0 + r, z1), (y0, z1 - r)], (0, 14)), ([(y0, z1 - r), (y0, z0 + r)], (v0 + 2, v0 + 2 + (h - 2 * r) * 1000)), ([(y0, z0 + r), (y0 + r, z0)], (H - 15, H - 1)), ([(y0 + r, z0), (y1 - r, z0)], (H - 3 - (w - 2 * r) * 1000, H - 3)), ([(y1 - r, z0), (y1, z0 + r)], (0, 14)), ([(y1, z0 + r), (y1, z1 - r)], (H - 2, H - 2 - (h - 2 * r) * 1000)), ([(y1, z1 - r), (y1 - r, z1)], (H - 15, H - 1)), ([(y1 - r, z1), (y0 + r, z1)], (2, 2 + (w - 2 * r) * 1000))):
        s.strip(band, [(0, *p) for p in prof], mm, (x0, 0, 0), (x1, 0, 0), u0)
    if ends:
        ring = [(y0 + r, z0), (y1 - r, z0), (y1, z0 + r), (y1, z1 - r), (y1 - r, z1), (y0 + r, z1), (y0, z1 - r), (y0, z0 + r)]; my, mz = (y0 + y1) / 2, (z0 + z1) / 2
        for x, sg, c, q in ((x0, -1, cell, ring[::-1]), (x1, 1, cell + 1, ring)): s.cap(ends, [(x, *p) for p in q], [(c * .25 + .125 + (p[0] - my) * sg, 125 - (p[1] - mz) * 1000) for p in q])
    return s


def post(s, band, x0, x1, y0, y1, z0, z1, r=.012, top=None):
    """The same beam standing up: U runs up the post."""
    t = Kit.__new__(Kit); t.__dict__.update(s.__dict__); t.b = K.Buf(); lintel(t, band, z0, z1, y0, y1, x0, x1, r, ends=top, cell=int(s.r.integers(0, 6))); V = [np.c_[-v[:, 2], v[:, 1], v[:, 0]] + A3(x0 + x1, 0, 0) for v in t.b.V]; t.b.V = V
    for c, v in zip(t.b.C, V): c[:, 1] = .5 * np.clip(1 - v[:, 2] / .35, 0, 1)
    s.b.merge(t.b); return s


def pipe(s, band, c, r, z0, z1, mm, seg=20, turns=1, u0=0., **k):
    """Upright pipe: the band goes `turns` times round it, U runs up."""
    for q in range(turns): a = np.linspace(q, q + 1, seg + 1) / turns * 2 * np.pi; s.strip(band, [(r * math.cos(x), r * math.sin(x), 0) for x in a], np.linspace(mm[0], mm[1], seg + 1), (c[0], c[1], z0), (c[0], c[1], z1), u0, step=.6, **k)
    return s


def front(pts): return [(0, -y, z) for y, z in pts]                                    # profile points given as (distance to the front, height)


# ---- limestone: parapet with end pier and two steps ----------------------------------------------------------------------------------------------------------
def limestone(folder):
    s = Kit("TrimLimestone", folder, 3); wall = K.register_material("M_BM_LimestoneMasonry", 2., lambda out: None); x0, x1, y0, y1 = 0., 2., 0., .24; G = dict(moss=.5)
    for sg in (0, 1):                                                                # both long faces of the parapet, always from top to bottom
        o, fl = (y1, 1) if sg else (y0, -1); a, b = ((x1, 0, 0), (x0, 0, 0)) if sg else ((x0, 0, 0), (x1, 0, 0)); u = .33 * sg; P = lambda pts: [(0, o + fl * d, z) for d, z in pts]
        s.strip("plinth", P([(0, .415), (.025, .390)]), (0, 25), a, b, u, **G); s.strip("plinth", P([(.025, .390), (.025, 0)]), (.6, 390), a, b, u, **G); s.strip("string", P([(0, .755), (.035, .720), (.035, .642), (0, .642)]), (0, 35, 113, 148), a, b, u)
        z = np.array([.86, .415]); xs = (x1, x0) if sg else (x0, x1); s.grid([[A3(x, o, q) for q in z] for x in xs], [[0., 0.], [1., 1.]], [z / 2.] * 2, mat=wall, grime=.15)
        s.strip("soffit", P([(.055, .860), (0, .860)]), (125, 70), a, b, u); s.strip("reveal", P([(.045, .960), (.055, .950), (.055, .860)]), (2, 16, 106), a, b, u)
    s.strip("coping", [(0, y1 + .045, .960), (0, (y0 + y1) / 2, .975), (0, y0 - .045, .960)], (0, 164, 327), (x0, 0, 0), (x1, 0, 0), .1)
    end = lambda pts: [(x0, y, z) for y, z in pts][::-1]                             # free end of the parapet
    p = [(y0 - .025, 0), (y1 + .025, 0), (y1 + .025, .390), (y1, .415), (y0, .415), (y0 - .025, .390)]; s.cap("plinth", end(p), [(.6 - y, (.415 - z) * 940) for y, z in p][::-1]); p = [(y0 - .035, .642), (y1 + .035, .642), (y1 + .035, .720), (y1, .755), (y0, .755), (y0 - .035, .720)]; s.cap("string", end(p), [(.6 - y, (.755 - z) * 1000) for y, z in p][::-1])
    p = [(y0 - .055, .86), (y1 + .055, .86), (y1 + .055, .95), (y1 + .045, .96), (.12, .975), (y0 - .045, .96), (y0 - .055, .95)]; s.cap("reveal", end(p), [(.7 - y, (.975 - z) * 1000 + 1) for y, z in p][::-1])
    for z0, z1 in ((.415, .642), (.755, .86)): s.wall("quoin", (x0, y1), (x0, y0), z0, z1, .0, (241, 1))
    h, H, X, Y = .33, 1.62, 2.33, .12; q = [(X - h, Y - h), (X + h, Y - h), (X + h, Y + h), (X - h, Y + h)]; off = [0., .28, .14, .42]                       # pier: every face is two corner bands that meet in the middle
    for i in range(4): p, n = np.array(q[i]), np.array(q[(i + 1) % 4]); m = (p + n) / 2; s.wall("quoin", p, m, .415, H, off[i], (1, 327), moss=.2); s.wall("quoin", m, n, .415, H, off[(i + 1) % 4], (327, 1), moss=.2)
    s.loop("plinth", q, [(0, .415), (.025, .390)], (0, 25), .15, **G); s.loop("plinth", q, [(.025, .390), (.025, 0)], (.6, 390), .15, **G); s.loop("cornice", q, [(.092, H + .234), (0, H)], (0, 234), .1); s.loop("soffit", q, [(.120, H + .234), (.092, H + .234)], (125, 97), .1)
    s.loop("reveal", q, [(.110, H + .334), (.120, H + .324), (.120, H + .234)], (2, 16, 106), .3); s.loop("coping", q, [(-h + .11, H + .385), (.110, H + .334)], (3, 327), 0.); t = .11; s.face("coping", [(X - t, Y - t, H + .385), (X + t, Y - t, H + .385), (X + t, Y + t, H + .385), (X - t, Y + t, H + .385)], [(.5, 225), (.72, 225), (.72, 5), (.5, 5)])
    for z, y in ((.32, -.025), (.16, -.345)):                                        # two steps with real rounded noses; the hollow of the tread is in the sheet
        f = y - .32; r = .022; a = np.linspace(0, np.pi / 2, 5); nose = [(0, f + r - r * math.sin(t), z - r + r * math.cos(t)) for t in a]; L, R = (x0, 0, 0), (x1, 0, 0)
        s.strip("coping", [(0, y, z), (0, f + .152, z)], (150, 318), L, R, .4, grime=.25); s.strip("nosing", [(0, f + .152, z), nose[0]], (0, 130), L, R); s.strip("nosing", nose, 130 + a / (np.pi / 2) * 35, L, R); s.strip("nosing", [nose[-1], (0, f, z - .046)], (165, 189), L, R, grime=.2); s.strip("reveal", [(0, f, z - .046), (0, f, z - .160)], (3, 117), L, R, .2, grime=.35, moss=.5)
        k = [(f, 0), (y, 0), (y, z), (f, z)]; uv = [(p[0] + 1, 4 + (z - p[1]) * 1000) for p in k]; s.face("coping", [(x1, *p) for p in k], uv, moss=.4); s.face("coping", [(x0, *p) for p in k[::-1]], uv[::-1], moss=.4)
    s.box(x0, x1, y0 - .055, y1 + .055, 0, .975); s.box(X - h - .12, X + h + .12, Y - h - .12, Y + h + .12, H + .2, H + .385); s.box(X - h - .025, X + h + .025, Y - h - .025, Y + h + .025, 0, H + .2); s.box(x0, x1, -.345, 0, 0, .32); s.box(x0, x1, -.665, -.345, 0, .16); return s


# ---- timber: bay of a porch with shutters --------------------------------------------------------------------------------------------------------------------
def timber(folder):
    s = Kit("TrimTimber", folder, 5); post(s, "beam_old", -1.0, -.80, -.10, .10, 0, 2.25); post(s, "beam_old", .80, 1.0, -.10, .10, 0, 2.25); lintel(s, "beam_dark", -1.25, 1.25, -.11, .11, 2.25, 2.48, cell=2); zb, zt, st, y, yb = 1.008, 2.245, .085, .030, .010; L, R = (-.8, 0, 0), (.8, 0, 0)
    for a, b, u in ((-.762, -.003, 0.), (.003, .762, .37)):                           # two shutter leaves
        for q0, q1 in ((a, a + st), (b - st, b)): s.wall("green_frame", (q0, -y), (q1, -y), zb, zt, u, (1, 1 + st * 1000)); s.wall("green_frame", (q1, yb), (q0, yb), zb, zt, u + .2, (1, 1 + st * 1000))
        A, B = (a + st, 0, 0), (b - st, 0, 0); za, zc = zb + .102, zt - .102; gap = (zc - za - 3 * .3125) / 2
        for face, sg in ((y, 1), (-yb, 0)):
            p0, p1 = (A, B) if sg else (B, A); z = zc; s.strip("green_moulding", front([(face, zt), (face, zt - .093)]), (.5, 93), p0, p1, u); s.strip("green_frame", front([(face, zt - .093), (face, zc)]), (60, 69), p0, p1); s.strip("green_moulding", front([(face, za), (face, za - .093)]), (.5, 93), p0, p1, u + .2); s.strip("green_frame", front([(face, za - .093), (face, zb)]), (60, 69), p0, p1)
            for i in range(3):
                s.strip("green_louvre", front([(face, z), (face, z - .3125)]), (0, 312), p0, p1, u + .13 * i); z -= .3125
                if i < 2: s.strip("green_frame", front([(face, z), (face, z - gap)]), (0, gap * 1000), p0, p1, u); z -= gap
        s.wall("green_frame", (a, yb), (a, -y), zb, zt, u, (42, 2)); s.wall("green_frame", (b, -y), (b, yb), zb, zt, u, (2, 42)); s.strip("green_frame", front([(y, zb), (-yb, zb)]), (2, 42), (a, 0, 0), (b, 0, 0)); s.strip("green_frame", front([(-yb, zt), (y, zt)]), (42, 2), (a, 0, 0), (b, 0, 0))
    for x0, x1, inner in ((-.80, -.766, 1), (.766, .80, 0)):                            # cream casing between post and leaf
        s.wall("cream_moulding", (x0, -.055), (x1, -.055), 1.0, 2.25, 0., (5, 39) if inner else (39, 5)); s.wall("cream_moulding", *(((x1, -.055), (x1, .012)) if inner else ((x0, .012), (x0, -.055))), 1.0, 2.25, 0., (25, 92) if inner else (92, 25)); s.wall("cream_moulding", (x1, .012), (x0, .012), 1.0, 2.25, .3, (5, 39))
    s.strip("rail_varnished", front([(.075, .985), (.075, .892)]), (.5, 93), L, R); s.strip("rail_varnished", front([(-.075, .985), (-.075, .892)]), (.5, 93), R, L, .4); s.strip("beam_old", front([(.075, .892), (-.075, .892)]), (10, 160), L, R, grime=.4); a = np.linspace(0, np.pi, 9); s.strip("handrail", [(0, .085 * math.cos(t), .985 + .030 * math.sin(t)) for t in a], a / np.pi * 77, L, R)
    for sg, p, q in ((1, L, R), (-1, R, L)): s.strip("handrail", front([(.085 * sg, .985), (.075 * sg, .985)]), (68, 77), p, q, grime=.4)
    for i in range(6): z = .891 - i * .142; k = dict(moss=.35, grime=.15 + .04 * i); s.strip("plank", front([(.012, z), (.012, z - .138)]), (1, 139), L, R, .5 + .31 * i, **k); s.strip("plank", front([(-.012, z), (-.012, z - .138)]), (1, 139), R, L, .1 + .31 * i, **k); s.strip("board_edges", front([(-.012, z), (.012, z)]), (3, 27), L, R, .2 * i, grime=.5); s.strip("board_edges", front([(.012, z - .138), (-.012, z - .138)]), (34, 58), L, R, .2 * i, grime=.6)
    for i in range(2):                                                               # bench of two boards; each front edge is one of the four board edges of the sheet
        y0 = .135 + i * .150; y1 = y0 + .143; e = 31.25 * i; s.strip("plank", front([(y0, .45), (y1, .45)]), (0, 140), L, R, .13 + .4 * i); s.strip("plank", front([(y1, .423), (y0, .423)]), (140, 0), L, R, .4 * i, grime=.4); s.strip("board_edges", front([(y1, .45), (y1, .423)]), (2.6 + e, 28.8 + e), L, R, .3 * i); s.strip("board_edges", front([(y0, .45), (y0, .423)]), (65, 91.4), R, L, .4, grime=.4)
        k = [(-y1, .423), (-y0, .423), (-y0, .45), (-y1, .45)]; uv = [(p[0] + 1, 3 + (.45 - p[1]) * 925) for p in k]; s.face("board_edges", [(.8, *p) for p in k], uv); s.face("board_edges", [(-.8, *p) for p in k[::-1]], uv[::-1])
    for x in (-.62, .62): post(s, "beam_old", x - .04, x + .04, -.40, -.16, 0, .423, .006)
    s.box(-1.0, -.8, -.1, .1, 0, 2.25); s.box(.8, 1.0, -.1, .1, 0, 2.25); s.box(-1.25, 1.25, -.11, .11, 2.25, 2.48); s.box(-.8, .8, -.085, .085, 0, 1.015); s.box(-.8, .8, -.055, .012, 1.0, 2.25); s.box(-.8, .8, -.428, -.135, 0, .45); return s


# ---- iron and copper: bay of a glass hall ---------------------------------------------------------------------------------------------------------------------
def iron(folder):
    s = Kit("TrimIronCopper", folder, 7); L, R = (-1.2, 0, 0), (1.2, 0, 0); X0, X1, cx, rc = -1.2, 1.2, -.85, .097; sq = lambda h: [(cx - h, -h), (cx + h, -h), (cx + h, h), (cx - h, h)]
    pipe(s, "flutes", (cx, 0), rc, .10, 2.1625, (0, 203), seg=14, turns=3); w = np.linspace(0, 2 * np.pi, 25); rr = rc + .013; at = lambda t, z: (cx + rr * math.cos(t), rr * math.sin(t), z)
    for zt in (.1625, 2.1625):                                                       # turned brass rings at the foot and the head of the column
        for a, b in zip(w[:-1], w[1:]): s.strip("collar", [(0, 0, 0), (0, 0, -.0625)], (0, 62), at(a, zt), at(b, zt), a * rr / 2.)
        s.cap("collar", [at(t, zt) for t in w[:-1]], [(.1 * math.cos(t) + .5, 25 + 4 * math.sin(t)) for t in w[:-1]]); s.cap("collar", [at(t, zt - .0625) for t in w[:-1]][::-1], [(.1 * math.cos(t) + .5, 25 + 4 * math.sin(t)) for t in w[:-1]][::-1])
    s.loop("bolts", sq(.20), [(-.124, .100), (0, .100)], (124, 0), .0125); s.loop("plate_edge", sq(.20), [(0, .100), (0, .055)], (1, 46), .2); s.loop("plate", sq(.20), [(0, .055), (0, 0)], (240, 295), .2, moss=.3); s.loop("plate_edge", sq(.16), [(0, 2.20), (0, 2.1625)], (3, 40), .2); s.loop("plate", sq(.16), [(0, 2.1625), (-.159, 2.1625)], (100, 259), .2)
    s.face("plate", [(x, y, 2.20) for x, y in sq(.16)], [(.2, 296), (.52, 296), (.52, 1), (.2, 1)], grime=.3)
    z0, z1, d, e = 2.20, 2.51, .07, .12                                                # girder: riveted band front and back, plate edges above and below
    for sg, p, q in ((1, L, R), (-1, R, L)): s.strip("flange", front([(d * sg, z1 - .03), (d * sg, z0 + .03)]), (0, 250), p, q, .3 * (sg < 0)); s.strip("plate", front([(d * sg, z0 + .03), (e * sg, z0 + .03)]), (150, 200), p, q, grime=.3); s.strip("plate", front([(e * sg, z1 - .03), (d * sg, z1 - .03)]), (150, 200), p, q, grime=.4)
    for a, b in ((z0, z0 + .03), (z1 - .03, z1)): s.loop("plate_edge", [(X0, -e), (X1, -e), (X1, e), (X0, e)], [(0, b), (0, a)], (8, 38), .1)
    s.strip("plate", front([(-e, z1), (e, z1)]), (30, 270), L, R); s.strip("plate", front([(e, z0), (-e, z0)]), (270, 30), L, R)
    k = [(-d, z0 + .03), (d, z0 + .03), (d, z1 - .03), (-d, z1 - .03)]; uv = [(p[0] + 1, 30 + (z1 - .03 - p[1]) * 1000) for p in k]; s.face("plate", [(X1, *p) for p in k], uv); s.face("plate", [(X0, *p) for p in k[::-1]], uv[::-1])
    r, yc, zc = .075, -.20, 2.60; GL, GR = (X0 - .002, 0, 0), (X1 + .002, 0, 0); t = np.linspace(0, np.pi, 11); out = [(yc - r * math.cos(a), zc - r * math.sin(a)) for a in t]; inn = [(yc + (r - .003) * math.cos(a), zc - (r - .003) * math.sin(a)) for a in t]                                  # half-round copper gutter
    s.strip("gutter", [(0, yc - r, zc + .045)] + [(0, *p) for p in out[:5]], [0, 45, 68, 92, 116, 140], GL, GR); s.strip("pipe", [(0, *p) for p in out[4:]], np.linspace(20, 162, 7), GL, GR, grime=.3); s.strip("pipe", [(0, *p) for p in inn] + [(0, yc - r + .003, zc + .045)], np.linspace(5, 245, 12), GL, GR, grime=.5); s.strip("gutter", front([(-yc + r - .003, zc + .045), (-yc + r, zc + .045)]), (8, 11), GL, GR)
    for x, f in ((GL[0], 1), (GR[0], -1)): s.cap("pipe", [(x, *p) for p in out[::-f]], [(p[0] + 1, 120 - (p[1] - zc) * 1000) for p in out[::-f]])
    sl = math.radians(16); up = np.array((math.cos(sl), math.sin(sl))); F, B = np.array((-.17, 2.625)), np.array((-.17, 2.625)) + up * .62                       # roof: every 0.4 m one seam strip and one plain strip
    for i in range(6):
        for band, w0, w1, mm in (("seam_copper", 0., .1875, (0, 93.75, 187)), ("pipe", .1875, .4, (20, 126, 232))):
            x = X0 + .4 * i; u0 = .13 * i if w0 == 0 else (.21, .70, .28, .77, .24, .74)[i]      # plain strips between the pipe joints of the sheet
            s.grid([[A3(x + w0 + (w1 - w0) * q, *(F + up * g)) for q in (0, .5, 1)] for g in (0, .62)], [[u0] * 3, [u0 + .31] * 3], [[float(s.v(band, m)) for m in mm]] * 2)
    D = B - (0, .10); s.strip("gutter", [(0, *B), (0, *D)], (32, 132), R, L); s.strip("plate", [(0, *D), (0, e, z1)], (10, 290), R, L, grime=.5); s.strip("plate", [(0, *F), (0, -e, z1)], (10, 130), L, R, grime=.5); k = [(-e, z1), (e, z1), tuple(D), tuple(B), tuple(F)]; uv = [(p[0] + 1, 5 + (2.80 - p[1]) * 990) for p in k]; s.cap("plate", [(X1, *p) for p in k], uv, grime=.3); s.cap("plate", [(X0, *p) for p in k[::-1]], uv[::-1], grime=.3)
    pipe(s, "pipe", (1.02, yc), .040, .0, zc - r + .012, (0, 249), seg=16); xa, xb, y = cx + rc - .012, .90, .012; A, B2 = (xa, 0, 0), (xb, 0, 0)                      # copper downpipe; iron panel with lap joint, brass strip and handrail
    for sg, p, q in ((1, A, B2), (-1, B2, A)): s.strip("angle", front([(y * sg, .80), (y * sg, .675)]), (0, 125), p, q, .2 * (sg < 0)); s.strip("plate", front([(y * sg, .675), (y * sg, .385)]), (3, 293), p, q, .3); s.strip("plate", front([(y * sg, .385), (y * sg, .095)]), (3, 293), p, q, .8, moss=.2)
    s.strip("brass", front([(-y, .80), (y, .80)]), (19, 43), A, B2); s.strip("plate_edge", front([(y, .095), (-y, .095)]), (5, 29), A, B2); bar(s, xb, xb + .045, 0., .945)
    for x in (-.35, .35): bar(s, x - .016, x + .016, .80, .945, .016)
    f = np.linspace(0, 2 * np.pi, 17); s.strip("rail_iron", [(0, -.020 * math.sin(a), .95 + .020 * math.cos(a)) for a in f], 61.5 * (1 - np.abs(f - np.pi) / np.pi), A, (xb + .06, 0, 0)); s.cap("plate_edge", [(xb + .06, -.020 * math.sin(a), .95 + .020 * math.cos(a)) for a in f[:-1][::-1]], [(.3 + .02 * math.sin(a), 24 - 20 * math.cos(a)) for a in f[:-1][::-1]])
    s.box(cx - .20, cx + .20, -.20, .20, 0, .10); s.box(cx - .11, cx + .11, -.11, .11, .10, 2.20); s.box(X0, X1, -.12, .12, 2.20, 2.51); s.hulls.append([(x, *p) for x in (X0, X1) for p in ((-.275, 2.56), (-.275, 2.645), (-.12, 2.50), tuple(B), tuple(D))]); s.box(.98, 1.06, -.24, -.16, 0, 2.54); s.box(xa, xb + .06, -.02, .02, .09, .97); return s


def bar(s, x0, x1, z0, z1, h=.0225):
    """Square iron bar standing up."""
    q = [(x0, -h), (x1, -h), (x1, h), (x0, h)]
    for i in range(4): s.wall("plate_edge", q[i], q[(i + 1) % 4], z0, z1, .2 * i, (1, 1 + math.dist(q[i], q[(i + 1) % 4]) * 1000))


DEMOS = {"TrimLimestone": (limestone, "TRIM-01_ParapetPierSteps", -118., "Parapet with end pier and two steps, 2.8 m"), "TrimTimber": (timber, "TRIM-02_PorchBayShutters", -112., "Porch bay with shutters, rail and bench, 2.5 m"), "TrimIronCopper": (iron, "TRIM-03_HallBayGutter", -113., "Bay of a glass hall: column, riveted girder, copper gutter and downpipe, 2.4 m")}
PROVENANCE = "Original procedural work generated by trim_sheets.py and trim_demo.py (numpy/bpy). No external meshes, scans, photos, fonts or third-party textures."


def make(sheet, folder, texdir):
    fn, name, *_ = DEMOS[sheet]; s = fn(folder); me = K.to_mesh(name, s.b, texdir, sharp=40.); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); hulls = []
    for i, h in enumerate(s.hulls): n = "UCX_%s_%02d" % (name, i); q = bpy.data.objects.new(n, K.hull_mesh(n, h)); bpy.context.scene.collection.objects.link(q); q.hide_render = True; hulls.append(q)
    return s, o, hulls


def material_entry(name, tile, px, tex, note): return dict(name=name, kind="surface", tile_size_m=tile, texture_px=px, textures=tex, notes=note)


def manifest(out, assets):
    """Same layout as the manifests of the batches, so that tools M (FBX check) and N (Unreal staging, dry run by default) can read this folder as if it were a batch."""
    std = "BC sRGB on; N DirectX (Normalmap compression, sRGB off); ORM = AO/Roughness/Metallic (Masks, sRGB off)"; M = [material_entry("M_BM_" + n, 2., 2048, {c: "textures/T_BM_%s_%s.png" % (n, c) for c in ("BC", "N", "ORM")}, std + ". Trim sheet: repeats along U only, bands in %s.json" % n) for n in DEMOS]
    b = os.path.dirname(os.path.dirname(sorted(glob.glob(os.path.join(ROOT, "Batch_*", "textures", "T_BM_LimestoneMasonry_BC.png")))[0]))
    with open(os.path.join(b, "manifest.json"), encoding="utf-8") as f: wall = next(m for m in json.load(f)["materials"] if m["name"] == "M_BM_LimestoneMasonry")
    M.append(dict(wall, textures={c: "../../../%s/%s" % (os.path.basename(b), t) for c, t in wall["textures"].items()}))      # shared surface of the batches, not copied here
    with open(os.path.join(out, "manifest.json"), "w", encoding="utf-8", newline="\n") as f: json.dump(dict(schema="orra-batch-manifest/1", batch="Tool_E_Trims", title="Trim sheets: demonstration pieces", generator=dict(file="trim_demo.py", core="orra_core.py", core_version=K.CORE_VERSION, blender=bpy.app.version_string), units="m", axes="Blender Z-up, metres. FBX: centimetres, Y-up, identity node transforms. Expected in Unreal: X = Blender X, Y = -Blender Y, Z = Z.", vertex_color=dict(name="Col", R="wetness", G="moss/organic", B="grime/cavity", A="per-piece random"), materials=M, assets=assets), f, indent=1)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0]); p.add_argument("--out", default=os.path.join(HERE, "trims")); p.add_argument("--no-render", action="store_true"); p.add_argument("--threads", type=int, default=2); p.add_argument("--samples", type=int, default=64); a = p.parse_args(argv); info = []
    bpy.ops.wm.read_factory_settings(use_empty=True); tex, link = os.path.join(a.out, "textures"), os.path.join(a.out, "_preview_textures"); [os.makedirs(os.path.join(a.out, d), exist_ok=True) for d in ("_preview_textures", "previews", "meshes")]
    try:                                                                             # one folder of links for the preview materials: the trim sheets plus two shared surfaces of the batches
        L = glob.glob(os.path.join(tex, "*.png")) + [sorted(glob.glob(os.path.join(ROOT, "Batch_*", "textures", "T_BM_%s_%s.png" % (n, c))))[0] for n in ("LimestoneMasonry", "Moss") for c in ("BC", "N", "ORM")]
        for f in L: q = os.path.join(link, os.path.basename(f)); os.path.lexists(q) or os.symlink(os.path.abspath(f), q)
        for sheet, (_, name, az, title) in DEMOS.items():
            s, o, hulls = make(sheet, a.out, link); K.export_fbx(os.path.join(a.out, "meshes", name + ".fbx"), [o] + hulls); v, tris, h = K.mesh_stats(o.data); lo, hi = v.min(0), v.max(0); r = lambda q: [round(float(x), 4) for x in q]
            info.append(dict(asset_id=name[:7], role="primary", name=name, asset_name=title, category="Trim sheet demonstration", kind="demonstration", files=dict(fbx="meshes/%s.fbx" % name, preview="previews/%s.png" % name), dimensions_m=r(hi - lo), bounds_min_m=r(lo), bounds_max_m=r(hi), pivot="on the ground", material_slots=[m.name for m in o.data.materials], uv_sets=["UVMap"], triangles=tris, vertices=len(o.data.vertices), geometry_sha256=h, collision=dict(type="UCX convex hulls", hulls=len(hulls)), lod="Nanite on; low-poly on purpose", bands_used=[b["name"] for b in s.L["bands"] if b["name"] in s.used], provenance=PROVENANCE, status="built", unverified=["Unreal Engine import and in-engine look (no Unreal in the build environment)"])); print(name, tris, "triangles", len(hulls), "hulls", len(info[-1]["bands_used"]), "bands")
            if not a.no_render: K.setup_render(1500, 860 if hi[2] < 2.2 else 1000, a.samples, a.threads); K.frame_preview([o], os.path.join(a.out, "previews", name + ".png"), az=az, eye=1.5, lens=42, fill=.86); sheet == "TrimIronCopper" and K.frame_preview([o], os.path.join(a.out, "previews", name + "_Roof.png"), az=-62., eye=4.4, lens=42, fill=.86, refs=False)
            for f in glob.glob(os.path.join(a.out, "previews", name + "*.png")):      # 256 colours, as in the batches
                with Image.open(f) as im: q = None if im.mode == "P" else small(im.convert("RGB"))
                if q: q.save(f, optimize=True)
            o.hide_render = True; bpy.data.objects.remove(o)
    finally: shutil.rmtree(link)
    manifest(a.out, info); tmp = tempfile.mkdtemp()                                  # the FBX check of tool M decides about the status
    try:
        subprocess.run([sys.executable, os.path.join(ROOT, "tools", "M_fbx_validator", "orra_validate.py"), a.out, "--out", tmp, "--quiet"], check=False)
        with open(os.path.join(tmp, "validation_report.json"), encoding="utf-8") as f: rep = json.load(f)
    finally: shutil.rmtree(tmp)
    for x, q in zip(info, rep["assets"]): w = [c["check"] + ": " + c["reason"] for c in q["checks"] if c["level"] == "WARN"]; bad = [c["check"] + ": " + c["reason"] for c in q["checks"] if c["level"] == "FAIL"]; x["status"] = "failed" if bad else "validated"; x["validation"] = dict(tool="M_fbx_validator " + rep["version"], result=q["result"], warnings=w, failures=bad); print(x["name"], q["result"], *(w + bad), sep="\n   ")
    manifest(a.out, info)


if __name__ == "__main__": main()
