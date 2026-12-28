"""Mammals, reptile and shared parts of the wildlife set (ORRA-0432 to 0436). Shapes in orra_creatures.py. Lengths in metres, +X is forward."""
import functools, math
import numpy as np
import orra_core as core
from orra_core import *
from orra_flora import *
from orra_props import *
from orra_props import unit
from orra_plants import path
from orra_fittings import *
from orra_rooms import *
from orra_textiles import *
from orra_creatures import *

A = np.array; EYES = "M_BM_Eyes"; HORN = "M_BM_Horn"
def lerp(a, b, t): return a + (b - a) * np.asarray(t)[..., None]
def over(c, colr, w): return lerp(c, A(colr, float), np.clip(w, 0, 1))
def near(P, c, r, soft=.5): d = np.linalg.norm((P - A(c, float)) / A(r, float), axis=1); return sstep(1 + soft, 1 - soft, d)

# =====================================================================================
# SHARED PARTS
# =====================================================================================
IRIS = [("amber", (.56, .36, .10), (.30, .17, .04), .50), ("brown", (.24, .14, .07), (.10, .06, .03), .52), ("dark", (.05, .042, .038), (.03, .025, .022), .60), ("pale", (.55, .55, .42), (.28, .30, .20), .40)]
def tex_eyes(out, n=512):
    """Four eyes on one map: iris fibres, dark rim, pupil. Glossy."""
    m = n // 2; rgb = np.zeros((n, n, 3), np.float32); H = np.zeros((n, n), np.float32); y, x = (np.mgrid[0:m, 0:m] + .5) / m * 2 - 1; r = np.hypot(x, y); t = np.arctan2(y, x)
    for i, (_, a, b, p) in enumerate(IRIS): f = .5 + .3 * np.sin(t * 34 + 3 * np.sin(t * 5)) + .2 * np.sin(t * 61 + i); c = lerp(A(b, float), A(a, float), np.clip(f * .7 + .5 * sstep(.95, .45, r), 0, 1)); c = over(c, (.015, .013, .012), sstep(p + .05, p - .03, r)); c = over(c, (.03, .024, .020), sstep(.78, .92, r)); q = np.s_[(i // 2) * m:(i // 2 + 1) * m, (i % 2) * m:(i % 2 + 1) * m]; rgb[q] = c
    finish(out, "Eyes", .02, rgb, H, np.full((n, n), .07, np.float32), ao_k=0.)
def tex_horn(out, n=512): L = fbm(n, 6, 40, 4, 911); g = fbm(n, 60, 6, 3, 912); y = np.mgrid[0:n, 0:n][0] / n; ring = .5 + .5 * np.sin(2 * np.pi * (y * 14 + .5 * L)); c = ramp(np.clip(.35 + .30 * ring + .35 * L + .2 * g, 0, 1), [(0, (.20, .165, .13)), (.5, (.40, .345, .28)), (1, (.62, .56, .46))]); finish(out, "Horn", .10, c, ring * .35 + g * .12, .52 + .12 * L)
register_material(EYES, .02, tex_eyes); register_material(HORN, .10, tex_horn)

def eye(b, c, r, n, kind="brown", seed=0, seg=20, bulge=.62):
    """Front dome of an eyeball, r = radius, n = where it looks."""
    i = [k[0] for k in IRIS].index(kind); n = unit(A(n, float)); u = unit(np.cross((0, 0, 1), n)); v = np.cross(n, u); V, F, U = [A(c, float) + n * r * bulge], [], []; rows = 5; uv = [(.5, .5)]
    for j in range(1, rows + 1):
        a = j / rows * 1.45
        for k in range(seg): t = 2 * math.pi * k / seg; V.append(A(c, float) + r * (math.sin(a) * (math.cos(t) * u + math.sin(t) * v) + math.cos(a) * bulge * n)); q = min(a / 1.45, 1) * .49; uv.append((.5 + q * math.cos(t), .5 + q * math.sin(t)))
    f = [(0, 1 + k, 1 + (k + 1) % seg, -1) for k in range(seg)] + [(1 + (j - 1) * seg + k, 1 + j * seg + k, 1 + j * seg + (k + 1) % seg, 1 + (j - 1) * seg + (k + 1) % seg) for j in range(1, rows) for k in range(seg)]; f = A(f); uv = A(uv) * .5 + A([(i % 2) * .5, .5 - (i // 2) * .5]); uvf = uv[np.where(f < 0, 0, f)]; C = np.zeros((len(V), 4)); C[:, 3] = .5; return b.add(A(V), f, uvf, C, EYES)
def bed(s, c, r, k=.004): return s.ball(c, r, k, neg=True)

def lit(V, F, U, C, N, least=.4):
    """Faces of a lock whose corner normals point away from the viewer (the undersides) get corners of their own, with the normal turned just far enough to face out. They were black before."""
    fn = nrm(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])); ok = F >= 0; d = (N[np.maximum(F, 0)] * fn[:, None]).sum(2); bad = ((d < least) & ok).any(1); F = F.copy(); G, g, f, e = F[bad], ok[bad], np.repeat(fn[bad][:, None], F.shape[1], 1)[ok[bad]], d[bad][ok[bad]][:, None]
    u = G[g]; n = N[u] + f * np.maximum(least - e, 0) * 1.03; G = np.full(G.shape, -1); G[g] = len(V) + np.arange(len(u)); F[bad] = G; return np.vstack([V, V[u]]), F, U, np.vstack([C, C[u]]), nrm(np.vstack([N, n]))


def locks(b, body, mat, seed, n, L, w, lift, flow, mask=None, col_=.5, mid=False, jit=.25, sag=0., nw=.85, free=0., turn=True):
    """Fur locks as slim closed spikes on the body. They take their colour from the same place of the body's own texture. L, w, lift may be functions of the position; free = 1 lets long hair hang along `flow` in the air (beards) instead of along the skin."""
    g = np.random.default_rng(seed); V, F = body.V, body.F; ar = np.linalg.norm(np.cross(V[F[:, 2]] - V[F[:, 0]], V[F[:, 3]] - V[F[:, 1]]), axis=1); ctr = V[F].mean(1); wt = ar * (mask(ctr) if mask else 1.); i = g.choice(len(F), n, p=wt / wt.sum()); q = g.random((n, 2)); W = np.stack([(1 - q[:, 0]) * (1 - q[:, 1]), q[:, 0] * (1 - q[:, 1]), q[:, 0] * q[:, 1], (1 - q[:, 0]) * q[:, 1]], 1); P = np.einsum("na,nad->nd", W, V[F[i]]); N = nrm(np.einsum("na,nad->nd", W, body.N[F[i]])); T = np.einsum("na,nad->nd", W, body.U[i])
    ev = lambda x: (x(P) if callable(x) else np.full(n, float(x))); L_, w_, l_ = ev(L) * g.uniform(.65, 1.25, n), ev(w) * g.uniform(.7, 1.3, n), ev(lift); d = flow(P, N) + g.normal(0, jit, (n, 3)); d = nrm(d - (d * N).sum(1)[:, None] * N); u = np.cross(N, d); D = nrm(d + N * l_[:, None]); fr = nrm(nrm(flow(P, N)) + g.normal(0, .07, (n, 3)) + N * .18) if free else D; D = nrm(D * (1 - free) + fr * free); u = nrm(u - (u * D).sum(1)[:, None] * D); up = np.cross(D, u); ax = A([VIEWS[c][:2] for c in sorted(VIEWS)])[body.C[i]]; rows = [(0., 1.), (.5, .8), (1., 0.)] if mid else [(0., 1.), (1., 0.)]; VV, UU, ID, RR = [], [], [], []
    for t, k in rows:
        c = P - N * w_[:, None] * .35 + D * (L_ * t)[:, None] - N * (L_ * sag * t * t)[:, None] + A([0, 0, -1.]) * (L_ * sag * .5 * t * t)[:, None]
        for j in range(3 if k else 1): a = j * 2 * math.pi / 3 + math.pi / 2; o = (u * (math.cos(a) * .5) + up * (math.sin(a) * .28)) * (w_ * k)[:, None]; VV.append(c + o); RR.append(o if k else up)
    VV = np.stack(VV, 1); m = VV.shape[1]; o = VV - P[:, None]; UU = T[:, None] + np.stack([np.take_along_axis(o[..., :], ax[:, None, None, 0].repeat(m, 1), 2)[..., 0], np.take_along_axis(o, ax[:, None, None, 1].repeat(m, 1), 2)[..., 0]], -1) * .3 / body.S; f = []
    if mid: f += [(j, (j + 1) % 3, 3 + (j + 1) % 3, 3 + j) for j in range(3)] + [(3 + j, 3 + (j + 1) % 3, 6, -1) for j in range(3)]
    else: f += [(j, (j + 1) % 3, 3, -1) for j in range(3)]
    f = A(f); G = np.where(f[None] < 0, -1, f[None] + (np.arange(n) * m)[:, None, None]).reshape(-1, 4); uvf = UU.reshape(-1, 2)[np.where(G < 0, 0, G)]; ctr_ = VV.mean(1, keepdims=True); gn = nrm((np.stack(RR, 1) if turn else VV - ctr_).reshape(-1, 3)).reshape(VV.shape); nn = nrm(gn * (1.15 - nw) + N[:, None] * nw); C = np.zeros((n * m, 4)); C[:, 3] = np.repeat(np.clip(col_ + g.normal(0, .10, n), .2, .8), m); C[:, 2] = np.tile(np.r_[np.full(m - 1, .10), .0], n); V, F, uvf, C, nn = lit(VV.reshape(-1, 3), G, uvf, C, nn.reshape(-1, 3)) if turn else (VV.reshape(-1, 3), G, uvf, C, nn.reshape(-1, 3)); return b.add(V, F, uvf, C, mat, n=nn)
def coat(base, st, cl, k=.45, lift=.35):
    """Colour, height and roughness of short fur over the colour field base."""
    v = (.5 * st + .5 * cl); c = base * (1 - k * .75 + k * 1.35 * v)[:, None]; c = lerp(c, np.clip(c * 1.35 + .03, 0, 1), lift * sstep(.62, .9, st) * .6); return c.astype(np.float32), st * .35 + cl * .55, .86 - .14 * cl
def hoof(s, c, r, h, yaw=0., cloven=True): x, y, z = c; s.bone((x, y, z + h), (x + r * .25, y, z + r * .35), r * .78, r * .95, .012, .95); s.ball((x + r * .20, y, z - r * .30), (r * 2.4, r * 2.4, r * .30), .003, neg=True); return s.ball((x + r * 1.25, y, z + r * .3), (r * 1.1, r * .10, r * 1.6), .004, neg=True) if cloven else s
def leg(s, P, r, k=.02, sq=1., n=None): return s.chain(P, r, k, sq, n=n)
SKINS = {}
def animal(name, h, relax=3, px=1024, **kw):
    """Decorator: fn() -> (Sculpt, paint, flow, dict). Registers the skin texture and gives a cached body."""
    mat = f"M_BM_Skin{name}"
    def deco(fn):
        @functools.lru_cache(None)
        def make():
            s, paint, flow, o = fn(); q = dict(kw); o = dict(o)
            if getattr(s, "eyes", None): w = s.eyes[0]["r"] * 14; o["extra"] = [*o.get("extra", kw.get("extra", ())), ("lid", w, w)]; o["cells"] = {**o.get("cells", {}), "lid": lid_paint(s.eyes[-1], paint)}
            q.update({k: o[k] for k in ("extra", "disp") if k in o}); B = Body(s, h, relax, **q); core.TILE_M[mat] = round(B.S, 4); B.mat, B.paint, B.flow, B.o = mat, paint, flow, o; SKINS[mat] = B; return B
        def tex(out): B = make(); skin(out, f"Skin{name}", B, B.paint, px, B.flow, B.o.get("cells"), L=B.o.get("L", 14))
        register_material(mat, 1., tex); make.raw = fn; return make
    return deco
BACK = A([-1., 0, 0]); DOWN = A([0, 0, -1.])
def flow_quad(zleg, xhead=9., soft=.05): return lambda P, N: BACK * 1. + DOWN * (.35 + 2.6 * sstep(zleg + soft, zleg - soft, P[:, 2]))[:, None]

def socket(s, c, r, n, fwd=(1., 0, 0), up=(0, 0, 1.), sit=.34, op=1., rd=0.):
    """Looks for the skin in front of the rough centre c, carves the socket there and remembers the eye. n = direction of sight, r = eye radius, sit = how deep the centre lies under the skin, op = how wide the lids are open.
    The lids are not carved: they are a mesh of their own (`eyes`), because folds this small would tear in the grid of the body."""
    n = unit(A(n, float)); x = A(fwd, float); x = unit(x - (x @ n) * n); y = A(up, float); y = unit(y - (y @ n) * n - (y @ x) * x); c = A(c, float); t = np.linspace(3, -3, 301) * r; i = np.where(s.at(c + t[:, None] * n) < 0)[0]; c = c + n * ((t[i[0]] if len(i) else 0.) - sit * r); skin_ = Sculpt(); skin_.p = list(s.p)
    s.eyes = getattr(s, "eyes", []) + [dict(c=c, n=n, x=x, y=y, r=r, op=op, rd=rd, skin=skin_)]; return s.ball(c + n * r * .45, (r * 1.22, r * 1.02, r * 1.0), r * .30, R=np.stack([x, y, n], 1), neg=True)
def almond(t, op, rd=0.):
    st = np.sin(t); q = (.40 * np.abs(st) + .60 * st * st) * np.sign(st); a = np.stack([1.02 * np.cos(t), np.where(st > 0, .84, .72) * op * q - .10 * np.cos(t)], -1); return a * (1 - rd) + rd * .96 * np.stack([np.cos(t), np.sin(t)], -1)      # outline of the opening, eye radius = 1; front corner a little lower
LID_X, LID_Y, LID_C = 2.0, 1.75, 2.15
def lid_skin(E, X, Y_):
    """Height of the skin over the plane of the eye, in eye radii."""
    r = E["r"]; q = np.linspace(2.6, -2.6, 131); P = E["c"] + r * (X[:, None, None] * E["x"] + Y_[:, None, None] * E["y"] + q[None, :, None] * E["n"]); D = E["skin"].at(P.reshape(-1, 3)).reshape(len(X), -1); i = (D < 0).argmax(1); h = q[i]; h[~(D < 0).any(1)] = -1.6; return np.clip(h, -1.6, 1.2)
def lid_mesh(b, B, E, K=40):
    """Upper and lower lid in one ring: from the edge that touches the eyeball out to where it sinks into the head."""
    t = np.arange(K) * 2 * math.pi / K; a = almond(t, E["op"], E["rd"]); o = np.stack([LID_X * np.cos(t), LID_Y * np.sin(t)], 1); ball = lambda q: .62 * np.sqrt(np.maximum(1 - (q * q).sum(1), 0)); R = [(a * .93, ball(a * .93) - .05), (a * .985, ball(a * .985) + .055), (a * 1.02, ball(a) + .10)]
    for w in (.10, .22, .38, .56, .78, 1.): q = a + (o - a) * w; hs = lid_skin(E, q[:, 0], q[:, 1]); f = sstep(0, .85, w); h = (ball(a) + .10 + .10 * math.sin(math.pi * min(w / .5, 1))) * (1 - f) + hs * f; R.append((q, np.maximum(h, hs + .05) if w < .7 else hs + (.04 if w < .9 else -.16)))
    q = np.stack([u for u, _ in R]); h = np.stack([v for _, v in R]); r = E["r"]; V = E["c"] + r * (q[..., :1] * E["x"] + q[..., 1:] * E["y"] + h[..., None] * E["n"]); m = len(R); I = np.arange(m * K).reshape(m, K); J = np.roll(I, -1, 1); F = np.stack([I[:-1], I[1:], J[1:], J[:-1]], -1).reshape(-1, 4)
    if np.cross(E["x"], E["y"]) @ E["n"] < 0: F = F[:, ::-1]
    uv = B.cell("lid", *(np.clip(q.reshape(-1, 2) / LID_C * .5 + .5, 0, 1)).T); C = np.zeros((m * K, 4)); C[:, 2] = np.repeat([.6, .25, .05] + [0] * (m - 3), K); C[:, 3] = .5; return b.add(V.reshape(-1, 3), F, uv[F], C, B.mat)
def eyes(b, B, kind, seed=0):
    """Eyeballs and lids for all sockets of the body."""
    for E in B.sc.eyes: eye(b, E["c"], E["r"], E["n"], kind, seed); lid_mesh(b, B, E)
def lid_paint(E, paint, rim=(.050, .042, .038)):
    """Colour of the lids: what the head shows round the eye, with a thin dark edge."""
    def fn(u, v):
        X, Y_ = (2 * u - 1) * LID_C, (2 * v - 1) * LID_C; sh = X.shape; X, Y_ = X.ravel(), Y_.ravel(); q = np.hypot(X / LID_X, Y_ / LID_Y); k = np.maximum(1.12 / np.maximum(q, 1e-3), 1); r = E["r"]; st = .5 + .16 * noise3(np.stack([X * 3, Y_ * 14, X * 0], 1), 7); cl = .5 + .12 * noise3(np.stack([X * 2, Y_ * 6, X * 0], 1), 9)
        def at(a, c): P = E["c"] + r * (a[:, None] * E["x"] + c[:, None] * E["y"] + .3 * E["n"]); return paint(P, np.repeat(E["n"][None], len(P), 0), st, cl)
        c0, h0, r0 = at(X * k, Y_ * k); c1, h1, r1 = at(X, Y_); w = sstep(.62, 1., q); t = np.arctan2(Y_ / (.78 * E["op"] * (1 - E["rd"]) + E["rd"]), X / 1.02); a = np.hypot(*almond(t, E["op"], E["rd"]).T); d = np.hypot(X, Y_) / np.maximum(a, .05) - 1; c = lerp(c0, c1, w); dark = sstep(.24, .06, d) * .95 + .35 * sstep(.75, .20, d); c = over(c, rim, np.clip(dark, 0, .96)); h = h0 * (1 - w) + h1 * w; return c.reshape(*sh, 3), (h * (1 - np.clip(dark, 0, 1))).reshape(sh), (r0 * (1 - dark * .45)).reshape(sh)
    return fn
def web(s, P, r, k, sq, face, n):
    """Closed back of an ear, added after its hollow was carved, so that thin ears do not get holes."""
    f = unit(A(face, float)); r = A(r, float); return s.chain(A(P, float) - f * (r * sq * .34)[:, None], r * .95, k * .5, sq * .66, face, n=n)
def eyepaint(c, P, e, r, rim=None, ring=None):
    """Lighter fur round both eyes. The dark edge belongs to the lids (`lid_paint`); rim = colour of an edge for animals without lids of their own."""
    for d in (-1, 1):
        q = A(e, float) * (1, d, 1)
        if ring is not None: c = over(c, ring, near(P, q, (r * 3.4, r * 3, r * 2.6), .45) * .8)
        if rim is not None: c = over(c, rim, near(P, q, (r * 1.75, r * 2.2, r * 1.10), .22))
    return c
def rimpaint(c, P, e, r, rim=(.05, .042, .038), ring=None):
    """Eye paint of birds, which have no lids of their own mesh."""
    return eyepaint(c, P, e, r, rim, ring)
def nosepaint(c, h, r, P, q, rad, colr=(.05, .042, .038)): w = near(P, q, rad, .26); return over(c, colr, w), h * (1 - w) + .06 * w, r * (1 - w) + .42 * w
def slit(P, z0, x0, x1, k, w=.0011): x, y, z = P.T; return sstep(w * 1.5, w * .5, np.abs(z - (z0 + (x - x1) * k))) * (x > x0) * (x < x1)

# =====================================================================================
# 0434 SMALL FOX
# =====================================================================================
FTAIL = [(-.245, 0, .345), (-.310, 0, .310), (-.390, 0, .240), (-.480, 0, .180), (-.560, 0, .160)]
@animal("Fox", .0062)
def fox():
    s = Sculpt(); s.chain([(-.190, 0, .333), (-.09, 0, .342), (.03, 0, .332), (.125, 0, .328)], [.070, .063, .069, .072], .03, .86, n=9); s.ball((.108, 0, .298), (.085, .055, .070), .04); s.ball((-.180, 0, .322), (.076, .063, .078), .04)
    s.chain([(.145, 0, .350), (.190, 0, .388), (.240, 0, .422)], [.062, .054, .046], .04, .94, n=6); O = A([.270, 0, .443]); q = lambda *p: O + A(p)
    s.ball(q(0, 0, 0), (.052, .046, .042), .025); s.both(lambda e: s.ball(q(-.004, e * .027, -.018), (.036, .026, .026), .018)); s.bone(q(.027, 0, -.010), q(.112, 0, -.033), .0240, .0112, .022, .95); s.bone(q(.032, 0, -.029), q(.095, 0, -.0435), .015, .0082, .008); s.ball(q(.1195, 0, -.0300), (.0085, .0080, .0070), .004)
    for e in (-1, 1):
        s.chain([q(-.010, e * .026, .020), q(-.018, e * .037, .058), q(-.026, e * .045, .098)], [.0275, .0230, .0035], .012, .38, (.80, e * .52, .20), n=5); s.ball(q(.002, e * .0420, .052), (.0095, .0135, .031), .007, neg=True); web(s, [q(-.010, e * .026, .020), q(-.018, e * .037, .058), q(-.026, e * .045, .098)], [.0275, .0230, .0035], .012, .38, (.80, e * .52, .20), 5); socket(s, q(.0365, e * .0300, .0070), .0074, (.60, e * .78, .10))
        leg(s, [(.118, e * .040, .298), (.094, e * .046, .213), (.118, e * .043, .105), (.123, e * .042, .028)], [.042, .0245, .0132, .0125], .03, n=9); s.ball((.119, e * .043, .102), (.0155, .0135, .017), .01); s.ball((.136, e * .042, .0135), (.026, .0175, .0135), .010); [s.ball((.153, e * .042 + d, .0105), (.012, .0062, .0095), .004) for d in (-.0105, 0, .0105)]
        leg(s, [(-.180, e * .040, .312), (-.133, e * .050, .216), (-.218, e * .046, .128), (-.207, e * .045, .030)], [.061, .037, .0140, .0122], .03, n=10); s.ball((-.223, e * .046, .131), (.014, .011, .016), .008); s.ball((-.189, e * .045, .0130), (.028, .0170, .0130), .010); [s.ball((-.170, e * .045 + d, .0105), (.012, .0060, .0092), .004) for d in (-.0100, 0, .0100)]
    s.chain(FTAIL, [.022, .036, .050, .047, .012], .025, .95, n=14)
    s.joint(pelvis=(-.180, 0, .330), spine=(-.04, 0, .340), chest=(.11, 0, .332), neck=(.175, 0, .375), head=(.255, 0, .432), jaw=(.300, 0, .415), tail_1=FTAIL[0], tail_2=FTAIL[2], tail_3=FTAIL[3], shoulder_l=(.118, .040, .298), elbow_l=(.094, .046, .213), wrist_l=(.118, .043, .105), hip_l=(-.180, .040, .312), knee_l=(-.133, .050, .216), hock_l=(-.218, .046, .128), ear_l=tuple(q(-.010, .026, .020)))
    def paint(P, N, st, cl):
        x, y, z = P.T; n1 = fbm3(P * 14, 3, 3); n2 = fbm3(P * 45, 4, 2); t, dt = arclen(P, FTAIL); onT = (x < -.25) & (dt < .075); K = P - O; c = shades(.5 + .35 * n1 + .15 * n2, (.285, .190, .135), (.405, .275, .195), (.480, .345, .250)); c = over(c, (.225, .170, .140), .60 * sstep(.045, .0, np.abs(y) + .010 * n1) * sstep(.33, .39, z) * (x < .2) * ~onT)
        c = over(c, (.70, .645, .560), sstep(.15, -.55, N[:, 2] + .35 * n1) * sstep(.20, .28, z) * ~onT); c = over(c, (.74, .69, .605), sstep(-.050, .005, K[:, 0]) * sstep(-.008, -.030, K[:, 2] + .012 * n1)); c = over(c, (.74, .69, .605), near(P, (.125, 0, .285), (.07, .05, .06), .5) * sstep(.02, .06, x)); c = over(c, (.150, .128, .118), sstep(.200, .120, z + .03 * n1) * ~onT)
        c = over(c, (.13, .11, .10), sstep(.074, .092, K[:, 2])); c = over(c, (.13, .11, .10), sstep(.030, .050, K[:, 2]) * sstep(.05, -.3, N[:, 0]))
        for e in (-1, 1): c = over(c, (.60, .54, .46), near(K, (.004, e * .043, .050), (.012, .016, .032), .3) * sstep(-.2, .2, N[:, 0]))
        c = np.where(onT[:, None], over(shades(.5 + .4 * n1, (.27, .185, .14), (.42, .295, .215)), (.14, .118, .108), sstep(.23, .29, t + .02 * n1)), c); c = np.where(onT[:, None], over(c, (.76, .72, .64), sstep(.335, .360, t + .015 * n1)), c)
        c = eyepaint(c, K, (.0365, .0315, .0065), .0072, ring=(.60, .52, .43)); c, h, r = coat(c, st, cl); c = over(c, (.06, .05, .046), slit(K, -.0385, .040, .110, -.22)); return nosepaint(c, h, r, K, (.1195, 0, -.0300), (.0095, .0090, .0080))
    return s, paint, flow_quad(.22), dict(O=O)
def fox_mesh(seed):
    B = fox(); b = PBuf(); B.add(b, B.mat, seed); tl = lambda P: (P[:, 0] < -.25) & (arclen(P, FTAIL)[1] < .08); O = B.o["O"]
    eyes(b, B, "amber", seed)
    body = lambda P: ((P[:, 2] > .19) & (P[:, 0] < .235) & ~tl(P)) * 1.; locks(b, B, B.mat, seed + 1, 4200, lambda P: .017 + .012 * sstep(.38, .30, P[:, 2]), .0042, .20, B.flow, body); locks(b, B, B.mat, seed + 2, 1700, .034, .0062, .34, lambda P, N: A([-1., 0, -.45]) + 0 * P, lambda P: tl(P) * 1.); locks(b, B, B.mat, seed + 3, 420, .021, .0040, .45, lambda P, N: A([-.6, 0, -1.]) + 0 * P, lambda P: near(P, (.185, 0, .345), (.05, .06, .05), .4) + near(P, O + A([-.020, .046, -.022]), (.026, .014, .024), .4) + near(P, O + A([-.020, -.046, -.022]), (.026, .014, .024), .4))
    for e in (-1, 1): [rod(b, O + A([.098, e * (.009 + .001 * i), -.0305 - .002 * i]), O + A([.092 - .012 * i, e * (.044 + .004 * i), -.0260 - .007 * i]), .00030, HORN, seed, 4) for i in range(4)]
    return dict(buf=b, joints=B.sc.joints)

# =====================================================================================
# 0433 HARE, sitting up
# =====================================================================================
@animal("Hare", .0058)
def hare():
    s = Sculpt(); s.ball((-.085, 0, .118), (.118, .080, .108), .03); s.chain([(-.06, 0, .165), (.03, 0, .195), (.085, 0, .215)], [.080, .066, .056], .04, .90, n=6); s.ball((.075, 0, .175), (.055, .052, .060), .03); s.bone((.085, 0, .225), (.120, 0, .285), .046, .037, .03, .92); O = A([.150, 0, .318]); q = lambda *p: O + A(p)
    s.ball(q(0, 0, 0), (.046, .034, .036), .02); s.ball(q(.034, 0, -.012), (.032, .0245, .026), .02); s.ball(q(.0585, 0, -.0095), (.0105, .0085, .0075), .006); s.both(lambda e: s.ball(q(.048, e * .010, -.020), (.0135, .0115, .0120), .006)); s.bone(q(.018, 0, -.030), q(.046, 0, -.034), .0125, .0070, .006)
    for e in (-1, 1):
        s.chain([q(-.018, e * .016, .024), q(-.034, e * .026, .080), q(-.056, e * .034, .135), q(-.078, e * .036, .172)], [.0130, .0185, .0170, .0040], .010, .36, (.72, e * .66, .20), n=8); s.ball(q(-.026, e * .0355, .090), (.0070, .0080, .046), .006, neg=True); web(s, [q(-.018, e * .016, .024), q(-.034, e * .026, .080), q(-.056, e * .034, .135), q(-.078, e * .036, .172)], [.0130, .0185, .0170, .0040], .010, .36, (.72, e * .66, .20), 8); socket(s, q(.0125, e * .0282, .0070), .0090, (.36, e * .92, .10), op=1.05)
        s.ball((-.075, e * .062, .105), (.090, .042, .082), .025); s.bone((-.115, e * .066, .040), (-.060, e * .070, .026), .026, .022, .02); s.bone((-.130, e * .068, .0175), (.030, e * .074, .0155), .0175, .0150, .012, 1.); [s.ball((.040, e * .074 + d, .0125), (.016, .0068, .0115), .005) for d in (-.0105, 0, .0105)]
        leg(s, [(.080, e * .034, .175), (.072, e * .037, .110), (.096, e * .033, .030)], [.032, .0190, .0125], .02, n=7); s.ball((.106, e * .033, .0125), (.021, .0135, .0125), .008); [s.ball((.120, e * .033 + d, .0100), (.0095, .0050, .0085), .003) for d in (-.008, 0, .008)]
    s.ball((-.200, 0, .085), (.032, .026, .028), .012)
    s.joint(pelvis=(-.12, 0, .13), spine=(-.02, 0, .185), chest=(.075, 0, .205), neck=(.10, 0, .25), head=tuple(q(-.01, 0, 0)), jaw=tuple(q(.015, 0, -.028)), tail=(-.19, 0, .09), shoulder_l=(.08, .034, .175), elbow_l=(.072, .037, .11), wrist_l=(.096, .033, .03), hip_l=(-.10, .055, .13), knee_l=(-.03, .066, .085), heel_l=(-.13, .068, .02), ear_l=tuple(q(-.018, .016, .024)))
    def paint(P, N, st, cl):
        x, y, z = P.T; n1 = fbm3(P * 16, 13, 3); n2 = fbm3(P * 60, 14, 2); K = P - O; c = shades(.5 + .38 * n1 + .30 * n2, (.24, .195, .155), (.385, .32, .255), (.500, .430, .345)); c = over(c, (.17, .14, .118), .50 * sstep(.10, .45, n2 + .4 * n1) * (z > .1)); c = over(c, (.43, .325, .235), near(P, (.10, 0, .25), (.05, .06, .06), .5) * .6)
        c = over(c, (.70, .66, .59), sstep(-.25, -.80, N[:, 2] + .2 * n1) * (z > .02)); c = over(c, (.70, .66, .59), near(K, (.030, 0, -.040), (.030, .022, .014), .5)); c = over(c, (.66, .615, .54), sstep(.045, .018, z + .01 * n1) * .6); tail = near(P, (-.203, 0, .083), (.034, .028, .030), .2); c = over(c, (.76, .73, .67), tail * sstep(.4, -.1, N[:, 2])); c = over(c, (.13, .11, .10), tail * sstep(.2, .6, N[:, 2]))
        c = over(c, (.10, .085, .08), sstep(.146, .160, K[:, 2])); c = over(c, (.52, .42, .35), sstep(.045, .06, K[:, 2]) * sstep(.150, .13, K[:, 2]) * sstep(-.05, .35, N[:, 0])); c = eyepaint(c, K, (.0125, .0290, .0068), .0085, ring=(.60, .53, .44)); c, h, r = coat(c, st, cl, .5); c = over(c, (.07, .055, .05), slit(K, -.0275, .040, .060, -.45, .0009)); return nosepaint(c, h, r, K, (.0655, 0, -.0110), (.0050, .0062, .0042), (.19, .125, .115))
    fl = lambda P, N: BACK + DOWN * (.75 + 1.5 * sstep(.10, .05, P[:, 2]) * (P[:, 0] > .05))[:, None] + A([0, 0, 2.4]) * sstep(.345, .365, P[:, 2])[:, None]; return s, paint, fl, dict(O=O)
def hare_mesh(seed):
    B = hare(); b = PBuf(); B.add(b, B.mat, seed); O = B.o["O"]; eyes(b, B, "brown", seed)
    locks(b, B, B.mat, seed + 1, 4600, .016, .0040, .22, B.flow, lambda P: ((P[:, 2] > .035) & (P[:, 2] < .30)) * 1.); locks(b, B, B.mat, seed + 2, 340, .021, .0042, .55, lambda P, N: N + BACK * .4, lambda P: near(P, (-.203, 0, .083), (.036, .030, .032), .2))
    for e in (-1, 1): [rod(b, O + A([.052, e * (.012 + .001 * i), -.018 - .002 * i]), O + A([.040 - .008 * i, e * (.052 + .005 * i), -.014 - .010 * i]), .00028, HORN, seed, 4) for i in range(5)]
    return dict(buf=b, joints=B.sc.joints)

# =====================================================================================
# 0435 GRAZING GOAT ANALOGUE, head down
# =====================================================================================
def horn(b, P, r, seed, k=14, rib=.0010, nr=22, sq=.72):
    """Ringed horn along the points P, radius r (root, tip)."""
    P = path(seed, P, 0, 46); t = np.linspace(0, 1, 46); tube(b, P, (r[0] + (r[1] - r[0]) * t ** .85) * (1 + rib / r[0] * np.sin(t * nr * 2 * np.pi) * (1 - t)), HORN, k, seed, grime=.35)
@animal("Goat", .0105, px=2048)
def goat():
    s = Sculpt(); s.chain([(-.33, 0, .640), (-.12, 0, .635), (.10, 0, .632), (.27, 0, .640)], [.118, .130, .138, .118], .05, .84, n=9); s.ball((-.02, 0, .570), (.24, .118, .125), .06); s.ball((.25, 0, .565), (.10, .092, .125), .05); s.ball((-.33, 0, .625), (.115, .108, .125), .05); s.ball((.23, 0, .735), (.10, .040, .040), .05); s.ball((-.36, 0, .725), (.07, .045, .030), .04)
    s.chain([(.29, 0, .650), (.42, 0, .545), (.525, 0, .395), (.580, 0, .270)], [.105, .083, .064, .056], .05, .80, n=9); O = A([.605, 0, .215]); th = math.radians(62); ax, ay = A([math.cos(th), 0, -math.sin(th)]), A([math.sin(th), 0, math.cos(th)]); M = np.stack([ax, A([0, 1., 0]), ay], 1); q = lambda *p: O + M @ A(p)         # head frame: x along the nose, z towards the forehead
    s.ball(q(-.01, 0, .004), (.078, .050, .062), .03, R=M); s.bone(q(.03, 0, .000), q(.150, 0, -.012), .044, .0285, .03, .82); s.ball(q(.160, 0, -.014), (.030, .027, .030), .015, R=M); s.bone(q(.02, 0, -.040), q(.135, 0, -.036), .022, .016, .015); s.both(lambda e: s.ball(q(.178, e * .0125, .001), (.0065, .0045, .0055), .005, R=M, neg=True))
    for e in (-1, 1):
        s.chain([q(-.045, e * .046, .018), q(-.070, e * .088, .010), q(-.088, e * .126, -.006)], [.019, .023, .006], .012, .40, unit(M @ A([.75, e * .2, .6])), n=6); s.ball(q(-.062, e * .088, .0215), (.012, .026, .010), .006, neg=True, R=M); web(s, [q(-.045, e * .046, .018), q(-.070, e * .088, .010), q(-.088, e * .126, -.006)], [.019, .023, .006], .012, .40, unit(M @ A([.75, e * .2, .6])), 6); socket(s, q(.018, e * .0455, .024), .0125, M @ A([.25, e * .95, .18]), M @ X, M @ Z)
        leg(s, [(.240, e * .078, .560), (.205, e * .086, .415), (.232, e * .080, .235), (.226, e * .078, .075)], [.070, .040, .0180, .0160], .05, n=10); s.ball((.234, e * .080, .240), (.0265, .0225, .031), .014); s.ball((.226, e * .078, .088), (.0215, .0195, .022), .012); hoof(s, (.236, e * .078, 0), .0205, .052)
        leg(s, [(-.350, e * .072, .590), (-.285, e * .092, .430), (-.402, e * .082, .285), (-.382, e * .080, .075)], [.105, .060, .0190, .0160], .05, n=11); s.ball((-.412, e * .082, .290), (.0255, .0195, .031), .014); s.ball((-.382, e * .080, .088), (.0215, .0195, .022), .012); hoof(s, (-.372, e * .080, 0), .0205, .052)
    s.chain([(-.440, 0, .690), (-.482, 0, .690), (-.515, 0, .655)], [.020, .022, .010], .02, .7, n=4)
    s.joint(pelvis=(-.33, 0, .65), spine=(-.05, 0, .66), chest=(.22, 0, .65), neck_1=(.30, 0, .64), neck_2=(.46, 0, .49), head=(.585, 0, .26), jaw=tuple(q(.01, 0, -.035)), tail=(-.44, 0, .69), shoulder_l=(.24, .078, .56), elbow_l=(.205, .086, .415), wrist_l=(.232, .08, .235), fetlock_f_l=(.226, .078, .088), hip_l=(-.35, .072, .59), knee_l=(-.285, .092, .43), hock_l=(-.402, .082, .285), fetlock_h_l=(-.382, .08, .088), ear_l=tuple(q(-.045, .046, .018)))
    def paint(P, N, st, cl):
        x, y, z = P.T; n1 = fbm3(P * 6, 23, 3); n2 = fbm3(P * 26, 24, 2); K = (P - O) @ M; hd = sstep(1.12, .78, np.linalg.norm(K / A([.26, .16, .14]), axis=1)); leg_ = sstep(.42, .26, z + .05 * n1) * (1 - hd) * (x < .42); c = shades(.5 + .45 * n1 + .22 * n2, (.33, .300, .262), (.455, .420, .368), (.565, .528, .470)); c = over(c, (.215, .195, .185), .85 * sstep(.05, .32, n1 * .8 + .9 * sstep(.26, .50, x) + .75 * sstep(-.22, -.40, x) - .45) * (1 - hd)); c = over(c, (.19, .17, .158), .85 * sstep(.05, .0, np.abs(y) + .02 * n1) * sstep(.62, .72, z))
        c = over(c, (.180, .162, .152), leg_ * .92); c = over(c, (.50, .465, .41), leg_ * sstep(.20, .10, z + .05 * n1) * .55); hc = over(shades(.5 + .4 * n1, (.30, .27, .245), (.44, .405, .36)), (.66, .63, .57), sstep(.020, .008, np.abs(y) + .006 * n1) * sstep(-.03, .03, K[:, 0]) * (K[:, 2] > 0)); hc = over(hc, (.64, .605, .55), sstep(.125, .160, K[:, 0] + .02 * n1) * .8); c = lerp(c, hc, hd)
        c = eyepaint(c, K, (.018, .0475, .024), .0120, ring=(.62, .58, .52)); c, h, r = coat(c, st, cl, .5); hv = (z < .056) & (x < .42); c = np.where(hv[:, None], shades(.5 + .5 * n2, (.10, .088, .08), (.21, .185, .16)), c); r = np.where(hv, .55, r); c = over(c, (.17, .12, .105), sstep(.0022, .0010, np.abs(K[:, 2] + .021)) * (K[:, 0] > .10)); return nosepaint(c, h, r, K, (.186, 0, .000), (.0085, .020, .012), (.22, .155, .14))
    fl = lambda P, N: BACK * (1 - .6 * sstep(.40, .55, P[:, 0]))[:, None] + DOWN * (.9 + 2.2 * sstep(.45, .35, P[:, 2]) * (P[:, 0] < .42))[:, None]; return s, paint, fl, dict(O=O, M=M, q=q)
def goat_mesh(seed):
    B = goat(); b = PBuf(); B.add(b, B.mat, seed); q, M = B.o["q"], B.o["M"]; eyes(b, B, "amber", seed)
    for e in (-1, 1): horn(b, [q(-.035, e * .023, .040), q(-.062, e * .034, .098), q(-.108, e * .056, .142), q(-.158, e * .080, .150)], (.0175, .0035), seed + e)
    skirt = lambda P: ((P[:, 2] > .40) & (P[:, 0] < .52)) * (.35 + sstep(.66, .52, P[:, 2])); locks(b, B, B.mat, seed + 1, 5400, lambda P: .034 + .040 * sstep(.62, .50, P[:, 2]), .0100, .16, B.flow, skirt, mid=True, sag=.22); locks(b, B, B.mat, seed + 2, 420, .055, .010, .38, lambda P, N: BACK * .8 + A([0, 0, .5]) + 0 * P, lambda P: near(P, (.08, 0, .78), (.45, .035, .06), .3) + 1.5 * near(P, (.42, 0, .64), (.16, .030, .10), .3), mid=True, sag=.10, nw=.6)
    locks(b, B, B.mat, seed + 3, 260, .080, .0060, .10, lambda P, N: DOWN + BACK * .35 + 0 * P, lambda P: near((P - B.o["O"]) @ M, (.070, 0, -.058), (.038, .020, .014), .3), mid=True, sag=.05, nw=.2); locks(b, B, B.mat, seed + 4, 160, .050, .009, .25, lambda P, N: BACK * .5 + DOWN + 0 * P, lambda P: near(P, (-.49, 0, .675), (.05, .04, .05), .2), mid=True, sag=.1, nw=.4)
    return dict(buf=b, joints=B.sc.joints)

def twig(b, body, cell, P, r, k=6, seed=0, mat=None):
    """Thin limb (toe, leg, feeler) along P with its colours from a reserved room of the body's texture: u runs round, v runs from root to tip."""
    P = A(P, float); n = len(P); r = np.broadcast_to(A(r, float), (n,)) if np.ndim(r) == 0 or len(r) == n else np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(r)), r); T = nrm(np.gradient(P, axis=0)); ref = A([0, 0, 1.]) if abs(T[0, 2]) < .9 else A([1., 0, 0]); u = unit(np.cross(ref, T[0])); V, U = [], []; L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; L /= L[-1]
    for i in range(n):
        u = unit(u - T[i] * (u @ T[i])); v = np.cross(T[i], u)
        for j in range(k): a = 2 * math.pi * j / k; V.append(P[i] + r[i] * (math.cos(a) * u + math.sin(a) * v))
    V.append(P[-1] + T[-1] * r[-1]); V.append(P[0] - T[0] * r[0]); f, uv = [], []; c = lambda j, i: body.cell(cell, np.clip(A(j / k), .02, .98), np.clip(A(i), .02, .98))
    for i in range(n - 1):
        for j in range(k): j1 = (j + 1) % k; f.append((i * k + j, i * k + j1, (i + 1) * k + j1, (i + 1) * k + j)); uv.append((c(j, L[i]), c(j + 1, L[i]), c(j + 1, L[i + 1]), c(j, L[i + 1])))
    for j in range(k): j1 = (j + 1) % k; f += [((n - 1) * k + j, (n - 1) * k + j1, n * k, -1), (j1, j, n * k + 1, -1)]; uv += [(c(j, 1.), c(j + 1, 1.), c(j + .5, 1.), c(j, 1.)), (c(j + 1, 0.), c(j, 0.), c(j + .5, 0.02), c(j, 0.))]
    C = np.zeros((len(V), 4)); C[:, 3] = .5; C[:, 2] = .1; return b.add(A(V), A(f), A(uv), C, mat or body.mat)
def blade(b, body, cell, G, t, seed=0, edge=.25, mat=None, u=(0, 1), v=(0, 1)):
    """Closed thin sheet over the grid G (n along, m across): fins, feathers, wings. Thickness t in the middle, t * edge at the rim; both faces share the room `cell`."""
    G = A(G, float); n, m = G.shape[:2]; N = nrm(np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1)).reshape(-1, 3)).reshape(G.shape); a, c = np.linspace(0, 1, n)[:, None], np.linspace(0, 1, m)[None]; w = np.minimum(1, np.minimum(np.minimum(a, 1 - a) * 5, np.minimum(c, 1 - c) * 5)); h = (t * (edge + (1 - edge) * np.sqrt(w)) / 2)[..., None]; V = np.concatenate([(G + N * h).reshape(-1, 3), (G - N * h).reshape(-1, 3)]); i = np.arange(n * m).reshape(n, m); q = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); o = n * m
    rim = np.r_[i[0, :-1], i[:-1, -1], i[-1, :0:-1], i[:0:-1, 0]]; rn = np.roll(rim, -1); f = np.vstack([q, q[:, ::-1] + o, np.stack([rim, rn, rn + o, rim + o], 1)]); UV = body.cell(cell, np.clip(np.broadcast_to(u[0] + (u[1] - u[0]) * c, (n, m)), .01, .99), np.clip(np.broadcast_to(v[0] + (v[1] - v[0]) * a, (n, m)), .01, .99)).reshape(-1, 2); UV = np.concatenate([UV, UV]); C = np.zeros((2 * o, 4)); C[:, 3] = .5; T = UV[f]
    X, Y = np.meshgrid(np.linspace(.05, .95, m), np.linspace(.03, .97, n)); I = body.cell(cell, np.clip(u[0] + (u[1] - u[0]) * X, .01, .99), np.clip(v[0] + (v[1] - v[0]) * Y, .01, .99)).reshape(-1, 2); r = len(rim); T[-r:, 2] = I[rn]; T[-r:, 3] = I[rim]; return b.add(V, f, T, C, mat or body.mat)          # the narrow rim gets a strip of the room of its own, or its triangles have no area in the texture
