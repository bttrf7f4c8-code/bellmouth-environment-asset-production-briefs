"""Stone-by-stone wall helpers taken over from the narrow and wide batch; round_corner() gained hooks for a base below floor level and for repairs."""
from town_parts import *

BACK = lambda L, t: (np.array([L, t, 0]), FR[1] @ np.diag([-1, 1, -1.]))
K_ = dict(r=.007, jit=.003, grime=.45); J_ = dict(r=.007, grime=.45)
def mir(L, holes): return [(L - c, L - a, d, e) for a, c, d, e in holes]
def shave(p, rects):
    """Cuts a stone back to the nearest edge of each rectangle (dressed jambs, lintel, sill)."""
    for a, c, d, e in rects:
        if p is None: return None
        lo, hi = p.min(0), p.max(0)
        if hi[0] <= a or lo[0] >= c or hi[1] <= d or lo[1] >= e: continue
        q = [clip_poly(p, n, k) for n, k in (((1, 0), a), ((-1, 0), -c), ((0, 1), d), ((0, -1), -e))]; q = [x for x in q if x is not None and len(x) > 2]; p = max(q, key=poly_area) if q else None
    return p
def core_boxes(ctx, L, z0, z1, holes, w0, w1, mat=PLASTER, over=-.002):
    """Solid wall core with rectangular openings, as boxes side by side."""
    holes = [(a - .004, c + .004, d - .004, e + .004) for a, c, d, e in holes]; xs = sorted({0., L, *[h[i] for h in holes for i in (0, 1)]})      # a hair behind the reveals, never in the same plane
    for a, c in zip(xs[:-1], xs[1:]):
        z = z0
        for h in sorted((h for h in holes if h[0] < (a + c) / 2 < h[1]), key=lambda h: h[2]):
            if h[2] > z + .001: slab_(ctx, a, c, z, h[2], w0, w1, mat, L, over)
            z = h[3]
        if z < z1 - .001: slab_(ctx, a, c, z, z1, w0, w1, mat, L, over)
def slab_(ctx, a, c, z0, z1, w0, w1, mat, L, over): bx(ctx.b, FR, a - (over if a == 0 else 0), c + (over if c == L else 0), z0, z1, w0, w1, mat, 7, r=0, grime=.62, uv_off=(0, 0), shade=.5)
def jambs(ctx, x0, x1, z0, z1, proud=.030, h=.32, qa=.30, qb=.19, moss=.2):
    n = max(1, int(round((z1 - z0) / h))); r = np.random.default_rng(ctx.sd("jm")); e = np.linspace(z0, z1, n + 1)
    for side in (0, 1):
        for k in range(n): q = (qa if (k + side) % 2 else qb) * r.uniform(.94, 1.06); a, c = (x0 - q, x0 + .012) if side == 0 else (x1 - .012, x1 + q); bx(ctx.b, FR, a, c, e[k] + .004, e[k + 1] - .004, -.17, proud * r.uniform(.75, 1.2), LIME, ctx.sd("j"), hewn=True, r=.013, amp=.004, chips=.010, moss=moss if k == 0 and z0 < .1 else 0, grime=.45)
def arc(c, z0, half, rise): Rr = (half * half + rise * rise) / (2 * rise); return np.array([c, z0 + rise - Rr]), Rr, math.asin(min(1., half / Rr))      # centre, radius, half angle of a segmental arch
def cut_ring(p, c, ri, ro, a0, gap):
    """Cuts a stone back from an arch ring: outside it to the tangent, beyond its feet to the skewback; stones under the ring are dropped."""
    d = p.mean(0) - c; u = np.hypot(*d); a = math.atan2(d[0], d[1]); D = np.hypot(*(p - c).T)
    if D.min() >= ro + gap or D.max() <= ri or d[1] < ri * math.cos(a0) - .0 and abs(a) <= a0: return p
    if abs(a) <= a0:
        if u <= ro - .02: return None
        n = d / u; return clip_poly(p, -n, -(n @ c + ro + gap))
    n = np.array([math.copysign(math.cos(a0), a), -math.sin(a0)]); return clip_poly(p, -n, -(n @ c + gap)) if ((p - c) @ n).min() < gap else p
