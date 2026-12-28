"""Street sections with the measured Bellmouth profile. Metres, Blender axes, z = 0 is the crown of the road, +X is the travel direction.

Measured in Unreal and used here:  road span between the gutters 4.166, gutter 0.152 each side, kerb face at +/-2.235, kerb body 0.206 each side, total 4.882, kerb top +0.065;
                                   quay roadbed 4.00 including its drain, module 6.00, nothing below -0.18.
Not in the measurements, chosen here: road edge 0.030 below the crown (EDGE), gutter bottom 0.050 below the crown (GUT).
"""
import math
import numpy as np
from orra_core import *
import roads_v1 as R1
import roads_v2 as R2
from roads_v2 import SETT, JOINT, sett, calm

RH, GW, KW, KT = 2.083, .152, .206, .065; FACE = RH + GW; HALF = FACE + KW; EDGE, GUT = .030, .050
BASE = -.22
cam = lambda y: -EDGE * np.clip(np.abs(np.asarray(y, float)) / RH, 0, 1) ** 2
def dish(y):
    """Gutter bed for y measured from the road edge outwards."""
    t = np.clip(np.asarray(y, float) / GW, 0, 1); return -EDGE - (GUT - EDGE) * np.sin(np.pi * t) ** .8 - .002 * t

# ------------------------------------------------------------------ fitting: mitred ends and vertical bends
def fit_fn(L, h0=0., h1=0., bend=0., dz=0.):
    """Vertex function. h0, h1 = half of the pitch change at the start and end joint (radians, positive where the street turns upwards); bend = arc over the whole length. dz = height of the piece above the crown."""
    def f(V):
        V = np.array(V, float); z = V[:, 2] + dz; u = np.clip(V[:, 0] / L, 0, 1); x = V[:, 0] + z * (math.tan(h0) * (1 - u) - math.tan(h1) * u)
        if bend: R = L / bend; a = x / R; return np.c_[(R - z) * np.sin(a), V[:, 1], R - (R - z) * np.cos(a) - dz]
        return np.c_[x, V[:, 1], V[:, 2]]
    return f

def fitted(b, hulls, L, h0=0., h1=0., bend=0., dz=0.):
    f = fit_fn(L, h0, h1, bend, dz); b.deform(f); out = []
    for h in hulls:                                                                     # a bent piece needs its hulls in short lengths
        h = np.array(h, float); n = 2 if bend else 1
        for k in range(n): q = h.copy(); q[:, 0] = np.clip(q[:, 0] / L, 0, 1) * L / n + k * L / n; out.append(f(q))
    e = f(np.array([[L, 0, -dz]]))[0]; return out, e, A3((math.cos(bend), 0, math.sin(bend)))
A3 = lambda v: tuple(round(float(q), 5) for q in v)

def note(L, h0, h1, bend):
    if bend: return f" Bends by {abs(math.degrees(bend)):.2f} degrees over {L * 100:.0f} cm ({'the street flattens or turns upwards' if bend > 0 else 'the street tips downwards'}). Give it the pitch of the piece before it; the piece after it gets that pitch {'+' if bend > 0 else '-'} {abs(math.degrees(bend)):.2f} degrees and starts at the `end` point."
    return (f" End cut for a pitch change of {math.degrees(h1) * 2:+.2f} degrees." if h1 else "") + " Pitch it about its own pivot; the next piece starts at its end joint. Up to 5 degrees between two square ends."

# ------------------------------------------------------------------ surfaces
def und(X, Y, seed, L): return .0040 * fbm3(np.stack([np.ravel(X) * 1.9, np.ravel(Y) * 1.3, 0 * np.ravel(X) + seed % 97], 1), 63, 2).reshape(np.shape(X)) * np.sin(np.pi * np.clip(np.asarray(X) / L, 0, 1))
BEDCOL = lambda seed: (lambda X, Y, Z: np.stack([0 * X + .12, .28 + .5 * fbm3(np.stack([X.ravel() * 3, Y.ravel() * 3, 0 * X.ravel() + 3], 1), seed % 911, 2).reshape(X.shape), 0 * X + .35, 0 * X + .5], -1))

def paving(b, L, seed, x0=0., grip=False, n=None):
    """Courses across the road. Inside a piece they bow uphill like real sett paving on a slope; at both joints they are straight."""
    n = n or max(1, int(round((L - x0) * 9))); w = (L - x0) / n; bow = lambda i, y: -.030 * math.sin(math.pi * i / n) ** 1. * (1 - (y / RH) ** 2)
    for i in range(n):
        y = -RH; r0 = np.random.default_rng(key_seed(seed, "row", i)); hi = grip and i % 3 == 0
        for j, l in enumerate(split_len(2 * RH, *((.15, .235) if not hi else (.24, .36)), r0)):
            sid = key_seed(seed, i, j); r = np.random.default_rng(sid); q = np.array([(x0 + i * w + bow(i, y), y), (x0 + (i + 1) * w + bow(i + 1, y), y), (x0 + (i + 1) * w + bow(i + 1, y + l), y + l), (x0 + i * w + bow(i, y + l), y + l)]); p = inset_poly(q, r.uniform(.0025, .0048)); c = poly_centroid(p)
            sett(b, p, float(und(c[0], c[1], seed, L)) + r.uniform(-.0025, .0025) + (.011 if hi else 0.), SETT, sid, n=12, moss=.34 if r.random() < .18 else .10, wet=.10, rr=.018 if hi else .013); y += l