def scaled(P, axis, p, w, seed, R=None):
    """Rows of scales or feathers running from the head to the tail. Returns scallops() of the place on the body."""
    s, d = arclen(P, axis); C = A(axis, float); yy = P[:, 1]; zc = np.interp(P[:, 0], np.sort(C[:, 0]), C[np.argsort(C[:, 0]), 2]); th = np.arctan2(yy, P[:, 2] - zc); return scallops(s, th * (R or max(np.median(d), 1e-4)), p, w, seed) + (s, th)

# =====================================================================================
# 0436 PACK ANIMAL and its saddle
# =====================================================================================
@animal("PackBeast", .0170, px=2048)
def packbeast():
    s = Sculpt(); s.chain([(-.56, 0, .990), (-.20, 0, 1.005), (.15, 0, 1.020), (.45, 0, 1.030)], [.222, .245, .260, .225], .08, .84, n=9); s.ball((-.03, 0, .890), (.42, .222, .225), .10); s.ball((.36, 0, 1.235), (.19, .080, .085), .10); s.ball((.43, 0, .885), (.17, .165, .20), .08); s.ball((-.58, 0, .985), (.19, .195, .215), .08); s.chain([(.46, 0, 1.070), (.66, 0, 1.200), (.84, 0, 1.330)], [.205, .165, .135], .08, .76, n=7)
    O = A([.925, 0, 1.372]); th = math.radians(38); ax, ay = A([math.cos(th), 0, -math.sin(th)]), A([math.sin(th), 0, math.cos(th)]); M = np.stack([ax, A([0, 1., 0]), ay], 1); q = lambda *p: O + M @ A(p)
    s.ball(q(-.02, 0, .005), (.138, .095, .112), .05, R=M); s.bone(q(.05, 0, -.005), q(.255, 0, -.020), .082, .058, .05, .86); s.ball(q(.285, 0, -.024), (.058, .062, .060), .03, R=M); s.bone(q(.03, 0, -.075), q(.250, 0, -.066), .042, .030, .03); s.both(lambda e: s.ball(q(.322, e * .031, .008), (.013, .009, .012), .010, R=M, neg=True)); s.ball(q(-.05, 0, .098), (.075, .060, .035), .04, R=M)
    for e in (-1, 1):
        s.chain([q(-.085, e * .085, .035), q(-.130, e * .165, .000), q(-.160, e * .225, -.060)], [.034, .042, .010], .025, .38, unit(M @ A([.80, e * .15, .5])), n=6); s.ball(q(-.112, e * .165, .022), (.022, .050, .020), .012, neg=True, R=M); web(s, [q(-.085, e * .085, .035), q(-.130, e * .165, .000), q(-.160, e * .225, -.060)], [.034, .042, .010], .025, .38, unit(M @ A([.80, e * .15, .5])), 6); socket(s, q(.030, e * .0845, .036), .0195, M @ A([.30, e * .94, .12]), M @ X, M @ Z)
        leg(s, [(.425, e * .132, .880), (.375, e * .150, .655), (.415, e * .140, .390), (.405, e * .136, .120)], [.128, .084, .0500, .0430], .08, n=10); s.ball((.418, e * .140, .395), (.058, .050, .062), .03); s.ball((.405, e * .136, .142), (.050, .047, .046), .025); hoof(s, (.420, e * .136, 0), .058, .100)
        leg(s, [(-.570, e * .125, .930), (-.470, e * .155, .690), (-.665, e * .142, .465), (-.632, e * .138, .120)], [.180, .110, .0530, .0440], .08, n=11); s.ball((-.676, e * .142, .472), (.052, .044, .060), .03); s.ball((-.632, e * .138, .142), (.050, .047, .046), .025); hoof(s, (-.614, e * .138, 0), .058, .100)
    tail = [(-.760, 0, 1.090), (-.840, 0, 1.000), (-.870, 0, .820), (-.862, 0, .600)]; s.chain(tail, [.040, .030, .024, .030], .04, 1., n=9)
    s.joint(pelvis=(-.57, 0, 1.02), spine=(-.10, 0, 1.05), chest=(.36, 0, 1.06), neck_1=(.50, 0, 1.10), neck_2=(.68, 0, 1.22), head=(.86, 0, 1.36), jaw=tuple(q(.02, 0, -.06)), tail_1=tail[0], tail_2=tail[2], shoulder_l=(.425, .132, .88), elbow_l=(.375, .15, .655), wrist_l=(.415, .14, .39), fetlock_f_l=(.405, .136, .142), hip_l=(-.57, .125, .93), knee_l=(-.47, .155, .69), hock_l=(-.665, .142, .465), fetlock_h_l=(-.632, .138, .142), ear_l=tuple(q(-.085, .085, .035)))
    def paint(P, N, st, cl):
        x, y, z = P.T; n1 = fbm3(P * 3.4, 43, 3); n2 = fbm3(P * 15, 44, 2); K = (P - O) @ M; hd = sstep(1.12, .80, np.linalg.norm(K / A([.42, .27, .24]), axis=1)); leg_ = sstep(.70, .42, z + .08 * n1) * (x < .62); c = shades(.5 + .45 * n1 + .16 * n2, (.225, .180, .150), (.330, .268, .220), (.430, .358, .295)); c = over(c, (.165, .140, .125), .8 * sstep(.10, .0, np.abs(y) + .03 * n1) * sstep(1.08, 1.20, z)); c = over(c, (.46, .40, .335), sstep(.0, -.7, N[:, 2]) * sstep(.60, .70, z) * sstep(1.02, .86, z) * .6); c = over(c, (.165, .145, .135), leg_ * .75); c = over(c, (.58, .53, .465), sstep(.31, .21, z + .05 * n1) * (x < .6))
        hc = shades(.5 + .45 * n1 + .1 * n2, (.215, .175, .15), (.32, .262, .217)); hc = over(hc, (.60, .55, .48), sstep(.175, .235, K[:, 0] + .03 * n1)); hc = over(hc, (.60, .55, .48), sstep(.036, .016, np.abs(y) + .010 * n1) * sstep(.02, .08, K[:, 0]) * (K[:, 2] > 0)); c = lerp(c, hc, hd * sstep(-.16, -.05, K[:, 0])); c = eyepaint(c, K, (.030, .0880, .036), .0185, ring=(.47, .405, .34)); c, h, r = coat(c, st, cl, .55); hv = (z < .108) & (x < .7); c = np.where(hv[:, None], shades(.5 + .5 * n2, (.105, .092, .083), (.23, .20, .172)), c); r = np.where(hv, .55, r); c = over(c, (.15, .11, .10), sstep(.0036, .0018, np.abs(K[:, 2] + .046)) * (K[:, 0] > .20) * hd); return nosepaint(c, h, r, K, (.328, 0, .004), (.016, .046, .024), (.225, .165, .15))
    fl = lambda P, N: BACK * (1 - .75 * sstep(.60, .85, P[:, 0]) * (P[:, 2] > .9))[:, None] + DOWN * (.8 + 2.2 * sstep(.72, .55, P[:, 2]))[:, None]; return s, paint, fl, dict(O=O, M=M, q=q, tail=tail)