RING = .23
def rubble_face(ctx, L, H, rects, seed, rings=(), lo=.26, hi=.62):
    """Stone-by-stone walling around dressed openings (RING = depth of the relieving arch). rings = (centre, outer radius, half angle) of relieving arches."""
    hs = split_len(H, .17, .31, np.random.default_rng(key_seed(seed, "h")))
    for p, sid in rubble_course(L, hs, lo, hi, seed):
        r = np.random.default_rng(sid); p = shave(p, rects)
        for (c, ro, a0) in rings:
            if p is None: break
            p = cut_ring(p, c, ro - RING, ro, a0, .010)
        q = None if p is None or poly_area(p) < .004 else inset_poly(p, r.uniform(.006, .013)); big = r.random() < .12
        if q is not None and poly_area(q) > .004 and np.ptp(q, 0).min() > .06: stone(ctx.b, q, FR, r.uniform(-.012, .012) + (.016 if big else 0), .15, LIME, sid, .055, rr=r.uniform(.016, .032), dome=r.uniform(.006, .022), amp=.008, freq=9., tilt=.035, wob=.10, chips=.016, grime=.75, moss=.10 if r.random() < .3 else 0., wet=.05)
def wall_res(ctx, L, H=3., t=.30, tiles=True, caps=.05, clips=True, what="outer face", **k):
    ctx.hbox(0, L, 0, t, 0, H); ends(ctx.b, caps, x=((0, -1), (L, 1)), z=((H, 1),))
    return res(ctx, module=(L, 0, H), tiles=("x",) if tiles else (), pivot=f"start of the run (x = 0), {what} y = 0 facing -Y, z = 0 = floor level; body runs back to y = {t:.2f}", connections=[("wall_start", (0, 0, 0), (-1, 0, 0)), ("wall_end", (L, 0, 0), (1, 0, 0))], **(dict(clips=tile_clips(x0=0., x1=L, cap=True)) if clips else {}), **k)

# ---------------------------------------------------------------- lime plaster
def drip_plinth(ctx, L, zb, seed, n, hs, lo=.46, hi=.92):
    b = ctx.b; k0 = len(b.V); wall_face(b, FR, courses(L, hs, lo, hi, key_seed(seed, "p")), .14, .010, None, LIME, .004, .014, .005, .004, .012, .07, .22, .15)
    for i in range(k0, len(b.V)): b.V[i] = b.V[i] + (0, -.045, 0)
    for i in range(n): strut(b, (L * i / n, -.018, zb + .012), (L * (i + 1) / n, -.018, zb + .012), .115, .045, LIME, key_seed(seed, "drip", i % n), up=(0, -.38, 1), r=.007, grime=.5, moss=.18)
# ---------------------------------------------------------------- timber frame
def brace(ctx, p0, p1, bow, w=.12, d=.066, th=.15):
    p0, p1 = np.array(p0, float), np.array(p1, float); s = np.linspace(0, 1, 9); v = p1 - p0; n = np.array([-v[1], v[0]]) / np.linalg.norm(v); q = np.outer(1 - s, p0) + np.outer(s, p1) + np.outer(np.sin(math.pi * s), n) * bow; sweep(ctx.b, np.c_[q, np.full(9, -d)] @ FR[1].T + FR[0], w, th, FR[1][:, 2], TIMBER, ctx.sd("brace")); [peg(ctx, FR, *q[i], -d + th / 2 - .004) for i in (1, 7)]