def road(b, L, seed, fill):
    """Bed plus whatever fill(b) lays on it, crowned as a whole."""
    g = Buf(); field(g, 0, L, -RH, RH, .13, lambda X, Y: -.0125 + und(X, Y, seed, L), JOINT, BEDCOL(seed), skirt=.20); fill(g); b.merge(g.deform(lambda V: np.c_[V[:, :2], V[:, 2] + cam(V[:, 1])]))

def cutlist(L, lo, hi, seed): return (lambda q: list(zip(q[:-1], q[1:])))(np.r_[0, np.cumsum(split_len(L, lo, hi, np.random.default_rng(seed)))]) if L > hi else [(0., L)]

def edge(b, L, seed, side=1, y0=RH, grate=False, kerb=None, cover=False, gfade=None):
    """Gutter and kerb of one side, y outwards from y0. kerb(x) = top height, gfade(x) = 0..1 how deep the gutter is."""
    g = Buf(); prism(g, rect(0, L, .003, GW + KW - .004), (np.array([0, 0, -.066 if not grate else -.078]), np.eye(3)), .150, JOINT, 7, grime=.9, wet=.5); gx = (L / 2 - .25, L / 2 + .25) if grate else None; k = kerb or (lambda x: 0 * np.asarray(x) + KT); gf = gfade or (lambda x: 0 * np.asarray(x) + 1.)
    cs = cutlist(L, .40, .60, key_seed(seed, "g", side)) if not grate else [(0., gx[0]), (gx[1], L)]
    for i, (u, v) in enumerate(cs):
        s = Buf(); block(s, (v - u - .006, GW - .003, .15), ((u + v) / 2, GW / 2, -.075), mat=LIME, seed=key_seed(seed, "gs", side, i), r=.007, step=(.08, .022, .15), amp=.0018, freq=9, chips=.005, grime=.45, skip="z-"); g.merge(s.deform(lambda V: np.c_[V[:, :2], V[:, 2] + (dish(V[:, 1]) * gf(V[:, 0]) + (1 - gf(V[:, 0])) * -EDGE) * np.clip((V[:, 2] + .15) / .15, 0, 1)]))
    if cover:                                                                           # crossing: flush cover stones with a slot along the flow
        for i, (u, v) in enumerate(((0, L / 2), (L / 2, L))):
            for q, (a, c) in enumerate(((.003, .068), (.084, GW - .002))): block(g, (v - u - .006, c - a, .034), ((u + v) / 2, (a + c) / 2, -EDGE + .002 - .017), mat=LIME, seed=key_seed(seed, "cv", side, i, q), r=.005, step=(.08, .04, .04), amp=.0012, chips=.004, grime=.4, wet=.15)
    if grate:
        z = -.034; a, c = gx; m = .012; [beam(g, (a, y, z - .020), (c, y, z - .020), .014, .040, IRON, key_seed(seed, "gr", side, y), step=(.06, .02, .02), r=.003, amp=.0005, chips=.001) for y in (m, GW - m)]; [beam(g, (x, m, z - .020), (x, GW - m, z - .020), .014, .040, IRON, key_seed(seed, "ge", side, x), step=(.05, .02, .02), r=.003, amp=.0005, chips=.001) for x in (a + .008, c - .008)]
        n = 13; rk = rot("y", math.radians(-24)); [block(g, (.011, GW - 2 * m - .010, .030), (a + .008 + (i + 1) * (c - a - .016) / (n + 1), GW / 2, z - .018), rk, IRON, key_seed(seed, "gb", side, i), r=.003, step=(.02, .05, .03), amp=.0004, chips=.001, grime=.3, wet=.3) for i in range(n)]
    xs = np.linspace(0, L, 9 if kerb else 2); kz = k(xs) - .020                           # mortar between the kerb stones; it stands on the bed, so that the two show no doubled end faces
    zl = -.066 if not grate else -.078; [prism(g, [(x0, zl), (x1, zl), (x1, float(z1)), (x0, float(z0))], (np.array([0, GW + .012, 0]), np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)), KW - .024, JOINT, 7, grime=.8) for x0, x1, z0, z1 in zip(xs[:-1], xs[1:], kz[:-1], kz[1:])]
    for i, (u, v) in enumerate(cutlist(L, .42, .62, key_seed(seed, "k", side))):
        r = np.random.default_rng(key_seed(seed, "ks", side, i)); s = Buf(); h = .26; block(s, (v - u - .006, KW - .002, h), ((u + v) / 2, GW + KW / 2 + r.uniform(-.0008, .0008), KT - h / 2 + r.uniform(-.0015, .0015)), mat=LIME, seed=key_seed(seed, "kb", side, i), r=.016, step=(.08, .052, .09), amp=.0028, freq=8, chips=.010, moss=.18, grime=.5, wet=.06, skip="z-"); g.merge(s.deform(lambda V: np.c_[V[:, :2], V[:, 2] + (k(V[:, 0]) - KT) * np.clip((V[:, 2] - KT + h) / h, 0, 1)]))
    g.paint(lambda V, C: C + np.stack([.75 * sstep(-.036, -.048, V[:, 2]) * (V[:, 1] < GW) * (V[:, 2] > -.075), .16 * sstep(-.030, -.044, V[:, 2]) * (V[:, 1] < GW) + .20 * sstep(.03, -.03, V[:, 2]) * (V[:, 1] > GW), .15 * sstep(-.03, -.06, V[:, 2]), 0 * V[:, 0]], 1))
    b.merge(g.xform(np.diag([1., side, 1.]), (0, side * y0, 0)))