def packbeast_mesh(seed):
    B = packbeast(); b = PBuf(); B.add(b, B.mat, seed); q, M, O = B.o["q"], B.o["M"], B.o["O"]; dn = lambda k: lambda P, N: BACK * k + DOWN + 0 * P; eyes(b, B, "brown", seed)
    for e in (-1, 1): horn(b, [q(-.045, e * .052, .095), q(-.050, e * .105, .140), q(-.020, e * .165, .150), q(.030, e * .190, .120)], (.026, .0075), seed + e, nr=12, rib=.0016)
    locks(b, B, B.mat, seed + 1, 4300, lambda P: .060 + .055 * sstep(.95, .78, P[:, 2]), .0170, .13, B.flow, lambda P: ((P[:, 2] > .62) & (P[:, 0] < .80)) * (.4 + sstep(1.02, .80, P[:, 2])), mid=True, sag=.25)
    locks(b, B, B.mat, seed + 2, 900, .135, .0165, .55, lambda P, N: BACK * .55 + N * A([0, 1.6, 0]) + A([0, .9, 0]) * np.sign(P[:, 1:2]) + DOWN * .3, lambda P: near(P, (.62, 0, 1.36), (.34, .055, .22), .3) * (P[:, 2] > 1.2) * (P[:, 0] < .92), mid=True, sag=.14, nw=.6); locks(b, B, B.mat, seed + 3, 190, .115, .016, .40, lambda P, N: M @ A([1., 0, .1]) + 0 * P, lambda P: near((P - O) @ M, (-.055, 0, .115), (.050, .055, .035), .3), mid=True, sag=.12, nw=.6)
    locks(b, B, B.mat, seed + 4, 560, .085, .013, .20, dn(.1), lambda P: ((P[:, 2] > .125) & (P[:, 2] < .27) & (P[:, 0] < .6)) * 1., mid=True, sag=.1); locks(b, B, B.mat, seed + 5, 260, .17, .018, .10, dn(.12), lambda P: (arclen(P, B.o["tail"])[0] > .20) * (P[:, 0] < -.80) * 1., mid=True, sag=.05); locks(b, B, B.mat, seed + 6, 190, .115, .015, .08, dn(.35), lambda P: near((P - O) @ M, (.06, 0, -.105), (.10, .035, .025), .3), mid=True, sag=.05, nw=.2)
    return dict(buf=b, joints=B.sc.joints)