# ---------------------------------------------------------------- brick foundations
def bricks(ctx, L, zb, zt, n, seed, rects=(), rings=(), ks=4.5):
    """English bond, brick by brick; bricks are cut at openings (rects) and at arch rings (centre, inner, outer radius, half angle, springing)."""
    b = ctx.b; ch = (zt - zb) / n; full = 4. / 18
    for k in range(n):
        w = full / 2 if k % 2 else full; m = int(round(L / w)); z = zb + k * ch; pr = .055 if k == 0 else .028 if k == 1 else 0.
        for i in range(m + 1):
            r = np.random.default_rng(key_seed(seed, k, i % m)); a = (i - .5) * w; p = rect(a, a + w, z, z + ch); q = shave(p, rects)
            for c, ri, ro, a0, zs in rings:
                if q is None: break
                if np.hypot(*(p.mean(0) - c)) < ri and p[:, 1].mean() > zs - ch: q = None; break          # brick inside the opening
                q = cut_ring(q, c, ri, ro, a0, .002)
            if q is None or poly_area(q) < 6e-4: continue
            zz = z + ch / 2; d = float(sstep(-.45, -1., zz)); br = r.random() < .05; off = r.uniform(-.0025, .0035) - (.004 if br else 0); C = dict(grime=.35 + .35 * d, wet=.12 + .42 * d); lo, hi = q.min(0), q.max(0)
            if len(q) == 4 and abs(poly_area(q) - np.prod(hi - lo)) < 1e-6:
                if hi[0] - lo[0] > .02 and hi[1] - lo[1] > .02: bx(b, FR, lo[0] + .005, hi[0] - .005, lo[1] + .005, hi[1] - .005, -.10, pr + off, BRICKFACE, key_seed(seed, k, i % m, "b"), r=.0075 if br else .0055, jit=.0022, **C)
            else:
                q = inset_poly(q, .005)
                if q is not None and poly_area(q) > 3e-4: prism(b, q, (FR[0] + FR[1][:, 2] * (pr + off), FR[1]), .10 + pr, BRICKFACE, key_seed(seed, k, i % m, "b"), 0., back=False, **C)
def brick_ring(ctx, c, ri, ro, a0, seed, rows=1, w=.078, pr=.012):
    n = max(5, int(round(2 * a0 * ri / w))) | 1; e = np.linspace(-a0, a0, n + 1); r = np.random.default_rng(seed); rr = np.linspace(ri, ro, rows + 1)
    for j in range(rows):
        for k in range(n): q = np.array([c + q_ * np.array([math.sin(a), math.cos(a)]) for q_, a in ((rr[j], e[k]), (rr[j + 1], e[k]), (rr[j + 1], e[k + 1]), (rr[j], e[k + 1]))]); prism(ctx.b, inset_poly(q[::-1] if poly_area(q) < 0 else q, .004), (FR[0] + FR[1][:, 2] * (pr + r.uniform(-.002, .003)), FR[1]), .15, BRICKFACE, ctx.sd("rg"), (math.pi / 2 - (e[k] + e[k + 1]) / 2), back=False, grime=.45, wet=.15)
def foundation_top(ctx, L, seed, zt, zb, t=.34):
    b = ctx.b; n = int(L)
    def algae(P, C): n_ = fbm3(around(P, L) * 2.2 + 1.3, seed % 991, 3); z = P[:, 2] + .18 * n_; return np.c_[C[:, 0], C[:, 1] + .55 * sstep(-.55, -.98, z) * sstep(-.25, .35, n_), C[:, 2:]]
    b.paint(algae)
    for k in range(n + 1): bx(b, FR, k - .5 + .003, k + .5 - .003, zt + .002, 0, -t, .045, LIME, key_seed(seed, "cap", k % n), hewn=True, r=.014, amp=.004, chips=.010, grime=.5, moss=.10)
def found_res(ctx, L, zb, **k):
    ctx.hbox(0, L, -.02, .34, zb, 0); ends(ctx.b, .04, x=((0, -1), (L, 1)))
    return res(ctx, module=(L, 0, 0), tiles=("x",), clips=tile_clips(x0=0., x1=L, cap=True), pivot=f"start of the run (x = 0), brick face y = 0 facing -Y, z = 0 = TOP of the wall (floor level); wall reaches z = {zb:.1f} and y = 0.34", connections=[("wall_start", (0, 0, 0), (-1, 0, 0)), ("wall_end", (L, 0, 0), (1, 0, 0))], **k)
# ---------------------------------------------------------------- round corners
def jamb_lip(b, o, back=.010, side=.012):
    """Mortar between the edge of the window jamb and the rounded edge of the stones beside it (curved walls: the jamb is a sheet that stops at the wall line)."""
    for x, s in ((o["x0"], -1), (o["x1"], 1)):
        V = np.array([(x + s * side, o["z0"], -back), (x, o["z0"], 0.), (x, o["z1"], 0.), (x + s * side, o["z1"], -back)]); uv = np.array([(0, o["z0"]), (.016, o["z0"]), (.016, o["z1"]), (0, o["z1"])]) / TILE_M[LIME]; V, uv = (V, uv) if s < 0 else (V[::-1], uv[::-1]); b.add(V @ FR[1].T + FR[0], [[0, 1, 2, 3]], uv[None], [0, 0, .55, .52], LIME)