def hull_road(L): ys = np.linspace(-RH, RH, 7); return [(x, y, z) for x in (0, L) for y, z in [(y, float(cam(y))) for y in ys] + [(-RH, BASE), (RH, BASE)]]
def hull_edge(L, side, y0=RH, kt=(KT, KT), gut=True):
    Y = lambda y: side * (y0 + y); m = GW / 2; zb, zm = -EDGE, float(dish(m)); g = [[(x, Y(y), z) for x in (0, L) for y, z in ((a, za), (c, zc), (a, BASE), (c, BASE))] for a, za, c, zc in ((0, zb, m, zm), (m, zm, GW, zb))] if gut else [[(x, Y(y), z) for x in (0, L) for y in (0, GW) for z in (zb + .002, BASE)]]
    return g + [[(x, Y(y), z) for x, t in ((0, kt[0]), (L, kt[1])) for y in (GW, GW + KW) for z in (t, BASE)]]
def con(L, e, d, *more): return [("start", (0, 0, 0), (-1, 0, 0)), ("end", A3(e), d)] + list(more)
SV = dict(ground_z=-.10, fill=.86, az=-42, eye=1.9, refs=False, lens=42)
SPIV = "start joint on the centre line, z = 0 at the crown of the road"
MOD = lambda L, W, *a: None if any(a) else (L, W, 0)

def rise_street(seed, L=1., var=0, grip=False, grate=False, h0=0., h1=0., bend=0.):
    b = Buf(); s = key_seed(seed, var); road(b, L, s, lambda g: paving(g, L, s, grip=grip)); [edge(b, L, s, k, grate=grate) for k in (-1, 1)]; calm(b); hu, e, d = fitted(b, [hull_road(L)] + hull_edge(L, 1) + hull_edge(L, -1), L, h0, h1, bend)
    t = "Whole street section in one mesh: crowned road 4.166 m, gutter 0.152 m and kerb 0.206 m on both sides, 4.882 m in total, kerb top 0.065 m above the crown." + (" Every third course is a raised row of longer stones, for grip on steep stretches." if grip else "") + (" A cast grate of 50 x 15 cm sits in each gutter, bars raked against the flow, dark sump included." if grate else "")
    return dict(buf=b, hulls=hu, module=MOD(L, 2 * HALF, h0, h1, bend), tiles=("x",) if not (h0 or h1 or bend or grate) else (), pivot=SPIV, connections=con(L, e, d, ("walk left", (L / 2, HALF, KT), (0, 1, 0)), ("walk right", (L / 2, -HALF, KT), (0, -1, 0))), view=dict(SV), close=dict(at=(L / 2, -RH, 0), az=-165, dist=1.3), sharp=40. if grate else 52., notes=t + note(L, h0, h1, bend))

def rise_edge(seed, L=1., var=0, h0=0., h1=0., bend=0.):
    b = Buf(); s = key_seed(seed, var); edge(b, L, s, 1, y0=0.); calm(b); hu, e, d = fitted(b, hull_edge(L, 1, 0.), L, h0, h1, bend)
    return dict(buf=b, hulls=hu, module=MOD(L, 0, h0, h1, bend), tiles=("x",), pivot="start joint on the edge of the road paving (y = 0), z = 0 at the crown of the road; place it at y = 2.083", connections=con(L, e, d, ("walk", (L / 2, GW + KW, KT), (0, 1, 0))), view=dict(ground_z=-.215, az=-118, fill=1.0, eye=1.25, refs=False), close=dict(at=(L / 2, .15, 0), az=-105, dist=1.0),
        notes="Only the gutter and the kerb of the measured section, 0.358 m wide, to put beside paving that already exists in Bellmouth. The gutter lip is 0.030 m below the crown: compare that with the real edge of the paving before use. For the other side turn it by 180 degrees and place it at the end joint." + note(L, h0, h1, bend))

def rise_return(seed, R=.60):
    """90 degree kerb return, pavement inside the bend. R = radius of the back of the kerb."""
    W = GW + KW; a = math.pi / 2; Lm = (R + .20) * a; b = Buf(); edge(b, Lm, seed, 1, y0=0.); calm(b)
    k = [i for i in range(len(b.V)) if b.mats[b.M[i][0]] != JOINT]; h = Buf()                                 # the bedding has corners only: short pieces for the bend
    V, F, U, C, M = b.arrays(); ok = np.array([b.mats[m] != JOINT for m in M]); h.mats = list(b.mats); h.V, h.F, h.U, h.C, h.M, h.n = [V], [F[ok]], [U[ok]], [C], [M[ok]], len(V); g = Buf(); N = 14
    for i in range(N): prism(g, rect(Lm * i / N, Lm * (i + 1) / N, .003, W - .004), (np.array([0, 0, -.078]), np.eye(3)), .142, JOINT, 7, grime=.9, wet=.5)
    calm(g); h.merge(g)
    def f(V): V = np.asarray(V, float); t = V[:, 0] / Lm * a; q = R + W - V[:, 1]; return np.c_[q * np.sin(t), R + W - q * np.cos(t), V[:, 2]]
    h.deform(f); hu = []; n = 4
    for i in range(n):
        for q in hull_edge(Lm / n, 1, 0.): q = np.array(q, float); q[:, 0] += i * Lm / n; hu.append(f(q))
    e = f([[Lm, 0, 0.]])[0]
    return dict(buf=h, hulls=hu, module=None, pivot="start joint on the road edge (y = 0), z = 0 at the crown of the road; tangent along +X", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", A3(e), (0, 1, 0))], view=dict(ground_z=-.215, az=-115, fill=1.05, eye=1.5, refs=False), close=dict(at=A3(f([[Lm / 2, .2, 0]])[0]), az=-60, dist=1.1),
        notes="Kerb and gutter turn 90 degrees into a side street, pavement inside the bend. Radius 0.60 m at the back of the kerb, 0.806 m at its face. Same profile as RiseEdge and RiseStreet. Lay it level or tilt it as a whole.")