def around(B, x, th, d, zc=.98):
    """Point on the body surface: from the axis (x, 0, zc) outwards at angle th (0 = up, + = left), d outside the skin."""
    dr = A([0, math.sin(th), math.cos(th)]); r = np.linspace(.60, .05, 111); v = B.sc.at(A([x, 0, zc]) + r[:, None] * dr); i = int(np.argmax(v < 0)); r0 = r[i] + (r[i - 1] - r[i]) * (-v[i]) / max(v[i - 1] - v[i], 1e-9); return A([x, 0, zc]) + (r0 + d) * dr
def pack_saddle(seed):
    """Blanket, two cross trees with side boards, girths, breast strap and breeching, cut to the shape of the pack animal."""
    B = packbeast(); b = PBuf(); K = dict(step=(.12, .05, .05), r=.010, amp=.0018, chips=.004, grime=.55)
    def sheet_(x0, x1, th0, th1, d, t, mat, n=17, m=33, sd=0): G = A([[around(B, x, th, d + .004 * math.sin(x * 23 + th * 5)) for th in np.linspace(th0, th1, m)] for x in np.linspace(x0, x1, n)]); return slab_grid(b, G, t, mat, key_seed(seed, sd), grime=.35)
    def strap(P, N, w, t, sd, mat=LEATHER): P, N = A(P), nrm(A(N)); T = np.gradient(P, axis=0); return sweep(b, P, np.cross(N, nrm(T)), N, w, t, mat, key_seed(seed, sd), 10, 6.)
    sheet_(-.40, .30, -1.62, 1.62, .012, .018, STRIPE, sd=1); sheet_(-.33, .23, -1.18, 1.18, .038, .028, CANVAS, sd=2)
    tops = {}
    for x in (-.24, .14):                                                                     # cross trees: two crossed arms with a peg end
        for e in (-1, 1): p0 = around(B, x, e * .98, .062); p1 = around(B, x, 0, .07) + A([e * .021, -e * .115, .215]); p0 = p0 + A([e * .021, 0, 0]); beam(b, p0, p1, .040, .075, OILED, key_seed(seed, "x", x, e), up=X, **K); tops[x, e] = p1
        c = around(B, x, 0, .07) + A([0, 0, .105]); [rod(b, c - X * .052, c + X * .052, .009, IRON, seed, 10, grime=.7)]
    for e in (-1, 1):
        for th, w in ((.70, .115), (1.02, .115)): p = [around(B, x, e * th, .063) for x in (-.34, .24)]; z = max(p[0][2], p[1][2]); y = max(abs(p[0][1]), abs(p[1][1])); nn = unit(A([0, e * math.sin(th * 1.05), math.cos(th * 1.05)])); beam(b, (-.36, e * y, z), (.26, e * y, z), .026, w, OILED, key_seed(seed, "sb", e, th), up=np.cross(X, nn), **K)
        for x in (-.24, .14): P = [around(B, x, e * th, .010 + .016 * math.exp(-((th - 1.0) / .5) ** 2)) for th in np.linspace(1.22, math.pi + (.06 if e > 0 else .0), 24)]; N = [p - A([x, 0, .98]) for p in P]; strap(P, N, .055, .0065, ("g", x, e))          # girths
        for x in (-.24, .14): c = around(B, x, e * 1.75, .020); n = unit(c - A([x, 0, .98])); t = unit(np.cross(X, n)); [rod(b, c + n * .006 + X * a - t * .030, c + n * .006 + X * a + t * .030, .0040, BRASS, seed, 8) for a in (-.036, .036)]; [rod(b, c + n * .006 + t * a - X * .036, c + n * .006 + t * a + X * .036, .0040, BRASS, seed, 8) for a in (-.030, 0, .030)]
        rg = [around(B, .26, e * 1.35, .034)] + [around(B, x, e * th, .016) for x, th in ((.34, 1.50), (.44, 1.66))]                       # breast strap, round the front of the chest
        fr = []
        for a in np.linspace(.35, 0, 9)[:-1]: y = e * a; ray = A([.95, y * .42 / .35 * .40, .945]); xs = np.linspace(.95, .30, 90); v = B.sc.at(np.stack([xs, np.full(90, ray[1]), np.full(90, .945)], 1)); i = int(np.argmax(v < 0)); fr.append(A([xs[i] + .012, ray[1], .945]))
        P = path(seed, rg + fr[1:] + [A([fr[-1][0] + .001, 0, .945])], 0, 34); N = P - A([.18, 0, .945]) * A([1, 1, 0]) - P * A([0, 0, 1]); strap(P, N, .050, .0065, ("br", e))
        bk = [around(B, -.36, e * 1.30, .034)] + [around(B, x, e * 1.45, .016) for x in (-.46, -.56, -.66)]; y0 = []
        for a in (.105, .055, 0): xs = np.linspace(-1.05, -.40, 90); v = B.sc.at(np.stack([xs, np.full(90, e * a), np.full(90, .985)], 1)); i = int(np.argmax(v < 0)); y0.append(A([xs[i] - .012, e * a, .985]))
        P = path(seed, bk + y0, 0, 34); N = P - A([-.45, 0, 0]) - P * A([0, 0, 1]); strap(P, N, .050, .0065, ("bk", e))
    for x in (-.24, .14): P = [tops[x, 1] + A([0, .02, -.03]), (tops[x, 1] + tops[x, -1]) / 2 + A([0, 0, -.045]), tops[x, -1] + A([0, -.02, -.03])]
    rp = PBuf(); a = np.linspace(0, 6 * 2 * np.pi, 6 * 24); tube(rp, np.stack([.110 * np.cos(a), .010 * np.sin(a * .37) + .008 * a / (2 * np.pi), .150 * np.sin(a)], 1), .0085, ROPE, 7, seed); b.merge(rp.xform(rot("z", 1.50), tops[.14, 1] + A([-.02, .012, -.150])))
    lo, hi = -.40, .30; H = [[tuple(around(B, x, th, d)) for x in (lo, hi) for th in np.linspace(t0, t1, 4) for d in (.0, .075)] for t0, t1 in ((-1.62, -.55), (-.55, .55), (.55, 1.62))]; return dict(buf=b, hulls=H)