def round_corner(seed, R0, wins, H=3., corbel=0., guard=True, notes="", hs=(.42, .78), mats=P_BLUE, pre=None, post=None, skip=(), blind=(), view=None, pivot_note="", conns=()):
    """Quarter-round corner of outer radius R0 in dressed stone. wins = window centres as fractions of the arc. corbel = height over which the top steps out to a square corner."""
    ctx = Ctx(seed); b, t = ctx.b, .30; Hc = H - corbel; L = R0 * math.pi / 2; r = np.random.default_rng(seed); hp, ht = .36, .18 if not corbel else 0.; nc = 8 if not corbel else 6; h = (Hc - hp - ht) / nc; W = [dict(type="window", x0=L * f - w / 2, x1=L * f + w / 2, z0=hp + 2 * h, z1=hp + 6 * h, leaves=2, rows=4, cols=1) for f, w in wins]; wf = lambda P: np.broadcast_to([.1, .1, .6, .5], (len(P), 4)); hole = [(o["x0"], o["x1"], o["z0"], o["z1"]) for o in W]
    surf(ctx, FR, 0, L, 0, H if not corbel else Hc + .01, [(a - .01, c + .01, d - .01, e + .01) for a, c, d, e in hole], PLASTER, 0., .12, wf, -.020); surf(ctx, BACK(L, t), 0, L, 0, H, mir(L, hole), PLASTER, .003, .2, lambda P: np.broadcast_to([0, 0, .2, .5], (len(P), 4)))
    inw = lambda z: any(o["z0"] - .01 < z < o["z1"] + .01 for o in W)
    for x0, x1, z0, z1, sid in courses(L, [hp] + [h] * nc + ([ht] if ht else []), *hs, seed, periodic=False):
        k = int(round((z0 - hp) / h)) if z0 > 0 else -1; base, top = z0 < .01, z1 > H - .01; pr = .045 if base else .030 if top else 0.; parts = [(x0, x1)]; lint = [abs(z0 - o["z1"]) < .01 for o in W]
        for o, l in zip(W, lint):
            g = 0. if o["z0"] - .01 < (z0 + z1) / 2 < o["z1"] + .01 else .04 if l else None
            if g is not None: parts = [q for a, c in parts for q in ((a, min(c, o["x0"] - g)), (max(a, o["x1"] + g), c)) if q[1] - q[0] > .06]
        for a_, c_, d_, e_ in skip:                                            # stones taken out for a repair
            if d_ < (z0 + z1) / 2 < e_: parts = [q for a, c in parts for q in ((a, min(c, a_)), (max(a, c_), c)) if q[1] - q[0] > .05]
        for a, c in parts:
            q = rect(a, c, z0, z1); nv = np.array([h, .16]) / math.hypot(h, .16)
            for o, l in zip(W, lint):
                if l and q is not None and abs(c - o["x0"] + .04) < .5 and c <= o["x0"]: q = clip_poly(q, nv, nv @ np.array([o["x0"] - .04, z0]))
                if l and q is not None and abs(a - o["x1"] - .04) < .5 and a >= o["x1"]: q = clip_poly(q, nv * (-1, 1), (nv * (-1, 1)) @ np.array([o["x1"] + .04, z0]))
            q = None if q is None else inset_poly(q, .004)
            if q is not None and poly_area(q) > .004: stone(b, q, FR, pr + r.uniform(-.004, .004), .16, LIME, sid + int(a * 100), .075, rr=.014, dome=.005, amp=.004, tilt=.010, chips=.012, corner=.014, grime=.55, moss=.30 if base else .04, wet=.25 if base else .03)
    for o in W:
        reveal(ctx, FR, o, t, LIME); jamb_lip(b, o); e0, e1 = np.linspace(o["x0"] - .20, o["x1"] + .20, 6), np.linspace(o["x0"] - .04, o["x1"] + .04, 6); z0, z1 = o["z1"] - .008, o["z1"] + h
        for k in range(5): q = np.array([(e1[k], z0), (e1[k + 1], z0), (e0[k + 1], z1 + (.03 if k == 2 else 0)), (e0[k], z1 + (.03 if k == 2 else 0))]); stone(b, inset_poly(q, .0035), FR, .014 + (.012 if k == 2 else 0), .17, LIME, ctx.sd("vs"), .07, rr=.012, dome=.004, amp=.003, corner=.012, grime=.5)
        stone(b, rect(o["x0"] - .14, o["x1"] + .14, o["z0"] - .12, o["z0"] + .012), FR, .075, .24, LIME, ctx.sd("sill"), .07, rr=.014, dome=.003, amp=.003, corner=.012, grime=.5, moss=.12); window(ctx, FR, o, mats, .15) if W.index(o) not in blind else (bx(b, FR, o["x0"] - .01, o["x1"] + .01, o["z0"] - .01, o["z1"] + .01, -.14, -.085, PLASTER, ctx.sd("bf"), r=0, grime=.6), blind[W.index(o)](ctx, o))
    if pre: pre(ctx, L, W)
    for u0, u1 in ((0, .03), (L - .03, L)): bx(b, FR, u0, u1, 0, Hc, -t + .004, -.024, RUBBLE, 9, "v", r=0)
    na = max(10, int(L / .2)); us = np.linspace(0, L, na + 1); i = np.arange(na); m = na + 1
    for z, up in ((.0, False), (H - .001, True)): V = np.array([(u, y, z) for y in (.02, t) for u in us]); F = np.stack([i, i + 1, i + 1 + m, i + m], 1); F = F if up else F[:, ::-1]; b.add(V, F, V[:, :2][F], [0, 0, .5, .5], GRIT)
    def bend(V): a = V[:, 0] / R0; q = R0 - V[:, 1]; return np.c_[q * np.sin(a), R0 - q * np.cos(a), V[:, 2]]
    b.deform(bend); s2 = math.sqrt(.5)
    if guard: guard_stone(ctx, (R0 + .16) * s2, R0 - (R0 + .16) * s2, 0, .60, .17)
    if corbel:                                                                 # the wall steps out, course by course, to a square corner
        rad = lambda a, f, p: (R0 + p) * (1 - f + f / max(math.sin(a), math.cos(a))); pt = lambda a, q: np.array([q * math.sin(a), R0 - q * math.cos(a)]); n = 3
        for k in range(n):
            f = (k + 1) / n; z0, z1 = Hc + corbel * k / n, Hc + corbel * (k + 1) / n; e = np.array([0, .30, .62, math.pi / 2 - .62, math.pi / 2 - .30, math.pi / 2]) if k % 2 else np.array([0, .46, math.pi / 2 - .46, math.pi / 2])
            for a, c in zip(e[:-1], e[1:]):
                A = sorted({a, c, (a + c) / 2, *([math.pi / 4] if a < math.pi / 4 < c else [])}); P = [pt(q, rad(q, f, .012)) for q in A] + [pt(q, R0 - t + .004) for q in (c, a)]; P = np.array(P); P = P if poly_area(P) > 0 else P[::-1]; P = inset_poly(P, .004); prism(b, P, (np.array([0, 0, z1 - .003]), I3), z1 - z0 - .006, LIME, ctx.sd("cor"), 0., grime=.45 + .2 * r.random(), moss=.05)
        for q in np.linspace(0, math.pi / 2, 3)[1:-1]: pass
    es = sorted({0., L, *np.linspace(0, L, max(4, int(L / .8)) + 1), *[o[k] for o in W for k in ("x0", "x1")]})
    for a, c in zip(es[:-1], es[1:]): ctx.hulls.append([tuple(p) for p in bend(np.array([(u, y, z) for u in (a, c) for y in (0, t) for z in (0, Hc)], float))])
    if corbel: ctx.hulls.append([(x, y, z) for x, y in ((0, 0), (R0, 0), (R0, R0), (0, t), (R0 - t, R0)) for z in (Hc + corbel / 3, H)])
    ends(b, .10, x=((0, -1),), y=((R0, 1),), skip=(GRIT, RUBBLE, LIME))
    if post: post(ctx, bend)
    return res(ctx, module=(R0, R0, H), pivot=pivot_note + f"where the street face of the incoming wall ends: (0, 0, 0), incoming face y = 0 facing -Y; the outgoing face is x = {R0:g} facing +X, starting at y = {R0:g}", connections=[("wall_in", (0, 0, 0), (-1, 0, 0)), ("wall_out", (R0, R0, 0), (0, 1, 0)), *conns], notes=notes, view=view or dict(az=-45, ground_z=0.))