def rise_cross(seed, edge=False):
    b = Buf(); s = key_seed(seed, "edge" if edge else "walk"); KL = -EDGE + .005
    def lay(g, x0, x1, n, tag):
        w = (x1 - x0) / n; P = []
        for i in range(n):
            y = -RH
            for j, l in enumerate(split_len(2 * RH, .46, .80, np.random.default_rng(key_seed(s, tag, i)))): P.append((rect(x0 + i * w, x0 + (i + 1) * w, y, y + l), key_seed(s, tag, i, j))); y += l
        set_detail(.7); R1.lay_slabs(g, P, thick=.05, joint=.009, moss=.14, wet=.10, rr=.009, chips=.007, amp=.0022); set_detail(1.)
    if edge: road(b, 1., s, lambda g: (lay(g, 0, .2, 1, "e"), paving(g, 1., s, x0=.2)))
    else: road(b, 1., s, lambda g: lay(g, 0, 1., 3, "w"))
    kf = (lambda x: KT + (KL - KT) * sstep(0, 1, np.asarray(x))) if edge else (lambda x: 0 * np.asarray(x) + KL); [EDGE_FN(b, 1., s, k, kerb=kf, cover=not edge) for k in (-1, 1)]; calm(b)
    return dict(buf=b, hulls=[hull_road(1.)] + [h for k in (1, -1) for h in hull_edge(1., k, kt=(KT, KL) if edge else (KL, KL), gut=edge)], module=(1, 2 * HALF, 0), tiles=() if edge else ("x",), pivot=SPIV + "; people cross along Y", connections=con(1., (1, 0, 0), (1, 0, 0), ("walk left", (.5, HALF, KL), (0, 1, 0)), ("walk right", (.5, -HALF, KL), (0, -1, 0))), view=dict(SV), close=dict(at=(.5, -RH, 0), az=-165, dist=1.3),
        notes=("Approach to a crossing: both kerbs come down along +X, a pale stone band warns drivers. At the far end of the crossing use it turned by 180 degrees, placed at the end joint." if edge else "Walking strip of the crossing: pale flags, kerbs down to 5 mm, gutters bridged by flush stones with a 16 mm slot so the water still runs through. Repeat it for a wider crossing.") + " Beside it: RiseWalk_RampFlareL, RampMid1m, RampFlareR." + note(1., 0, 0, 0))
EDGE_FN = edge

# ------------------------------------------------------------------ narrow pavements
def walk_slabs(b, L, W, s, zf=None, var=0, thick=.05, ys=None, row0=None):
    set_detail(.7); r = np.random.default_rng(s); hs = ys or (split_len(W, .28, .44, r) if W > .44 else [W]); y = 0; P = []
    for i, h in enumerate(hs):
        x = 0
        for j, l in enumerate(row0 if row0 and i == 0 else split_len(L, .38, .62, np.random.default_rng(key_seed(s, i))) if L > .62 and (i + var) % 3 else [L]): P.append((rect(x, x + l, y, y + h), key_seed(s, i, j))); x += l
        y += h
    R1.lay_slabs(b, P, zfn=zf, thick=thick, joint=.009, moss=.16, chips=.007, amp=.0022); set_detail(1.)
WBED = lambda X, Y, Z: np.stack([0 * X + .1, .35 + 0 * X, 0 * X + .35, 0 * X + .5], -1)
WPIV = "start joint on the kerb side (y = 0), z = 0 at the walking surface; place it at y = 2.441, z = 0.065 of a RiseStreet piece"

def rise_walk(seed, W=1.2, L=1., var=0, h0=0., h1=0., bend=0.):
    b = Buf(); s = key_seed(seed, var); field(b, 0, L, 0, W, .125, lambda X, Y: 0 * X - .017, JOINT, WBED, skirt=.20); walk_slabs(b, L, W, s, var=var); calm(b); hu, e, d = fitted(b, [box_hull(0, L, 0, W, BASE, 0)], L, h0, h1, bend, KT); e = fit_fn(L, h0, h1, bend, KT)(np.array([[L, 0, 0.]]))[0]          # end joint on the walking surface, like the start joint
    return dict(buf=b, hulls=hu, module=MOD(L, W, h0, h1, bend), tiles=("x",) if not (h0 or h1 or bend) else (), pivot=WPIV, connections=con(L, e, d, ("kerb", (L / 2, 0, 0), (0, -1, 0)), ("house side", (L / 2, W, 0), (0, 1, 0))), view=dict(ground_z=-.05, fill=1.15, az=-50, eye=1.3, refs=False, lens=42), close=dict(at=(L / 2, W / 2, 0), dist=1.4), notes=f"Pavement {W * 100:.0f} cm wide for places where 2 m do not fit. Street plus two of these: {2 * HALF + 2 * W:.2f} m." + (note(L, h0, h1, bend) if not bend else f" Same {abs(math.degrees(bend)):.2f} degree bend as the street piece of the same name, 0.065 m above it: place it with the pitch of that street piece."))