# =====================================================================================
# 0432 LIZARD, resting flat
# =====================================================================================
LZ = [(.105, 0, .030), (.060, 0, .024), (0, 0, .0215), (-.060, 0, .0185), (-.110, .006, .0120), (-.165, .022, .0080), (-.215, .024, .0055), (-.255, .008, .0036)]
@animal("Lizard", .00205, extra=(("limb", .020, .050),))
def lizard():
    s = Sculpt(); s.chain(LZ[1:], [.0145, .0190, .0150, .0092, .0062, .0040, .0018], .012, 1.35, (0, 1, 0), n=26); s.ball((-.002, 0, .0175), (.050, .0265, .0170), .010); s.chain([(.058, 0, .024), (.080, 0, .0285)], [.0140, .0132], .01, 1.15, n=2); s.ball((.0885, 0, .0295), (.0165, .0150, .0110), .006); s.bone((.092, 0, .0285), (.1145, 0, .0265), .0105, .0056, .006, 1.15); s.both(lambda e: s.ball((.094, e * .0088, .0360), (.0072, .0048, .0042), .004))
    for e in (-1, 1): s.ball((.0950, e * .0128, .0335), (.0036, .0030, .0030), .0012, neg=True); s.ball((.1185, e * .0030, .0292), (.0010, .0010, .0009), .0008, neg=True); s.ball((.0790, e * .0150, .0290), (.0020, .0022, .0030), .0012, neg=True)
    for e in (-1, 1): s.chain([(.046, e * .014, .021), (.040, e * .034, .023), (.058, e * .043, .0085)], [.0068, .0050, .0036], .005, n=5); s.ball((.0615, e * .0440, .0045), (.0052, .0046, .0030), .003); s.chain([(-.052, e * .013, .018), (-.030, e * .037, .0225), (-.056, e * .046, .0085)], [.0085, .0062, .0040], .006, n=5); s.ball((-.0555, e * .0480, .0042), (.0056, .0050, .0030), .003)
    s.joint(pelvis=(-.055, 0, .019), spine=(0, 0, .022), chest=(.045, 0, .023), neck=(.066, 0, .025), head=(.082, 0, .029), jaw=(.084, 0, .024), tail_1=LZ[3], tail_2=LZ[4], tail_3=LZ[5], tail_4=LZ[6], shoulder_l=(.046, .014, .021), elbow_l=(.04, .034, .023), wrist_l=(.058, .043, .0085), hip_l=(-.052, .013, .018), knee_l=(-.03, .037, .0225), ankle_l=(-.056, .046, .0085))
    def paint(P, N, st, cl):
        x, y, z = P.T; n1 = fbm3(P * 60, 53, 3); h, edge, rnd, sh, t, th = scaled(P, LZ, .0026, .0030, 5, .017); n2 = fbm3(P * 210, 54, 2); c = shades(.5 + .30 * n1 + .16 * (rnd - .5) + .15 * n2, (.185, .200, .165), (.310, .320, .255), (.430, .430, .335)); wob = .004 * n1; back = sstep(.012, .008, np.abs(y - np.interp(-x, [0, .11, .165, .215, .255], [0, .006, .022, .024, .008])) + wob); bar_ = sstep(.25, .6, np.sin(x * 330 + 2.5 * n1)); c = over(c, (.115, .120, .105), back * bar_ * .85); c = over(c, (.56, .455, .275), sstep(.0030, .0012, np.abs(np.abs(th) - .98) * .015 + wob * .3) * (x > -.12) * (np.abs(y) < .032) * .8)
        c = over(c, (.50, .345, .225), sstep(.22, .42, n2 + .3 * n1) * .55 * sstep(-.3, 0, N[:, 2])); c = over(c, (.58, .555, .455), sstep(.15, -.45, N[:, 2])); c = c * (1 - .38 * edge)[:, None]; c = over(c, (.085, .078, .066), slit(P, .0262, .0860, .1185, .05, .0005)); return c, h * .22 - edge * .10, .58 - .10 * h
    def limb(u, v): n = u.shape; f = (v * 26 + .5 * (np.floor(u * 6) % 2)) % 1; k = sstep(.90, .97, v); c = shades(.5 + .3 * np.sin(v * 9 + 3) - .3 * (f < .18), (.20, .21, .17), (.345, .345, .27)); return over(c, (.09, .08, .072), k), np.where(f < .18, 0, .10) * (1 - k), .6 - .2 * k
    return s, paint, None, dict(cells=dict(limb=limb), L=3)
def lizard_mesh(seed):
    B = lizard(); b = PBuf(); B.add(b, B.mat, seed, 0.); [eye(b, (.0950, e * .0122, .0338), .0029, (.25, e * .92, .30), "amber", seed, 14) for e in (-1, 1)]
    for e in (-1, 1):
        for (cx, cy), az0, L in (((.0625, .0445), 18, (.011, .015, .017, .014, .010)), ((-.0545, .0485), 40, (.010, .015, .020, .024, .014))):
            for i, l in enumerate(L): a = math.radians(az0 - 52 + i * 27); d = A([math.cos(a), e * math.sin(a), 0]); p = A([cx, e * cy, .0032]); twig(b, B, "limb", [p, p + d * l * .35 + Z * .0014, p + d * l * .72 + Z * .0006, p + d * l - Z * .0014], (.0015, .0011, .0010, .0003), 6)
    return dict(buf=b, joints=B.sc.joints)