def walk_ramp(seed, side=0, W=1.2):
    """Ramp to the lowered kerb, 1:12. side 0 = middle, -1 = left flare (comes down along +X), +1 = right flare."""
    D = KT + EDGE - .005; RUN = D * 12; dr = (lambda x: 0 * np.asarray(x, float)) if side == 0 else (lambda x: 1 - sstep(0, 1, np.asarray(x))) if side < 0 else (lambda x: sstep(0, 1, np.asarray(x))); zf = lambda X, Y: -D + D * np.minimum(np.maximum(np.clip(np.asarray(Y) / RUN, 0, 1), dr(X)), 1.)
    b = Buf(); s = key_seed(seed, side); field(b, 0, 1, 0, W, .125 if side == 0 else .1, lambda X, Y: zf(X, Y) - .017, JOINT, WBED, skirt=.14); walk_slabs(b, 1., W, s, zf=lambda X, Y: zf(X, Y), var=1 + side, ys=[.38, .36, W - .74], row0=None if side else [.5, .5])          # the joint lies between the two groups of ribs
    if side == 0:
        for j in range(6): y = .06 + j * .058; [block(b, (.44, .024, .011), (.25 + .5 * k, y, float(zf(.5, y)) + .003), rot("x", math.atan(1 / 12)), LIME, key_seed(s, "rib", k, j), r=.0045, step=(.12, .02, .02), amp=.0006, chips=.003, grime=.25, skip="z-") for k in range(2)]
    calm(b); lo = lambda P: list(P) + [(p[0], p[1], BASE) for p in P]; Z = lambda x, y: (x, y, float(zf(x, y)))
    if side == 0: hu = [lo([Z(0, 0), Z(1, 0), Z(0, RUN), Z(1, RUN)]), box_hull(0, 1, RUN, W, BASE, 0)]
    else: hi, lw = (0., 1.) if side < 0 else (1., 0.); hu = [lo([(hi, 0, 0), (lw, 0, -D), (lw, RUN, 0), (hi, RUN, 0)]), box_hull(0, 1, RUN, W, BASE, 0)]
    return dict(buf=b, hulls=hu, module=(1, W, 0), tiles=("x",) if side == 0 else (), pivot=WPIV, connections=con(1., (1, 0, 0), (1, 0, 0), ("house side", (.5, W, 0), (0, 1, 0))), view=dict(ground_z=-.13, fill=1.15, az=-60, eye=1.2, refs=False, lens=42), close=dict(at=(.5, .5, 0), az=-105, dist=1.4), notes=("Middle piece: ramp 1:12 down to the lowered kerb, with a ribbed warning strip. Repeat it as often as RiseStreet_CrossWalk1m." if side == 0 else f"{'Left' if side < 0 else 'Right'} flare beside RiseStreet_CrossEdge1m: the pavement {'comes down' if side < 0 else 'rises'} along +X.") + " Order along +X: FlareL, Mid, FlareR. 1.20 m wide.")

# ------------------------------------------------------------------ ends of a street: taper stones
TL = 1.5; TD = .05
tz = lambda x: -TD * np.clip(np.asarray(x, float) / TL, 0, 1)
TNOTE = f" Closes the open end of a street: over {TL:.1f} m it comes down {TD * 100:.0f} cm to the ground that is already there, and the last row is a band of large bevelled stones. The open face ends 0.22 m deep, so sink it into the ground. At the other end of the street turn it by 180 degrees."
def nose(b, y0, y1, seed, zf, wst=.30, lo=.5, hi=.8):
    """Last row: big stones whose outer edge is worn down."""
    y = y0
    for j, l in enumerate(split_len(y1 - y0, lo, hi, np.random.default_rng(seed)) if y1 - y0 > hi else [y1 - y0]):
        g = Buf(); block(g, (wst - .006, l - .008, .22), (TL - wst / 2, y + l / 2, -.11), mat=LIME, seed=key_seed(seed, "n", j), r=.014, step=(.05, .08, .11), amp=.0028, freq=8, chips=.010, moss=.2, grime=.45, skip="z-"); u = lambda V: np.clip((V[:, 0] - (TL - .10)) / .10, 0, 1); b.merge(g.deform(lambda V: np.c_[V[:, :2], V[:, 2] + (zf(V[:, 0], V[:, 1]) - .018 * u(V) ** 2) * np.clip((V[:, 2] + .22) / .22, 0, 1)])); y += l

def rise_taper(seed):
    b = Buf(); x1 = TL - .30; f = lambda x: np.clip(np.asarray(x, float) / TL, 0, 1); zf = lambda x, y: tz(x) + cam(y) * (1 - f(x)); kt = lambda x: KT + (-TD - KT) * sstep(0, 1, f(x) * 1.15)
    def fill(g): paving(g, x1, seed, n=11)
    g = Buf(); field(g, 0, TL - .01, -RH, RH, .13, lambda X, Y: -.0125 + 0 * X, JOINT, BEDCOL(seed), skirt=.17); fill(g); b.merge(g.deform(lambda V: np.c_[V[:, :2], V[:, 2] + zf(V[:, 0], V[:, 1])])); nose(b, -RH, RH, seed, zf)
    for k in (-1, 1):
        g = Buf(); edge(g, x1, key_seed(seed, "e"), k, kerb=kt, gfade=lambda x: 1 - f(x)); b.merge(g.deform(lambda V: np.c_[V[:, :2], V[:, 2] + np.where(np.abs(V[:, 1]) < FACE, (tz(V[:, 0]) + EDGE * f(V[:, 0])) * np.clip((V[:, 2] + .15) / .12, 0, 1), 0)])); nose(b, *sorted((k * RH, k * HALF)), key_seed(seed, "n", k), lambda x, y: tz(x), lo=.3, hi=.5)
    calm(b); hs = [[(x, y, float(zf(x, y))) for x in (0, TL) for y in np.linspace(-RH, RH, 7)] + [(x, y, BASE) for x in (0, TL) for y in (-RH, RH)]] + [[(x, k * y, z) for x, t in ((0, KT), (x1, float(kt(x1))), (TL, -TD)) for y in (FACE, HALF) for z in (t, BASE)] for k in (-1, 1)] + [[(x, k * y, z) for x, t in ((0, -.042), (TL, -TD)) for y in (RH, FACE) for z in (t, BASE)] for k in (-1, 1)]
    return dict(buf=b, hulls=hs, module=None, pivot=SPIV, connections=[("start", (0, 0, 0), (-1, 0, 0))], view=dict(SV, az=-25), close=dict(at=(TL - .3, -RH, -.05), az=-30, dist=1.6), notes="Entry piece for RiseStreet: the kerbs sink to the ground, the gutters run out flat." + TNOTE)

def walk_taper(seed, W=1.2, drop=KT + TD, kit=False):
    b = Buf(); zf = lambda X, Y=0: -drop * np.clip(np.asarray(X, float) / TL, 0, 1); x1 = TL - .30; field(b, 0, TL - .01, 0, W, .15, lambda X, Y: zf(X) - .017, JOINT, WBED, skirt=.10); walk_slabs(b, x1, W, seed, zf=lambda X, Y: zf(X)); nose(b, 0, W, seed, zf); calm(b); lo = BASE - (.12 if kit else 0)
    return dict(buf=b, hulls=[[(x, y, z) for x, t in ((0, 0.), (TL, -drop)) for y in (0, W) for z in (t, min(-.22, -drop - .10))]], module=None, pivot="start joint on the kerb side (y = 0), z = 0 at the walking surface; " + ("place it at y = 2.5, z = 0.12 of a PitchRoad piece" if kit else "place it at y = 2.441, z = 0.065 of a RiseStreet piece"), connections=[("start", (0, 0, 0), (-1, 0, 0))], view=dict(ground_z=-drop - .03, fill=1.05, az=-35, eye=1.3, refs=False, lens=42), close=dict(at=(TL - .3, W / 2, -drop), az=-30, dist=1.4),
        notes=f"Entry piece for {'PitchPave' if kit else 'RiseWalk'}, {W:.2f} m wide, slope 1:{TL / drop:.0f}." + TNOTE + f" Turned by 180 degrees it covers y = 0 to {-W:.1f}: shift it by {W:.1f} m to keep it on the same side.")

def kit_road_taper(seed, W=4.):
    b = Buf(); x1 = TL - .30; zf = lambda X, Y=0: -TD * np.clip(np.asarray(X, float) / TL, 0, 1); g = Buf(); field(g, 0, TL - .01, -W / 2, W / 2, .13, lambda X, Y: -.0125 + 0 * X, JOINT, BEDCOL(seed), skirt=.17); R2.rows(g, 0, x1, 11, W, seed, .15, .235); b.merge(g.deform(lambda V: np.c_[V[:, :2], V[:, 2] + zf(V[:, 0])])); nose(b, -W / 2, W / 2, seed, zf); calm(b)
    return dict(buf=b, hulls=[[(x, y, z) for x, t in ((0, 0.), (TL, -TD)) for y in (-W / 2, W / 2) for z in (t, BASE)]], module=None, pivot="start joint on the centre line, z = 0 at the walking surface", connections=[("start", (0, 0, 0), (-1, 0, 0))], view=dict(SV, az=-25), close=dict(at=(TL - .3, 0, -.05), az=-30, dist=1.6), notes=f"Entry piece for the {W:.0f} m road of Batch_006." + TNOTE)

def kit_kerb_taper(seed, right=False):
    """Kerb and gutter of Batch_006 running out: L = pavement on +Y, R = mirrored."""
    b = Buf(); x1 = TL - .30; f = lambda x: np.clip(np.asarray(x, float) / TL, 0, 1); kt = lambda x: R2.KERB_H + (-TD - R2.KERB_H) * f(x) ** 1.1; R2.kd_bed(b, x1)
    for i, (u, v) in enumerate(((0, .6), (.6, x1))):
        g = Buf(); block(g, (v - u - .007, R2.CH_W - .004, .16), ((u + v) / 2, R2.CH_W / 2, -.08), mat=LIME, seed=key_seed(seed, "g", i), r=.009, step=(.09, .034, .16), amp=.0022, freq=9, chips=.007, grime=.45, skip="z-"); b.merge(g.deform(lambda V: np.c_[V[:, :2], V[:, 2] - (R2.dish(V[:, 1]) * (1 - f(V[:, 0])) + TD * f(V[:, 0])) * np.clip((V[:, 2] + .16) / .16, 0, 1)])); R2.kerb_stone(b, u, v, key_seed(seed, "k", i), topfn=kt)
    nose(b, 0, R2.KD_W, seed, lambda x, y=0: -TD * f(x), lo=.4, hi=.6); calm(R2.damp(b)); hs = [[(x, y, z) for x, t in ((0, -.04), (TL, -TD)) for y in (0, R2.CH_W) for z in (t, -.18)], [(x, y, z) for x, t in ((0, R2.KERB_H), (x1, float(kt(x1))), (TL, -TD)) for y in (R2.CH_W, R2.KD_W) for z in (t, -.18)]]
    if right: b.xform(np.diag([1., -1., 1.])); hs = [[(x, -y, z) for x, y, z in h] for h in hs]
    return dict(buf=b, hulls=hs, module=None, pivot="start joint on the road edge (y = 0), z = 0 road level; " + ("pavement on -Y, place it at y = -2.0" if right else "pavement on +Y, place it at y = +2.0"), connections=[("start", (0, 0, 0), (-1, 0, 0))], view=dict(ground_z=-.215, az=-40 if not right else -60, fill=1., eye=1.3, refs=False), close=dict(at=(TL - .4, .2 * (-1 if right else 1), 0), az=-40, dist=1.2), notes=f"{'Right' if right else 'Left'} end piece for the KerbDrain run of Batch_006, seen along +X." + TNOTE + " Turned by 180 degrees the left piece becomes the right one of the other end.")

# ------------------------------------------------------------------ quay: everything inside 4.00 m
QC = .30
qd = lambda t: np.interp(t, np.linspace(0, 1, 13), -.004 - .026 * np.sin(np.linspace(0, 1, 13) * math.pi * .62) ** .9)
def quay_street(seed, var=0, grate=False):
    b = Buf(); s = key_seed(seed, var); y1 = 2. - QC; field(b, 0, 1, -2, y1, .14, lambda X, Y: 0 * X - .017, JOINT, WBED, skirt=.15); P = []
    for i in range(2):
        y = -2.
        for j, l in enumerate(split_len(4. - QC, .52, .98, np.random.default_rng(key_seed(s, i)))): P.append((rect(i * .5, i * .5 + .5, y, y + l), key_seed(s, i, j))); y += l
    set_detail(.6); R1.lay_slabs(b, P, thick=.05, joint=.010, moss=.12, wet=.14, rr=.010, chips=.008, amp=.0024); set_detail(1.); prism(b, rect(0, 1, y1, 1.997), (np.array([0, 0, -.060]), np.eye(3)), .108, JOINT, 7, grime=.9, wet=.5); a, c = .25, .75
    for i, (u, v) in enumerate(((0, .5), (.5, 1.)) if not grate else ((0, a), (c, 1.))):
        g = Buf(); block(g, (v - u - .007, QC - .005, .12), ((u + v) / 2, y1 + QC / 2, -.06), mat=LIME, seed=key_seed(s, "c", i), r=.008, step=(.09, .03, .12), amp=.0020, freq=9, chips=.006, grime=.45, skip="z-"); b.merge(g.deform(lambda V: np.c_[V[:, :2], V[:, 2] + qd((V[:, 1] - y1) / QC) * np.clip((V[:, 2] + .12) / .12, 0, 1)]))
    if grate: set_detail(.5); g = R1.drain_grate(seed)["buf"]; set_detail(1.); g.deform(lambda V: np.c_[V[:, 0] + a, y1 + .004 + V[:, 1] * (QC - .008) / .34, np.maximum(V[:, 2] - .016 , -.150)]); b.merge(g)
    b.paint(lambda V, C: C + np.stack([.6 * sstep(-.012, -.028, V[:, 2]) * (V[:, 1] > y1 + .01) * (V[:, 2] > -.06), .15 * (V[:, 1] > y1 + .1) * (V[:, 2] > -.06), 0 * V[:, 0], 0 * V[:, 0]], 1)); calm(b); m = y1 + QC * .5
    return dict(buf=b, hulls=[box_hull(0, 1, -2, y1, -.17, 0), [(x, y, z) for x in (0, 1) for y, z in ((y1, -.004), (m, float(qd(.5))), (y1, -.17), (m, -.17))], [(x, y, z) for x in (0, 1) for y, z in ((m, float(qd(.5))), (2., float(qd(1.))), (m, -.17), (2., -.17))]], module=(1, 4, 0), tiles=("x",) if not grate else (), pivot="start joint on the centre line, z = 0 at the walking surface; the open channel lies along y = +2.0", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (1, 0, 0), (1, 0, 0)), ("inlet side", (.5, 2., float(qd(1.))), (0, 1, 0))], view=dict(SV, ground_z=-.05, az=35), close=dict(at=(.5, 1.7, 0), az=165, dist=1.4), sharp=40. if grate else 52.,
        notes="Quay roadbed, 4.00 m wide with its drainage inside that width: 3.70 m of large flags and a 0.30 m open channel that lies against the existing edge with the side inlet. The channel passes in front of the inlet wherever it is, 2.5 cm below the paving, so the inlet stays visible and gets the water. Nothing rises above the paving; the piece is 0.17 m deep. Six pieces fill one 6 m quay module." + (" With a cast grate and a dark sump in the channel." if grate else ""))

def quay_drain(seed, layon=False, end=False):
    """Slot drain 0.30 m wide. layon = 8 mm high, lies on existing paving without cutting it."""
    b = Buf(); L = .30 if end else 1.; W, sl = .30, .024; H = .008; top = H if layon else 0.
    if layon:
        yb = np.array([-W / 2, -W / 2 + .030, -sl / 2]); nx = max(2, int(L / .06)) + 1
        for side in (-1, 1):
            cs = [(0, L)] if end else [(0, .48), (.48, 1.)] if side > 0 else [(0, .62), (.62, 1.)]
            for i, (u, v) in enumerate(cs):
                g = Buf(); w = W / 2 - sl / 2; block(g, (v - u - .004, w, .030), ((u + v) / 2, side * (sl / 2 + w / 2), top - .015), mat=LIME, seed=key_seed(seed, side, i), r=.0035, step=(.05, .025, .03), amp=.0009, freq=9, chips=.002, grime=.4, wet=.12, skip="z-"); b.merge(g.deform(lambda V: np.c_[V[:, :2], V[:, 2] - .0105 * np.clip((np.abs(V[:, 1]) - (W / 2 - .040)) / .040, 0, 1) - (.0105 * np.clip((V[:, 0] - (L - .06)) / .06, 0, 1) if end else 0)]))
        field(b, 0, L - (.05 if end else 0), -sl / 2 - .004, sl / 2 + .004, .02, lambda X, Y: 0 * X + .0012, JOINT, lambda X, Y, Z: np.stack([0 * X + .9, 0 * X, 0 * X + 1., 0 * X], -1))
        if end: block(b, (.055, sl + .006, .03), (L - .03, 0, top - .0155), mat=LIME, seed=seed + 3, r=.003, step=(.03, .02, .03), amp=.0005, grime=.4, skip="z-"); b.deform(lambda V: np.c_[V[:, :2], V[:, 2] - .0105 * np.clip((V[:, 0] - (L - .06)) / .06, 0, 1) * (np.abs(V[:, 1]) < sl)])
        hu = [box_hull(0, L, -W / 2, W / 2, -.01, H)]
    else:
        for side in (-1, 1):
            for i, (u, v) in enumerate([(0, .48), (.48, 1.)] if side > 0 else [(0, .62), (.62, 1.)]): w = W / 2 - sl / 2; block(b, (v - u - .006, w - .002, .16), ((u + v) / 2, side * (sl / 2 + w / 2), -.08), mat=LIME, seed=key_seed(seed, side, i), r=.007, step=(.07, .045, .05), amp=.0018, freq=9, chips=.005, grime=.45, wet=.12, skip="z-")
        field(b, 0, 1, -sl / 2 - .006, sl / 2 + .006, .05, lambda X, Y: 0 * X - .105, JOINT, lambda X, Y, Z: np.stack([0 * X + .9, 0 * X, 0 * X + 1., 0 * X], -1)); prism(b, rect(0, 1, -W / 2 + .004, W / 2 - .004), (np.array([0, 0, -.110]), np.eye(3)), .055, JOINT, 7, grime=.9); hu = [box_hull(0, 1, -W / 2, W / 2, -.165, 0)]
    b.paint(lambda V, C: np.c_[np.maximum(C[:, 0], .6 * (np.abs(V[:, 1]) < .03)), C[:, 1:]]); calm(b); return dict(buf=b, hulls=hu, module=None if end else (1, 0, 0), tiles=() if end else ("x",), pivot="start joint on the centre line of the slot; z = 0 is the surface of the paving around it", connections=[("start", (0, 0, 0), (-1, 0, 0))] + ([] if end else [("end", (1, 0, 0), (1, 0, 0))]), view=dict(ground_z=0. if layon else -.02, fill=1.1, az=-55, eye=.7, refs=False, lens=42), close=dict(at=(L / 2, 0, 0), az=-130, dist=.8),
        notes=("Slot drain that lies on top of paving that is already there: 8 mm high with bevelled edges, so nothing has to be cut. The slot is only 7 mm deep and dark at the bottom. " + ("Closing piece, turn it by 180 degrees for the other end." if end else "")) if layon else "Slot drain to set into the paving: 0.30 m wide, flush at z = 0, 0.165 m deep, slot 24 mm. The paving needs a 0.30 m wide gap.")

# ------------------------------------------------------------------ light versions of heavy first-edition pieces
def light(fn, detail, num, old):
    s0 = key_seed(catalog_ids(num)[0], old)
    def build(seed, **k): d = R2.lean(fn, detail)(s0, **k); return {**d, "notes": f"Light version of {old}: same stones, same size, pivot, joints and collision, so it swaps one to one. " + d.get("notes", "")}
    return build
