#!/usr/bin/env python3
"""ORRA-0001..0020 - Bellmouth modular town architecture (V1, street standard).

    python generator.py --previews            full rebuild: textures, 20 FBX, .blend, manifest, previews
    python generator.py --skip-textures --only 7,9 --previews
Wall kit and open structures are built here; complete buildings come from specs/*.json through building_generator.py (Tool A, vendored).
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from building_generator import *

FR = frame((0, 0, 0), (0, -1, 0))                         # street face: u = +x, v = up, w = towards the street
CAT = "Modular town architecture"
STYLES["core"] = (GRIT, .30, .0)

# ---------------------------------------------------------------- helpers
def around(P, L): a = P[:, 0] * 2 * math.pi / L; r = L / (2 * math.pi); return np.c_[r * np.cos(a), r * np.sin(a), P[:, 2]]
def weather(L, seed, foot=0., wet=.10, moss=.10, grime=.30, rise=.7):
    """Wear that repeats with the module, so neighbours match in tone at the joint."""
    def fn(P):
        Q = around(P, L); n = fbm3(Q * 1.6 + 3.1, seed, 3); s = noise3(Q * (5, 5, .5), seed + 1); z = P[:, 2] - foot; k = sstep(rise, 0, z + .35 * n)
        return np.clip(np.stack([wet * k, moss * k * (.5 + n), grime * (.55 + .8 * n) + .22 * k + .16 * np.clip(s, 0, 1), np.full(len(P), .52)], 1), 0, 1)
    return fn

def rubble_course(L, hs, lo, hi, seed, z0=0., wave=.022, slant=.035):
    """Uneven courses for rough walling: bed joints wander, perpends lean; first and last bed stay level so panels stack. Repeats with L."""
    r = np.random.default_rng(seed); zs = z0 + np.r_[0, np.cumsum(hs)]; n = len(hs); amp = np.r_[0, r.uniform(.5, 1, n - 1) * wave, 0]; ph = r.uniform(0, 6.28, (n + 1, 2)); bed = lambda k, x: zs[k] + amp[k] * (.6 * math.sin(2 * math.pi * x / L * 2 + ph[k, 0]) + .4 * math.sin(2 * math.pi * x / L * 5 + ph[k, 1])); out = []
    for k in range(n):
        ls = split_len(L, lo, hi, r); x = r.uniform(-.6, -.3) * ls[0]; xs = x + np.r_[0, np.cumsum(ls)]; of = r.uniform(-slant, slant, len(ls) + 1); of[-1] = of[0]
        for i in range(len(ls)):
            for d in ((0, L) if i == 0 else (0,)):        # the stone on the joint appears at both ends
                a, c = xs[i] + d, xs[i + 1] + d; out.append((np.array([(a, bed(k, a)), (c, bed(k, c)), (c + of[i + 1], bed(k + 1, c + of[i + 1])), (a + of[i], bed(k + 1, a + of[i]))]), key_seed(seed, k, i)))
    return out

def sweep(b, pts, w, h, side, mat=TIMBER, seed=0, grime=.45):
    """Rectangular section swept along a polyline (curved braces). side = constant width direction."""
    pts = np.asarray(pts, float); side = np.asarray(side, float); t = np.gradient(pts, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; up = np.cross(t, side); up /= np.linalg.norm(up, axis=1)[:, None]; n = len(pts); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]; r = np.random.default_rng(seed); o = r.random(2)
    q = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; V = np.concatenate([pts + side * a * w / 2 + up * c * h / 2 for a, c in q]); per = np.r_[0, np.cumsum([w, h, w, h])]; F, U = [], []
    for k in range(4):
        j = (k + 1) % 4
        for i in range(n - 1): F.append((k * n + i, k * n + i + 1, j * n + i + 1, j * n + i)); U.append([(s[i], per[k]), (s[i + 1], per[k]), (s[i + 1], per[k + 1]), (s[i], per[k + 1])])
    F += [(0, n, 2 * n, 3 * n), (4 * n - 1, 3 * n - 1, 2 * n - 1, n - 1)]; U += [[(0, 0), (w, 0), (w, h), (0, h)]] * 2; F = np.array(F); U = np.array(U) / TILE_M[mat] + o
    f0 = F[0]; nn = np.cross(V[f0[1]] - V[f0[0]], V[f0[3]] - V[f0[0]])
    if nn @ (V[f0].mean(0) - (pts[0] + pts[1]) / 2) < 0: F, U = F[:, ::-1], U[:, ::-1]
    b.add(V, F, U, [.0, .0, grime, r.random()], mat)

def peg(ctx, fr, u, v, w): O, R = fr; tube(ctx.b, [R @ np.array([u, v, w - .02]) + O, R @ np.array([u, v, w + .012]) + O], .013, TIMBER, 7, ctx.sd("peg"), caps=True, grime=.8)
def guard_stone(ctx, x, y, z0, h=.62, r=.17): zz = np.array([-.25, 0, .10, h * .5, h * .85, h]); tube(ctx.b, [(x, y, z0 + z) for z in zz], np.array([1.12, 1.1, 1.0, .86, .72, .34]) * r, LIME, 14, ctx.sd("gs"), amp=.012, freq=5, grime=.55, moss=.15); ctx.hbox(x - r, x + r, y - r, y + r, z0 - .2, z0 + h * .9)
def slab(ctx, L, z0, z1, wb, wf, mat=PLASTER, over=-.002, grime=.62): bx(ctx.b, FR, -over, L + over, z0, z1, wb, wf, mat, 7, r=0, grime=grime, uv_off=(0, 0), shade=.5)
def ends(b, depth, x=(), y=(), z=(), skip=()):
    """Strips that close the slits between sheets and cores at the module borders."""
    n0 = len(b.F)
    for ax, vals in enumerate((x, y, z)):
        for v, sg in vals: p, n = np.zeros(3), np.zeros(3); p[ax], n[ax] = v, sg; close_ends(b, [(p, n)], depth, None, skip, n0)
def res(ctx, **k): calm(ctx.b); d = dict(buf=ctx.b, hulls=ctx.hulls, sharp=SHARP); d.update(k); return d
PV_WALL = dict(az=-66)

# ---------------------------------------------------------------- 0001-0004: straight wall kit, 4 m repeat
def rough_limestone(seed):
    ctx = Ctx(seed); b, L, H = ctx.b, 4., 3.; hs = split_len(H, .17, .31, np.random.default_rng(key_seed(seed, "h"))); slab(ctx, L, 0, H, -.285, -.022)
    for p, sid in rubble_course(L, hs, .26, .62, seed):
        r = np.random.default_rng(sid); q = inset_poly(p, r.uniform(.006, .013)); big = r.random() < .12
        if q is not None: stone(b, q, FR, r.uniform(-.012, .012) + (.016 if big else 0), .15, LIME, sid, .055, rr=r.uniform(.016, .032), dome=r.uniform(.006, .022), amp=.008, freq=9., tilt=.035, wob=.10, chips=.016, grime=.75, moss=.10 if r.random() < .3 else 0., wet=.05)
    surf(ctx, (np.array([L, .30, 0]), FR[1] @ np.diag([-1, 1, -1.])), 0, L, 0, H, [], RUBBLE, .0, .5, weather(L, seed % 991)); ctx.hbox(0, L, 0, .30, 0, H)
    ends(b, .05, x=((0, -1), (L, 1)), z=((H, 1),))
    return res(ctx, module=(L, 0, H), tiles=("x",), clips=tile_clips(x0=0., x1=L, cap=True), pivot="start of the run (x = 0), outer face y = 0 facing -Y, z = 0 = floor level; body runs back to y = 0.30", connections=[("wall_start", (0, 0, 0), (-1, 0, 0)), ("wall_end", (L, 0, 0), (1, 0, 0))], notes="Solid wall, no opening. Repeats every 4 m along +X and stacks every 3 m. One stone per course bridges the joint, so there is no straight seam. Street face is modelled stone by stone; the back is a flat coursed-rubble surface.", view=PV_WALL)

def plaster_wall(seed):
    ctx = Ctx(seed); b, L, H = ctx.b, 4., 3.; zb = .48; wf = weather(L, seed % 991, 0, .30, .28, .30); r = np.random.default_rng(seed); slab(ctx, L, 0, H, -.285, -.06)
    wall_face(b, FR, courses(L, [.24, .24], .50, .92, key_seed(seed, "p")), .14, .010, None, LIME, .004, .014, .005, .004, .012, .07, .22, .15); O, R = FR
    for i in range(1, len(b.V)): b.V[i] = b.V[i] + (0, -.045, 0)           # plinth stones stand 45 mm proud
    for i in range(4): strut(b, (i, -.018, zb + .012), (i + 1, -.018, zb + .012), .115, .045, LIME, key_seed(seed, "drip", i % 4), up=(0, -.38, 1), r=.007, grime=.5, moss=.18)
    holes, blobs = [], [((2.72, .98), (.46, .26), 11), ((.72, 2.30), (.20, .13), 12)]
    for (cx, cz), (rx, rz), sd in blobs: holes.append((cx - rx * 1.45, cx + rx * 1.45, cz - rz * 1.5, cz + rz * 1.5))
    patch = lambda X, Y: .007 * sstep(.0, .06, .42 - np.hypot((X - 1.55) / 1.25, (Y - 1.22) / .85) + .10 * fbm3(np.stack([X.ravel() * 3, Y.ravel() * 3, 0 * X.ravel()], 1), 5, 3).reshape(X.shape))
    surf(ctx, FR, 0, L, zb, H, holes, PLASTER, .010, .10, wf, 0., None, (0, 0), patch)
    for ((cx, cz), (rx, rz), sd), (a, c, d, e) in zip(blobs, holes):       # fallen plaster: ragged hole, broken edge, stones behind
        cr = sorted({*np.linspace(0, 2 * math.pi, 48, endpoint=False), *[math.atan2(z - cz, x - cx) % (2 * math.pi) for x in (a, c) for z in (d, e)]}); t = np.array(cr); n = len(t); dx, dz = np.cos(t), np.sin(t); q = np.stack([dx * 2.1, dz * 2.1, 0 * t + sd], 1); f = 1 + .30 * fbm3(q, sd, 3) + .10 * noise3(q * 5, sd + 1)
        k = np.minimum(np.where(np.abs(dx) > 1e-9, (c - a) / 2 / np.maximum(np.abs(dx), 1e-9), 9e9), np.where(np.abs(dz) > 1e-9, (e - d) / 2 / np.maximum(np.abs(dz), 1e-9), 9e9)); el = 1 / np.sqrt((dx / rx) ** 2 + (dz / rz) ** 2); ri = np.minimum(el * f, k * .93); ring = lambda rr, w: np.stack([cx + dx * rr, cz + dz * rr, 0 * t + w], 1)
        P = np.concatenate([ring(k, 0.), ring(ri, 0.), ring(ri - .004, -.006), ring(ri - .016, -.034)]); W = P @ R.T + O; C = wf(W); C[n:, 2] = np.clip(C[n:, 2] + .15, 0, 1); C[2 * n:, 2] = .55; i = np.arange(n); j = (i + 1) % n; F = np.concatenate([np.stack([i + m * n, j + m * n, j + (m + 1) * n, i + (m + 1) * n], 1) for m in range(3)]); b.add(W, F, (P[:, :2] / TILE_M[PLASTER])[F], C, PLASTER)
        st = [(clip_poly(clip_poly(clip_poly(clip_poly(p, (-1, 0), -(a - .02)), (1, 0), c + .02), (0, -1), -(d - .02)), (0, 1), e + .02), s) for p, s in rubble_course(1.4 if rx > .3 else .8, split_len(e - d + .2, .13, .2, r), .17, .34, sd) for p in [p + (a - .1, d - .1)]]
        for p, s in st:
            p = None if p is None else inset_poly(p, .008)
            if p is not None and poly_area(p) > .002: stone(b, p, (O - R[:, 2] * .030, R), 0, .08, LIME, s, .05, rr=.018, dome=.010, amp=.006, tilt=.03, back=False, grime=.8)
    surf(ctx, (np.array([L, .30, 0]), R @ np.diag([-1, 1, -1.])), 0, L, 0, H, [], PLASTER, .0, .5, weather(L, 77, 0, 0, 0, .2)); ctx.hbox(0, L, 0, .30, 0, H); ctx.hbox(0, L, -.05, 0, 0, zb)
    ends(b, .08, x=((0, -1), (L, 1)), z=((H, 1),))
    return res(ctx, module=(L, 0, H), tiles=("x",), clips=tile_clips(x0=0., x1=L, cap=True), pivot="start of the run (x = 0), plaster face y = 0 facing -Y, z = 0 = floor level; body runs back to y = 0.30, plinth projects 45 mm", connections=[("wall_start", (0, 0, 0), (-1, 0, 0)), ("wall_end", (L, 0, 0), (1, 0, 0))], notes="Solid wall, no opening. Repeats every 4 m along +X. The two spalls and the repair patch repeat with it: do not run more than two in a row without 0001, 0003 or an opening between them. Street level only (stone plinth and drip course).", view=PV_WALL)

def frame_wall(seed):
    ctx = Ctx(seed); b, L, H, t = ctx.b, 4., 3., .20; O, R = FR; w = -.036; J = dict(r=.007, grime=.45); f0, f1 = -.16, .0; K = dict(r=.007, jit=.003, grime=.45); wf = weather(L, seed % 991, 0, .08, .06, .32, .5); P = lambda u, v, q: R @ np.array([u, v, q]) + O
    holes = [(1.41, 2.59, .22, 1.40)]; surf(ctx, FR, 0, L, 0, H, holes, PLASTER, .008, .25, wf, w); surf(ctx, (np.array([L, t, 0]), R @ np.diag([-1, 1, -1.])), 0, L, 0, H, [], PLASTER, 0., .5, weather(L, 78, 0, 0, 0, .2))
    bx(b, FR, 0, L, 0, .22, f0, f1 + .014, seed=1, **J); bx(b, FR, 0, L, H - .20, H, f0, f1 + .014, seed=2, **J)
    for a, c, sd in ((0, .12, 3), (L - .12, L, 3)): bx(b, FR, a, c, .215, H - .195, f0, f1, seed=sd, grain="v", **J)
    for u in (1.33, 2.67): bx(b, FR, u - .08, u + .08, .21, H - .19, f0, f1, seed=ctx.sd("post"), grain="v", **K)
    for a, c, z in ((.12, 1.25, 1.52), (1.41, 2.59, 1.47), (2.75, 3.88, 1.52)): bx(b, FR, a - .01, c + .01, z - .07, z + .07, f0, f1 - .003, seed=ctx.sd("rail"), **K); [peg(ctx, FR, q, z, f1) for q in (a - .05, c + .05)]
    for a, c in ((.66, .78), (3.22, 3.34)): bx(b, FR, a, c, .21, 1.46, f0, f1 - .004, seed=ctx.sd("stud"), grain="v", **K)
    for (u0, v0), (u1, v1), bg in (((1.27, 1.62), (.20, H - .22), .16), ((2.73, 1.62), (3.80, H - .22), -.16)):       # arched wind braces
        s = np.linspace(0, 1, 9); d = np.array([u1 - u0, v1 - v0]); n = np.array([-d[1], d[0]]) / np.linalg.norm(d); q = np.outer(1 - s, (u0, v0)) + np.outer(s, (u1, v1)) + np.outer(np.sin(math.pi * s), n) * bg; sweep(b, np.c_[q, np.full(9, -.066)] @ R.T + O, .124, .15, R[:, 2], TIMBER, ctx.sd("brace")); [peg(ctx, FR, *q[i], -.004) for i in (1, 7)]
    bx(b, FR, 1.94, 2.06, 1.53, H - .19, f0, f1 - .004, seed=ctx.sd("stud"), grain="v", **K)
    Lb, Wb = .2199, .0733; c, s = math.cos(math.pi / 4), math.sin(math.pi / 4); Q = np.array([(c, -s), (s, c)]); rr = np.random.default_rng(seed)      # herringbone brick nogging in one repaired bay
    for k in range(-24, 25):
        for m in range(-8, 9):
            o = np.array([k * Wb + m * Lb, k * Wb - m * Lb])
            for p in (rect(o[0], o[0] + Lb, o[1], o[1] + Wb), rect(o[0] + Lb, o[0] + Lb + Wb, o[1] + Wb - Lb, o[1] + Wb)):
                p = p @ Q.T + (2.0, .81); x = clip_poly(clip_poly(clip_poly(clip_poly(p, (1, 0), 2.60), (-1, 0), -1.40), (0, 1), 1.41), (0, -1), -.21)
                if x is None: continue
                x = inset_poly(x, .005)
                if x is not None and poly_area(x) > 4e-4: e = p[1] - p[0] if np.linalg.norm(p[1] - p[0]) > .1 else p[2] - p[1]; prism(b, x, (O + R[:, 2] * (w + .010 + rr.uniform(-.004, .004)), R), .05, BRICKFACE, ctx.sd("nog"), math.atan2(e[1], e[0]), back=False, grime=.45)
    bx(b, FR, 1.40, 2.60, .21, 1.41, -.10, w - .004, GRIT, 5, r=0, grime=.6)
    for u in (1.33, 2.67): [peg(ctx, FR, u + d, z, f1 + .014) for z in (.11, H - .10) for d in (-.03, .03)]
    ctx.hbox(0, L, 0, t, 0, H)
    ends(b, .06, x=((0, -1), (L, 1)), z=((H, 1),))
    return res(ctx, module=(L, 0, H), tiles=("x",), pivot="start of the run (x = 0), face of the posts y = 0 facing -Y, z = 0 = floor level; body runs back to y = 0.20", connections=[("wall_start", (0, 0, 0), (-1, 0, 0)), ("wall_end", (L, 0, 0), (1, 0, 0))], notes="Solid wall, no opening. Repeats every 4 m along +X and stacks every 3 m. Each panel carries one half post at both ends; two panels side by side give the usual double post with a joint down the middle. Set it on 0004 or on a stone storey, never straight on wet ground.", view=PV_WALL)

def brick_foundation(seed):
    ctx = Ctx(seed); b, L = ctx.b, 4.; zt, zb = -.09, -1.; n = 12; ch = (zt - zb) / n; ks = 18; vent = (1.89, 2.21, -.09 - 6 * ch, -.09 - 4 * ch); [bx(b, FR, q0, q1, r0, r1, -.325, -.016, GRIT, 7, r=0, grime=.8, uv_off=(0, 0), shade=.5) for q0, q1, r0, r1 in ((.002, L - .002, zb, vent[2]), (.002, L - .002, vent[3], zt), (.002, vent[0], vent[2], vent[3]), (vent[1], L - .002, vent[2], vent[3]))]          # core with a real recess behind the air vent
    for k in range(n):
        head = k % 2 == 1; w = L / (2 * ks if head else ks); m = int(round(L / w)); z = zb + k * ch; pr = .055 if k == 0 else .028 if k == 1 else 0.
        for i in range(m + 1):
            r = np.random.default_rng(key_seed(seed, k, i % m)); a = (i - .5) * w; q = a + w
            if z + ch / 2 < vent[3] and z + ch / 2 > vent[2]:
                if a > vent[0] - .02 and q < vent[1] + .02: continue
                if a < vent[0] < q: q = vent[0]
                elif a < vent[1] < q: a = vent[1]
            zz = z + ch / 2; d = float(sstep(-.45, -1., zz)); br = r.random() < .05; off = r.uniform(-.0025, .0035) - (.004 if br else 0); bx(b, FR, a + .005, q - .005, z + .005, z + ch - .005, -.10, pr + off, BRICKFACE, key_seed(seed, k, i % m, "b"), r=.0075 if br else .0055, jit=.0022, grime=.35 + .35 * d, wet=.12 + .42 * d)
    def algae(P, C): Q = around(P, L); n = fbm3(Q * 2.2 + 1.3, seed % 991, 3); z = P[:, 2] + .18 * n; return np.c_[C[:, 0], C[:, 1] + .55 * sstep(-.55, -.98, z) * sstep(-.25, .35, n), C[:, 2:]]
    b.paint(algae)
    for k in range(5): u0, u1 = L * (k - .5) / 4, L * (k + .5) / 4; bx(b, FR, u0 + .003, u1 - .003, zt + .002, 0, -.34, .045, LIME, key_seed(seed, "cap", k % 4), hewn=True, r=.014, amp=.004, chips=.010, grime=.5, moss=.10)
    u0, u1, v0, v1 = vent; bx(b, FR, u0, u1, v0, v1, -.14, -.12, GRIT, 3, r=0, grime=1., wet=.6)
    for a, c, d, e, g in ((u0 + .004, u1 - .004, v0 + .004, v0 + .022, "u"), (u0 + .004, u1 - .004, v1 - .022, v1 - .004, "u"), (u0 + .004, u0 + .022, v0 + .02, v1 - .02, "v"), (u1 - .022, u1 - .004, v0 + .02, v1 - .02, "v"), *[(u0 + .022 + (u1 - u0 - .044) * k / 7 - .006, u0 + .022 + (u1 - u0 - .044) * k / 7 + .006, v0 + .02, v1 - .02, "v") for k in range(1, 7)]): bx(b, FR, a, c, d, e, -.030, -.006, IRON, ctx.sd("ab"), g, r=.002, grime=.7)
    surf(ctx, (np.array([L, .33, 0]), FR[1] @ np.diag([-1, 1, -1.])), 0, L, zb, zt, [], BRICK, 0., .5, weather(L, 79, zb, .4, .3, .3)); ctx.hbox(0, L, -.02, .34, zb, 0)
    ends(b, .04, x=((0, -1), (L, 1)))
    return res(ctx, module=(L, 0, 0), tiles=("x",), clips=tile_clips(x0=0., x1=L, cap=True), pivot="start of the run (x = 0), brick face y = 0 facing -Y, z = 0 = TOP of the wall (floor level); wall reaches z = -1.0 and y = 0.34", connections=[("wall_start", (0, 0, 0), (-1, 0, 0)), ("wall_end", (L, 0, 0), (1, 0, 0))], notes="Foundation wall under 0001 to 0003: sink it into the ground so that about 0.15 to 0.6 m shows. English bond, every brick is geometry; two stepped footing courses, limestone capping with a drip, one cast-iron air vent per 4 m. Damp and moss are painted from the foot upwards.", view=dict(az=-66, eye=1.2))

# ---------------------------------------------------------------- 0005 / 0006: corners
def jamb_lip(b, o, back=.010, side=.012):
    """Mortar between the edge of the window jamb and the rounded edge of the stones beside it (curved walls: the jamb is a sheet that stops at the wall line)."""
    for x, s in ((o["x0"], -1), (o["x1"], 1)):
        V = np.array([(x + s * side, o["z0"], -back), (x, o["z0"], 0.), (x, o["z1"], 0.), (x + s * side, o["z1"], -back)]); uv = np.array([(0, o["z0"]), (.016, o["z0"]), (.016, o["z1"]), (0, o["z1"])]) / TILE_M[LIME]; V, uv = (V, uv) if s < 0 else (V[::-1], uv[::-1]); b.add(V @ FR[1].T + FR[0], [[0, 1, 2, 3]], uv[None], [0, 0, .55, .52], LIME)

def curved_corner(seed):
    ctx = Ctx(seed); b, R0, H, t = ctx.b, 2., 3., .30; L = R0 * math.pi / 2; r = np.random.default_rng(seed); hp, ht = .36, .18; nc = 8; h = (H - hp - ht) / nc; o = dict(type="window", x0=L / 2 - .36, x1=L / 2 + .36, z0=hp + 2 * h, z1=hp + 6 * h, leaves=2, rows=4, cols=1); hole = (o["x0"], o["x1"], o["z0"], o["z1"]); wf = lambda P: np.broadcast_to([.1, .1, .6, .5], (len(P), 4))
    surf(ctx, FR, 0, L, 0, H, [(hole[0] - .01, hole[1] + .01, hole[2] - .01, hole[3] + .01)], PLASTER, 0., .12, wf, -.020)
    surf(ctx, (np.array([L, t, 0]), FR[1] @ np.diag([-1, 1, -1.])), 0, L, 0, H, [(L - hole[1], L - hole[0], hole[2], hole[3])], PLASTER, .003, .2, lambda P: np.broadcast_to([0, 0, .2, .5], (len(P), 4))); reveal(ctx, FR, o, t, LIME); jamb_lip(b, o)
    for x0, x1, z0, z1, sid in courses(L, [hp] + [h] * nc + [ht], .42, .78, seed, periodic=False):
        k = int(round((z0 - hp) / h)) if z0 > 0 else -1; base, top = z0 < .01, z1 > H - .01; pr = .045 if base else .030 if top else 0.
        parts = [(x0, x1)]
        if o["z0"] - .01 < (z0 + z1) / 2 < o["z1"] + .01: parts = [q for q in ((x0, min(x1, o["x0"])), (max(x0, o["x1"]), x1)) if q[1] - q[0] > .06]
        elif abs(z0 - o["z1"]) < .01 and x1 > o["x0"] - .30 and x0 < o["x1"] + .30: parts = [q for q in ((x0, min(x1, o["x0"] - .04)), (max(x0, o["x1"] + .04), x1)) if q[1] - q[0] > .06]
        for a, c in parts:
            q = rect(a, c, z0, z1); lint = abs(z0 - o["z1"]) < .01
            if lint:                                       # cut back to the splayed sides of the flat arch
                nv = np.array([h, .16]) / math.hypot(h, .16); q = clip_poly(q, nv, nv @ np.array([o["x0"] - .04, z0])) if a < L / 2 else clip_poly(q, nv * (-1, 1), (nv * (-1, 1)) @ np.array([o["x1"] + .04, z0]))
            q = None if q is None else inset_poly(q, .004); sun = .5 - .5 * math.cos(2 * (a + c) / 2 / R0)
            if q is not None: stone(b, q, FR, pr + r.uniform(-.004, .004), .16, LIME, sid + int(a * 100), .075, rr=.014, dome=.005, amp=.004, tilt=.010, chips=.012, corner=.014, grime=.55, moss=.30 if base else .04, wet=.25 if base else .03)
    e0, e1 = np.linspace(o["x0"] - .20, o["x1"] + .20, 6), np.linspace(o["x0"] - .04, o["x1"] + .04, 6); z0, z1 = o["z1"] - .008, o["z1"] + h
    for k in range(5): q = np.array([(e1[k], z0), (e1[k + 1], z0), (e0[k + 1], z1 + (.03 if k == 2 else 0)), (e0[k], z1 + (.03 if k == 2 else 0))]); stone(b, inset_poly(q, .0035), FR, .014 + (.012 if k == 2 else 0), .17, LIME, ctx.sd("vs"), .07, rr=.012, dome=.004, amp=.003, corner=.012, grime=.5)
    stone(b, rect(o["x0"] - .14, o["x1"] + .14, o["z0"] - .12, o["z0"] + .012), FR, .075, .24, LIME, ctx.sd("sill"), .07, rr=.014, dome=.003, amp=.003, corner=.012, grime=.5, moss=.12); window(ctx, FR, o, P_BLUE, .15)
    for k in range(6): u = o["x0"] + (o["x1"] - o["x0"]) * (k + .5) / 6; tube(b, [(u, .045, o["z0"] - .01), (u, .045, o["z1"] + .01)], .009, IRON, 7, ctx.sd("bar"), grime=.7)       # window bars
    for q in (.33, .67): z = o["z0"] + (o["z1"] - o["z0"]) * q; tube(b, [(u, .045, z) for u in np.linspace(o["x0"] - .02, o["x1"] + .02, 7)], .010, IRON, 7, ctx.sd("bar"), grime=.7)
    for (u0, u1) in ((0, .03), (L - .03, L)): bx(b, FR, u0, u1, 0, H, -t + .004, -.024, RUBBLE, 9, "v", r=0)
    na = 14
    for z, up in ((.0, False), (H - .001, True)):
        us = np.linspace(0, L, na + 1); V = np.array([(u, y, z) for y in (.02, t) for u in us]); i = np.arange(na); m = na + 1; F = np.stack([i, i + 1, i + 1 + m, i + m], 1); F = F if up else F[:, ::-1]; b.add(V, F, V[:, :2][F], [0, 0, .5, .5], GRIT)
    def bend(V): a = V[:, 0] / R0; q = R0 - V[:, 1]; return np.c_[q * np.sin(a), R0 - q * np.cos(a), V[:, 2]]
    b.deform(bend); am = math.pi / 4; guard_stone(ctx, (R0 + .16) * math.sin(am), R0 - (R0 + .16) * math.cos(am), 0, .60, .17)
    es = [0, .30 * L, o["x0"], L / 2, o["x1"], .70 * L, L]; es = sorted(set(es))
    for a, c in zip(es[:-1], es[1:]):
        for z0, z1 in (((0, o["z0"]), (o["z1"], H), (o["z0"], o["z1"])) if o["x0"] - .01 < (a + c) / 2 < o["x1"] + .01 else ((0, H),)): ctx.hulls.append([tuple(p) for p in bend(np.array([(u, y, z) for u in (a, c) for y in (0, t) for z in (z0, z1)], float))])
    ends(b, .10, x=((0, -1),), y=((2., 1),), skip=(GRIT, RUBBLE, LIME))          # the bedding layer already covers the curved top
    return res(ctx, module=(2., 2., H), pivot="where the street face of the incoming wall ends: (0, 0, 0), incoming face y = 0 facing -Y; the outgoing face is x = 2 facing +X, starting at y = 2", connections=[("wall_in", (0, 0, 0), (-1, 0, 0)), ("wall_out", (2, 2, 0), (0, 1, 0))], notes="Quarter-round corner, outer radius 2.0 m, inner radius 1.7 m, barred window that does not open. Joins 0001 to 0003 at both ends; the outgoing wall is the same panel turned +90 degrees (Blender) and placed at (2, 2). Stacks every 3 m, but only the ground floor should keep the guard stone.", view=dict(az=-45, ground_z=0.))

def turn_stone(ctx, C, dA, dB, nA, nB, z0, z1, la, lb, pr, mat=LIME):
    """One dressed stone wrapping an obtuse corner: plan pentagon extruded upwards."""
    la, lb = la - .004, lb - .004; m = pr / math.cos(math.acos(np.clip(nA @ nB, -1, 1)) / 2); bi = (nA + nB) / np.linalg.norm(nA + nB); P = np.array([C + dA * la + nA * pr, C + bi * m, C + dB * lb + nB * pr, C + dB * lb - nB * .14, C + dA * la - nA * .14]); P = P if poly_area(P) > 0 else P[::-1]; r = np.random.default_rng(ctx.sd("ts")); sd = ctx.sd("t2")
    prism(ctx.b, P, (np.array([0, 0, z1 - .004]), I3), z1 - z0 - .008, mat, sd, 0., grime=.4 + .25 * r.random())

def chamfered_corner(seed):
    ctx = Ctx(seed); b, H, t = ctx.b, 3., .30; P = [np.array(p, float) for p in ((0, 0), (2.5, 0), (4, 1.5), (4, 4))]; ins = t * math.tan(math.pi / 8); gz = -.15; walls = []
    W = dict(S=([dict(type="shopfront", x0=.42, x1=2.02, z0=.55, z1=2.30)], [dict(type="window", x0=.70, x1=1.75, z0=3.85, z1=5.25)]), C=([dict(type="double_door", x0=.36, x1=1.76, z0=0., z1=2.62, arch=.40)], [dict(type="door", x0=.51, x1=1.61, z0=3.02, z1=5.30, open=False, threshold=True)]), E=([dict(type="window", x0=.62, x1=1.82, z0=.95, z1=2.35)], [dict(type="window", x0=.70, x1=1.75, z0=3.85, z1=5.25)]))
    for i, key in enumerate("SCE"):
        a, c = P[i], P[i + 1]; L = float(np.linalg.norm(c - a)); d = (c - a) / L; fr = frame((*a, 0), (d[1], -d[0], 0)); walls.append((fr, L)); il, ir = (0 if i == 0 else ins), (0 if i == 2 else ins)
        for k, st, mat in ((0, "rubble", None), (1, "plaster", W_ROSE)):
            ops = W[key][k]; [o.setdefault("id", f"{key}{k}") for o in ops]; wall(ctx, fr, L, k * H, (k + 1) * H, st, ops, t, il, ir, PLASTER, mat, gz if k == 0 else -9, 6. if k else 99., None, (.13 * i, .4 * k), step=.25)
            for o in ops:
                sun = sunlit(ctx, fr); surround(ctx, fr, o, "stone")
                if o["type"] == "window": window(ctx, fr, o, P_SAGE, .16); shutters(ctx, fr, o, "louver" if sun > .35 else "plank", P_SAGE, .02); hood(ctx, fr, o["x0"], o["x1"], o["z1"] + .33, .60)
                elif o["type"] == "shopfront": o["base"] = gz; shopfront(ctx, fr, o, P_SAGE)
                else: door(ctx, fr, o, t, P_SAGE, enter=k == 0)
        gaps = [(o["x0"] - .01, o["x1"] + .01) for o in W[key][0] if o["z0"] < .1]; plinth(ctx, fr, L, .30, gz - .35, gaps, ends=(0, 0)); [bx(b, fr, u0, u1, gz - .35, -.095, -.12, .03, LIME, ctx.sd("ut"), hewn=True) for u0, u1 in gaps]; ctx.hull(fr, 0, L, gz - .35, 0, -t, .02)
        for z0, z1, pr, sg in ((H - .10, H + .06, .06, .9), (2 * H - .22, 2 * H - .10, .07, .8), (2 * H - .10, 2 * H, .14, .8)):
            n = max(1, int(round(L / sg))); g = pr * math.tan(math.pi / 8); e = np.linspace(0 if i == 0 else -g, L if i == 2 else L + g, n + 1)
            for q in range(n): bx(b, fr, e[q] + .002, e[q + 1] - .002, z0, z1, -.10, pr, LIME, ctx.sd("str"), hewn=True, r=.012, amp=.003, grime=.5, moss=.08)
        bx(b, fr, 0 if i == 0 else ins * .3, L if i == 2 else L - ins * .3, 2 * H - .02 + .0015 * i, 2 * H - .004 + .0015 * i, -t + .001, -.09, GRIT, 3, r=0); bx(b, fr, 0 if i == 0 else -.05, L if i == 2 else L + .05, 2 * H - .001 + .0015 * i, 2 * H + .007 + .0015 * i, -.06, .155, COPPER, ctx.sd("fl"), r=.002, grime=.4)
        if i in (0, 2): u0, u1 = (.0, .20) if i == 0 else (L - .20, L); bx(b, fr, u0, u1, gz - .35, 2 * H - .025, -t + .004, -.008, RUBBLE, 5, "v", r=0, grime=.5)
    for j in (1, 2):
        (fA, LA), (fB, LB) = walls[j - 1], walls[j]; dA, dB, nA, nB = -fA[1][:2, 0], fB[1][:2, 0], fA[1][:2, 2], fB[1][:2, 2]; zs = np.r_[np.linspace(.30, H - .10, 10), np.linspace(H + .06, 2 * H - .22, 10)]
        for k, (z0, z1) in enumerate(zip(zs[:-1], zs[1:])):
            if k != 9: turn_stone(ctx, P[j], dA, dB, nA, nB, z0, z1, *((.36, .22) if k % 2 else (.22, .36)), .020)
        turn_stone(ctx, P[j], dA, dB, nA, nB, gz - .35, .30, .34, .34, .05)
    fr, L = walls[1]; n = 1; bx(b, fr, .10, L - .10, gz - .30, gz + .001 + .0, -.02, .42, LIME, ctx.sd("step"), hewn=True, r=.018, moss=.2)
    gallery(ctx, fr, .14, L - .14, 3.0, .95, brackets=True, rail="baluster", bays=1.85); O, R = fr
    lp = R @ np.array([L / 2, 2.78, .0]) + O; tube(b, [lp + R @ np.array(q) for q in ((0, 0, -.02), (0, .02, .25), (0, .0, .46))], .011, IRON, 7, ctx.sd("lb")); [tube(b, [lp + R @ np.array([.07 * math.cos(q), -.10 - z, .46 + .07 * math.sin(q)]) for q in np.linspace(0, 6.283, 8, endpoint=False)], .007, IRON, 5, ctx.sd("lr"), closed=True) for z in (0, .22)]; tube(b, [lp + R @ np.array([0, z, .46]) for z in (0, -.06, -.10)], np.array([.008, .02, .085]), COPPER, 9, ctx.sd("lc")); tube(b, [lp + R @ np.array([0, z, .46]) for z in (-.11, -.31)], .055, GLASS, 9, 1); tube(b, [lp + R @ np.array([0, z, .46]) for z in (-.31, -.345)], np.array([.075, .05]), COPPER, 9, ctx.sd("lc"))
    [tube(b, [lp + R @ np.array([.07 * math.cos(q), z, .46 + .07 * math.sin(q)]) for z in (-.10, -.32)], .005, IRON, 5, ctx.sd("lp")) for q in np.linspace(.4, 6.683, 4, endpoint=False)]
    ends(b, .05, x=((0, -1), (4., 1)), y=((0, -1), (4., 1)), z=((2 * H, 1),))
    return res(ctx, module=(4., 4., 6.), clear=ctx.clear, pivot="(0, 0, 0) = start of the street face (y = 0, facing -Y), z = 0 = ground-floor level, street grade z = -0.15; the side-street face is x = 4 facing +X and ends at y = 4", connections=[("wall_in", (0, 0, 0), (-1, 0, 0)), ("wall_out", (4, 4, 0), (0, 1, 0))], notes="Two-storey corner facade, NOT a closed building: the back is open, both wall ends are finished as butt joints, and there is no floor slab or roof. The ground-floor corner doors stand open (1.30 x 2.17 m clear, plus the arched light above); the balcony door above is closed.", view=dict(az=-45, ground_z=gz))

# ---------------------------------------------------------------- 0017 / 0018: arcade bay and archway
def arcade_bay(seed):
    ctx = Ctx(seed); b, L, D, H, t = ctx.b, 4., 3., 4., .46; g = -.15; pw = .40; o = dict(type="arch_open", x0=pw, x1=L - pw, z0=0., z1=3.15, arch=1.15, no_jambs=True, id="arch"); wf = weather(L, seed % 991, 0, .2, .18, .32); r = np.random.default_rng(seed)
    wall(ctx, FR, L, 0, H - .16, "plaster", [o], t, 0, 0, PLASTER, PLASTER, 0, 99., None, step=.2, trim_rev=LIME, hulls=False); surround(ctx, FR, dict(o, ring=.30), "stone"); fb = (np.array([L, t, 0]), FR[1] @ np.diag([-1, 1, -1.])); surround(ctx, fb, dict(o, ring=.24), "stone", proud=.010)
    zs = [.0015, .34, .67, 1.0, 1.34, 1.67, 2.0]          # the pier stands on kerb and paving, it does not run through them
    for e in (0, L):
        for k, (z0, z1) in enumerate(zip(zs[:-1], zs[1:])): q = pw + (.05 if k == 0 else .012 if k == 5 else 0.); pr = .06 if k == 0 else .045 if k == 5 else .018; bx(b, FR, e - q, e + q, z0 + .003, z1 - .003, -t - pr, pr, LIME, key_seed(seed, "pier", k), hewn=True, r=.016, amp=.005, chips=.012, grime=.55, moss=.35 if k == 0 else .04, wet=.2 if k == 0 else 0)
    fg = (np.zeros(3), I3); fl = courses(L, [.50, .46, .52, .44, .46], .55, .95, key_seed(seed, "floor"), z0=.32)       # passage paving, continuous along x
    b_ = Buf(); wall_face(b_, fg, fl, .10, .012, lambda p: p + (0, .0), LIME, .002, .014, .003, .003, .006, .16, .06, .08); b.merge(b_); bx(b, FR, .002, L - .002, g - .35, -.012, -2.75, -.02, PLASTER, 3, r=0, grime=.8)
    for k in range(5): bx(b, FR, L * (k - .5) / 4 + .003, L * (k + .5) / 4 - .003, g - .35, .004, -.32, .10, LIME, key_seed(seed, "kerb", k % 4), hewn=True, r=.018, grime=.55, moss=.25)
    f2 = frame((0, 2.7, 0), (0, -1, 0)); surf(ctx, f2, 0, L, 0, H - .1, [], PLASTER, .008, .3, wf); wall_face(b, (f2[0] + f2[1][:, 2] * .03, f2[1]), courses(L, [.36, .34], .5, .9, key_seed(seed, "dado")), .10, .010, None, LIME, .004, .014, .005, .004, .010, .08, .10, .08); surf(ctx, (np.array([L, D, 0]), FR[1] @ np.diag([-1, 1, -1.])), 0, L, g - .35, H - .1, [], RUBBLE, 0., .5, weather(L, 80, g, .2, .2, .3)); bx(b, f2, .0035, L - .0035, g - .345, H - .1, -.29, -.02, PLASTER, 4, r=0, grime=.6)
    bx(b, f2, .75, 3.25, .42, .50, .03, .47, TIMBER, ctx.sd("bench"), r=.010, jit=.003, grime=.5); [bx(b, f2, u - .13, u + .13, 0, .42, .04, .42, LIME, ctx.sd("bl"), hewn=True, r=.014, grime=.5) for u in (1.0, 3.0)]; ctx.hull(f2, .75, 3.25, 0, .5, .03, .47)
    for k in range(6): u = .8 * k; bx(b, FR, u - .075, u + .075, 3.44, 3.66, -2.75, -t + .05, TIMBER, key_seed(seed, "joist", k % 5), "w", r=.010, grime=.55); bx(b, FR, u - .10, u + .10, 3.24, 3.445, -2.71, -2.50, LIME, key_seed(seed, "corbel", k % 5), hewn=True, r=.02, grime=.5)
    ys = np.r_[t - .02, t - .02 + np.cumsum(split_len(2.72 - t + .02, .18, .26, r))]
    for i, (y0, y1) in enumerate(zip(ys[:-1], ys[1:])): bx(b, FR, 0, L, 3.66, 3.695, -y1 + .002, -y0 - .002, TIMBER, ctx.sd("cb"), r=.004, grime=.6)
    bx(b, FR, .005, L - .005, 3.70, H - .02, -D + .012, -t + .02, PLASTER, 6, r=0, grime=.6); bx(b, FR, .002, L - .002, H - .02, H - .004, -D + .002, -.30, COPPER, 7, r=0, grime=.4, uv_off=(0, 0))
    for k in range(5): a, c = L * (k - .5) / 4, L * (k + .5) / 4; bx(b, FR, a + .003, c - .003, H - .17, H, -.50, .09, LIME, key_seed(seed, "cope", k % 4), hewn=True, r=.016, grime=.5, moss=.12); bx(b, FR, a + .003, c - .003, H - .42, H - .30, -.08, .045, LIME, key_seed(seed, "band", k % 4), hewn=True, r=.012, grime=.45)
    hk = FR[1] @ np.array([2., 3.44, -1.6]); tube(b, [hk + (0, 0, .23), hk - (0, 0, .10)], .009, IRON, 6, 3); tube(b, [hk + (.035 * math.sin(a), 0, -.10 - .035 * (1 - math.cos(a))) for a in np.linspace(0, 4.6, 9)], .008, IRON, 6, 4)
    for x0, x1 in ((0, pw), (L - pw, L)): ctx.hbox(x0, x1, 0, t, g - .3, H)
    sx = np.linspace(pw, L - pw, 9)
    for a, c in zip(sx[:-1], sx[1:]): za, zc = (max(2.0, float(arch_z(np.array(q), o["x0"], o["x1"], 2.0, 1.15))) for q in (a, c)); ctx.hulls.append([(x, y, z) for x, zz in ((a, za), (c, zc)) for y in (0, t) for z in (zz, H)])
    ctx.hbox(0, L, -.10, 2.7, g - .3, 0); ctx.hbox(0, L, 2.7, D, g - .3, H); ctx.hbox(0, L, t, 2.7, 3.44, H); ctx.clear_box("passage", FR, .0, L, .02, 3.2, -2.2, -.55); ctx.clear_box("arch", FR, pw + .06, L - pw - .06, .02, 2.1, -.5, 0)
    for a, c in ((.002, .30), (L - .30, L - .002)): bx(b, FR, a, c, 2.0, H - .165, -t + .012, -.012, PLASTER, 8, r=0, grime=.6)          # masonry core: the cut ends of the arcade wall are solid
    ends(b, .05, x=((0, -1), (L, 1)), z=((H, 1),))
    return res(ctx, module=(L, 0, 0), tiles=("x",), clear=ctx.clear, clips=tile_clips(x0=0., x1=L, cap=True), pivot="start of the run in the middle of the first pier (x = 0), arcade face y = 0 facing -Y, z = 0 = passage floor, street grade z = -0.15", connections=[("bay_start", (0, 0, 0), (-1, 0, 0)), ("bay_end", (L, 0, 0), (1, 0, 0)), ("storey_above", (0, 0, H), (0, 0, 1))], notes="Walk-through. Repeats every 4 m along +X; each bay ends in the middle of a pier, so the first and last pier of a row need a wall or 0018 against them. Passage 2.2 m wide and 3.2 m to the beams; arch 3.2 m wide, 3.15 m at the crown. Top at z = 4.0 is a copper-covered terrace or the base for a storey.", view=dict(az=-58, ground_z=g))

def archway(seed):
    ctx = Ctx(seed); b, L, D = ctx.b, 4., 1.; g = 0.; xa, xb, zs, Ra = .8, 3.2, 2.0, 1.2; Rg = .34; cx = 2.; zc = 4.10; FB = frame((L, D, 0), (0, 1, 0)); r = np.random.default_rng(seed); K = dict(hewn=True, r=.016, amp=.005, chips=.014, grime=.5)
    hs = [-.50, .32, .66, 1.0, 1.34, 1.67, 2.0]
    for k, (z0, z1) in enumerate(zip(hs[:-1], hs[1:])):
        pr = .05 if k == 0 else .06 if k == 5 else .0; q = .5 if k % 2 else .3; dq = .6 if k % 2 else .4; rows = [(z0, z1 - .20, 0.), (z1 - .20, z1, .05)] if k == 5 else [(z0, z1, pr)]
        for za, zb_, p in rows:
            for x0, x1 in ((0, .8), (3.2, 4.)):
                m = x0 + (q if x0 < 1 else .8 - q)
                for u0, u1 in ((x0 - p, m), (m, x1 + p)):
                    for w0, w1 in ((-dq, p), (-D - p, -dq)): bx(b, FR, u0 + .003, u1 - .003, za + .003, zb_ - .003, w0 + .003, w1, LIME, ctx.sd("pb"), moss=.35 if k == 0 else .05, wet=.2 if k == 0 else 0, **K)
    core_o = dict(type="arch_open", x0=xa - .02, x1=xb + .02, z0=zs - .02, z1=zs + Ra + .02, arch=Ra + .02); O, R = FR; fs = (O - R[:, 2] * .03, R); hz = split_len(zc - zs, .27, .33, r); reveal(ctx, fs, dict(core_o), .94, PLASTER, floor=False, inner=True)
    surf(ctx, fs, .05, L - .05, zs, zc, [(xa - .02, xb + .02, zs - .02, zs + Ra + .02)], PLASTER, 0., .5); surf(ctx, (np.array([L, D - .03, 0]), R @ np.diag([-1, 1, -1.])), .05, L - .05, zs, zc, [(xa - .02, xb + .02, zs - .02, zs + Ra + .02)], PLASTER, 0., .5)
    n = 15; e = np.linspace(0, math.pi, n + 1)
    def around_arch(p):                                                       # cut face stones back to a tangent of the ring
        c = p.mean(0) - (cx, zs); d = np.hypot(*c); dn = c / d; return clip_poly(p, -dn, -(dn @ np.array([cx, zs]) + Ra + Rg - .012))
    for f in (FR, FB):
        for k in range(n): ro = Ra + Rg * (1.22 if k == n // 2 else 1.); q = np.array([(cx + q_ * math.cos(a), zs + q_ * math.sin(a)) for q_, a in ((Ra, e[k]), (ro, e[k]), (ro, e[k + 1]), (Ra, e[k + 1]))]); stone(b, inset_poly(q, .004), f, .022 + (.025 if k == n // 2 else r.uniform(-.004, .005)), .52, LIME, ctx.sd("v"), .065, rr=.014, dome=.005, amp=.004, corner=.014, grime=.5, chips=.010)
        z = zs
        for k, h in enumerate(hz):
            q = .5 if k % 2 else .3; st = [(x0, x1, z, z + h, ctx.sd("fs")) for (x0, x1) in ((lambda xs: zip(xs[:-1], xs[1:]))(q + np.r_[0, np.cumsum(split_len(L - 2 * q, .38, .66, r))]))]; wall_face(b, f, st, .16, .010, around_arch, LIME, .005, .015, .007, .005, .012, .06, .05, .02, min_area=.006); z += h
    z = zs
    for k, h in enumerate(hz):
        q = .5 if k % 2 else .3; dq = .6 if k % 2 else .4
        for x0, x1 in ((0, q), (L - q, L)): bx(b, FR, x0, x1, z + .003, z + h - .003, -dq + .003, 0, LIME, ctx.sd("cb"), **K); bx(b, FR, x0, x1, z + .003, z + h - .003, -D, -dq - .003, LIME, ctx.sd("cb"), **K)
        z += h
    for i in range(5):
        u0, u1 = -.09 + 4.18 * i / 5, -.09 + 4.18 * (i + 1) / 5
        for w0, w1 in ((-.5, .09), (-D - .09, -.5)): bx(b, FR, u0 + .002, u1 - .002, zc, zc + .15, w0 + .002, w1, LIME, ctx.sd("co"), moss=.12, **K)
        q = np.array([(-.05, zc + .15), (D + .05, zc + .15), (D + .05, zc + .22), (D / 2 + .10, zc + .42), (D / 2 - .10, zc + .42), (-.05, zc + .22)]); prism(b, q, (np.array([u1 - .003 - (.04 if i == 4 else 0), 0, 0]), np.stack([(0, 1, 0), (0, 0, 1), (1, 0, 0)], 1).astype(float)), (u1 - u0) - .006 - (.04 if i in (0, 4) else 0), LIME, ctx.sd("cs"), grime=.45 + .2 * r.random(), moss=.22)
    bx(b, FR, .06, L - .06, zc - .02, zc + .002, -D + .06, -.06, GRIT, 3, r=0)
    for x, sg in ((xa, 1), (xb, -1)):
        for z in (.55, 1.72): tube(b, [(x - sg * .05, .5, z), (x + sg * .055, .5, z), (x + sg * .062, .5, z + .012), (x + sg * .062, .5, z + .10)], .016, IRON, 8, ctx.sd("pin"), grime=.7)
        guard_stone(ctx, x - sg * .06, -.13, g, .60, .15)
    [bx(b, FR, xa + (xb - xa) * i / 4 + .004, xa + (xb - xa) * (i + 1) / 4 - .004, g - .10, .004, w0 + .004, w0 + .33 - .004, LIME, ctx.sd("sill"), hewn=True, r=.014, grime=.55, moss=.08) for i in range(4) for w0 in (-.995, -.66, -.33)]
    for x0, x1 in ((0, xa), (xb, L)): ctx.hbox(x0, x1, 0, D, g - .3, zs)
    sx = np.r_[0, np.linspace(xa, xb, 9), L]
    for a, c in zip(sx[:-1], sx[1:]): f_ = lambda q: zs + math.sqrt(max(Ra * Ra - (q - cx) ** 2, 0)); ctx.hulls.append([(x, y, z) for x, zz in ((a, f_(a)), (c, f_(c))) for y in (0, D) for z in (zz, zc + .15)])
    ctx.hbox(0, L, .1, D - .1, zc + .15, zc + .36); ctx.clear_box("passage", FR, xa + .08, xb - .08, .02, 2.1, -D - .02, .0)
    return res(ctx, module=(L, D, 0), clear=ctx.clear, pivot="left end of the street face (x = 0, y = 0 facing -Y), z = 0 = street paving, foundations to z = -0.5", connections=[("wall_start", (0, 0, 0), (-1, 0, 0)), ("wall_end", (L, 0, 0), (1, 0, 0))], notes="Walk-through. Free-standing or between two walls. Clear opening 2.4 m wide, 2.0 m to the springing, 3.2 m at the crown; four iron pintles are ready for a gate (no gate included). Finished on all four sides.", view=dict(az=-62, ground_z=0.))

# ---------------------------------------------------------------- 0020: market hall
def market_hall(seed):
    ctx = Ctx(seed); b = ctx.b; W, D, ze, T = 12., 16., 3.6, math.tan(math.radians(32)); g = -.15; na0, na1 = 4.4, 7.6; ys = np.linspace(.40, D - .40, 5); xo, xi = (.38, W - .38), (na0 - .08, na1 + .08); K = dict(r=.014, jit=.004, grime=.5); dk = lambda x: ze + (x if x < 6 else W - x) * T
    rs = dict(style="shed", cover="clay", pitch_deg=32, eave=.75, verge=.38, open_rafters=True, downpipes=False); roof(ctx, 0, na0, 0, D, ze, dict(rs, low="W"), ("E",)); roof(ctx, na1, W, 0, D, ze, dict(rs, low="E"), ("W",)); zl = dk(na0) + .95; roof(ctx, na0, na1, 0, D, zl, dict(style="gable", axis="y", cover="clay", pitch_deg=32, eave=.42, verge=.38, open_rafters=True, gutters=False))
    f0 = (np.zeros(3), np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0.]])); col = lambda x, y, z0, z1, s: (box(b, (z1 - z0, s, s), (x, y, (z0 + z1) / 2), np.stack([(0, 0, 1), (1, 0, 0), (0, 1, 0)], 1).astype(float), TIMBER, ctx.sd("post"), **K), ctx.hbox(x - s / 2, x + s / 2, y - s / 2, y + s / 2, z0, z1)); rb = .136; po, pi = dk(xo[0]) - rb, dk(xi[0]) - rb; zt = po - .24
    for y in ys:
        for x in xo:
            for k, (z0, z1, s) in enumerate(((g - .35, .16, .74), (.16, .52, .62), (.52, .88, .60), (.88, 1.02, .70))): hew(b, (s, s, z1 - z0 - .005), (x, y, (z0 + z1) / 2), I3, LIME, ctx.sd("pb"), r=.018, amp=.005, chips=.016, grime=.5, moss=.3 if k == 0 else .05, wet=.2 if k == 0 else 0)
            ctx.hbox(x - .31, x + .31, y - .31, y + .31, g - .3, 1.02); col(x, y, 1.01, zt - .23, .26)
        for x in xi: hew(b, (.56, .56, .60), (x, y, .20), I3, LIME, ctx.sd("pb"), r=.02, amp=.005, chips=.014, grime=.5); ctx.hbox(x - .28, x + .28, y - .28, y + .28, 0, .5); col(x, y, .49, pi - .23, .24)
        strut(b, (.08, y, zt - .115), (W - .08, y, zt - .115), .22, .24, TIMBER, ctx.sd("tie"), **K); strut(b, (na0 - .3, y, pi - .46), (na1 + .3, y, pi - .46), .16, .22, TIMBER, ctx.sd("col"), **K); strut(b, (6, y, pi - .36), (6, y, zl + (na1 - na0) / 2 * T - .20), .15, .15, TIMBER, ctx.sd("king"), **K)
        for x in (na0 - .0, na1 + .0): sgn = 1 if x < 6 else -1; strut(b, (x + sgn * .09, y, pi - .02), (x + sgn * .09, y, zl - .13), .14, .16, TIMBER, ctx.sd("lp"), up=(1, 0, 0), **K)
        for xo_, xi_, sg in ((xo[0], xi[0], 1), (xo[1], xi[1], -1)):
            q = xo_ + sg * 2.0; strut(b, (q, y, zt), (q, y, dk(q) - rb - .20), .15, .15, TIMBER, ctx.sd("qs"), up=(1, 0, 0), **K)
            for x, s in ((xo_, sg), (xi_, -sg), (xi_, sg)): strut(b, (x + s * .10, y, zt - 1.0), (x + s * .80, y, zt - .22), .12, .15, TIMBER, ctx.sd("kb"), up=(0, 1, 0), **K)
    for y0, y1 in [(-.30, ys[1]), (ys[1], ys[2]), (ys[2], ys[3]), (ys[3], D + .30)]:
        for x in xo: strut(b, (x, y0, po - .12), (x, y1, po - .12), .20, .24, TIMBER, ctx.sd("pl"), **K)
        for x in xi: strut(b, (x, y0, pi - .115), (x, y1, pi - .115), .18, .23, TIMBER, ctx.sd("pl"), **K)
        for x in (xo[0] + 2.0, xo[1] - 2.0): strut(b, (x, y0, dk(x) - rb - .10), (x, y1, dk(x) - rb - .10), .16, .20, TIMBER, ctx.sd("pu"), **K)
        for x in (na0 + .09, na1 - .09): strut(b, (x, y0, zl - .10), (x, y1, zl - .10), .14, .18, TIMBER, ctx.sd("lpl"), **K)
    for y in ys:
        for x in xo:
            for s in (-1, 1):
                if ys[0] - .1 < y + s * .8 < ys[-1] + .1: strut(b, (x, y + s * .10, po - 1.15), (x, y + s * .78, po - .22), .11, .14, TIMBER, ctx.sd("kb"), up=(1, 0, 0), **K)
    for x, sg in ((na0, -1), (na1, 1)):                                        # louvred lantern: warm air and smoke leave, low sun stays out
        fr = frame((x, 0 if sg > 0 else D, 0), (sg, 0, 0)); zb = dk(na0) + .16; bx(b, fr, 0, D, zb - .10, zb + .07, -.05, .06, COPPER, ctx.sd("fl"), r=.004, grime=.4); n = int((zl - zb - .20) / .115)
        for u0, u1 in zip(np.linspace(0, D, 9)[:-1], np.linspace(0, D, 9)[1:]):
            bx(b, fr, u0 - .045, u0 + .045, zb + .05, zl - .10, -.06, .03, TIMBER, ctx.sd("lm"), "v", r=.006)
            for i in range(n): box(b, (u1 - u0 - .09, .14, .016), fr[1] @ np.array([(u0 + u1) / 2, zb + .14 + .115 * i, -.015]) + fr[0], fr[1] @ rot("x", math.radians(40)), TIMBER, ctx.sd("lv"), r=0, grime=.5)
        bx(b, fr, D - .045, D + .045, zb + .05, zl - .10, -.06, .03, TIMBER, ctx.sd("lm"), "v", r=.006)
    for y, s in ((0., 1), (D, -1)):                                            # boarded gables above the tie beams
        fr = frame((0 if s > 0 else W, y, 0), (0, -s, 0)); top = ZTop([(0, ze + .02), (na0, dk(na0)), (na0 + .001, zl), (6, zl + 1.6 * T), (na1 - .001, zl), (na1, dk(na0)), (W, ze + .02)]); xs = np.r_[0, np.cumsum(split_len(W, .16, .24, np.random.default_rng(ctx.sd("gb"))))]; z0 = zt + .02
        for a, c in zip(xs[:-1], xs[1:]):
            h = min(top(a + .004), top(c - .004))
            if h - z0 > .06: bx(b, fr, a + .003, c - .003, z0 + np.random.default_rng(ctx.sd("j")).uniform(-.03, 0), h, -.03, .0, TIMBER, ctx.sd("gbd"), "v", r=.004, jit=.0015, grime=.5)
        bx(b, fr, .1, W - .1, zt - .02, zt + .10, -.02, .05, TIMBER, ctx.sd("gr"), r=.008)
    for x0, x1 in ((.02, 5.84), (6.16, W - .02)): flag_floor(ctx, x0, x1, .02, D - .02, 0., .85, hull=False, moss=.04)
    r = np.random.default_rng(seed); yy = np.r_[.02, .02 + np.cumsum(split_len(D - .04, .16, .24, r))]
    for a, c in zip(yy[:-1], yy[1:]): box(b, (.30, c - a - .010, .10), (6, (a + c) / 2, -.075 + r.uniform(-.003, .003)), I3, BASALT, ctx.sd("dr"), r=.012, jit=.002, wet=.55, moss=.10, grime=.6)
    for s, L in (("S", W), ("N", W), ("E", D), ("W", D)):                     # kerb, cut by the drain outlet on the street side
        fr, L = side_frame((0, W, 0, D), s); n = int(round(L / 1.0)); [bx(b, fr, L * i / n - (.08 if i == 0 else 0), L * (i + 1) / n - .005 + (.08 if i == n - 1 else 0), g - .35, .006, -.10, .10, LIME, ctx.sd("kb"), hewn=True, r=.02, moss=.25, grime=.55) for i in range(n)]
    ctx.hbox(-.1, W + .1, -.1, D + .1, g - .35, 0)
    for x, sx in ((-.75 - .068, xo[0]), (W + .75 + .068, xo[1])):             # rainwater: pipes drop to the end posts
        for y in (ys[0], ys[-1]): zg = ze - .75 * T - .05; px = sx + (-.31 - .045 if sx < 6 else .31 + .045); d = np.array([x, y, zg]); pipe(b, [d, d - (0, 0, .10), (px, y, zg - .62), (px, y, zg - 1.0), (px, y, .30), (px - (.12 if sx < 6 else -.12), y, .16)], .038, COPPER_DARK, 9, ctx.sd("dp"), grime=.45); [tube(b, [(px + .043 * math.cos(q), y + .043 * math.sin(q), z) for q in np.linspace(0, 6.283, 10, endpoint=False)], .009, IRON, 5, ctx.sd("dc"), closed=True) for z in (.75, 1.6)]; [strut(b, (px, y, z), (sx, y, z), .02, .03, IRON, ctx.sd("ds"), r=0) for z in (.75, 1.6)]
    ctx.clear_box("nave", (np.zeros(3), I3), na0 + .15, na1 - .15, .5, D - .5, .02, 3.0)
    return heavy(res(ctx, module=None, connections=[("side_S", (6., 0., 0.), (0, -1, 0)), ("side_N", (6., 16., 0.), (0, 1, 0)), ("side_W", (0., 8., 0.), (-1, 0, 0)), ("side_E", (12., 8., 0.), (1, 0, 0))], clear=ctx.clear, pivot="front-left corner of the floor (x = 0, y = 0), z = 0 = paving, street grade z = -0.15", notes="Open on all four sides, walk-through. Nave 3.0 m clear between the inner posts, aisles about 3.3 m, 3.2 m under the tie beams. No stalls included. Four main ties sit on stone-footed posts every 3.8 m; the louvred lantern is a real opening in the roof.", view=dict(az=-58, ground_z=g)))

# ---------------------------------------------------------------- complete buildings from Tool A specs
def heavy(d):
    """States the reason in the notes when a building is above the 100k guide value."""
    f = d["buf"].arrays()[1]; n = len(f) + int((f[:, 3] >= 0).sum())
    if n > 1e5: d["notes"] += f" About {round(n, -3) // 1000}k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only."
    return d

def shell(seed, spec="", notes="", view=None, module=None, pivot=None, connections=()):
    ctx, info = build(os.path.join(HERE, "specs", spec + ".json")); g = info["spec"]["ground"]; d = as_result(ctx, info, module=module, connections=list(connections) + door_points(info, info["enterable"]), notes=("Enterable. " if info["enterable"] else "Closed shell, NOT enterable. ") + notes, view=dict(dict(az=-60, ground_z=min(g.values())), **(view or {})))
    if pivot: d["pivot"] = pivot
    if spec == "narrow_rowhouse": close_ends(d["buf"], [((0, 0, 3.), np.array([0, 0, 1.]))], .02, lambda c: c[0] < .02 or c[0] > 3.98)
    return heavy(d)

import orra_core, orra_dock, dock_list
orra_dock.named(orra_core, dock_list.PARTS)          # parts that hung in the air (named one by one in dock_list.py)
B = Batch("Batch_005", "Modular town architecture", __file__)
B.add(1, "RoughLimestoneWall", "Rough limestone wall panel", CAT, rough_limestone)
B.add(2, "LimePlasterWall", "Whitewashed lime-plaster wall panel", CAT, plaster_wall)
B.add(3, "TimberFrameWall", "Weathered timber-frame wall panel", CAT, frame_wall)
B.add(4, "BrickFoundationWall", "Dark fired-brick foundation wall", CAT, brick_foundation)
B.add(5, "CurvedCorner", "Curved corner masonry module", CAT, curved_corner)
B.add(6, "ChamferedCorner", "Chamfered street corner facade", CAT, chamfered_corner)
B.add(7, "NarrowRowhouse", "Ground-floor narrow rowhouse shell", CAT, shell, spec="narrow_rowhouse", module=(4., 0., 3.), connections=[("party_left", (0, 0, 0), (-1, 0, 0)), ("party_right", (4, 0, 0), (1, 0, 0)), ("storey_above", (0, 0, 3), (0, 0, 1))], notes="Ground floor only, as the catalog row asks: one storey of a terrace, 4 x 8 m, with an open stair. The top at z = 3.0 is a board floor with levelled wall heads: wall panels for an upper floor or a 4 m roof bay stand on it. Do not stack a second copy, it has foundations and a street door. Side walls are blind party walls: rows repeat every 4 m. No roof of its own.")
B.add(8, "FishermansHouse", "Two-storey fisherman's house shell", CAT, shell, spec="fishermans_house", notes="Two floors, inner timber stair, net store with double doors on the side, hoist beam on the west gable. Attic closed.")
B.add(9, "MerchantHouse", "Three-storey merchant house shell", CAT, shell, spec="merchant_house", notes="Shop floor, two upper floors, inner stair through all levels, louvred loggia on the sun side. Attic closed; the balcony door is closed.")
B.add(10, "HillsideCottage", "Terraced hillside cottage shell", CAT, shell, spec="hillside_cottage", notes="For a slope: ground 1.15 m below the floor at the front (y = 0) and 0.75 m above it at the back (y = 5). The plinth steps with the slope and reaches 0.4 m below grade. One room plus a lean-to store that has no door to the house. Attic closed.", view=dict(slope=(0., -1.15, 5., .75)))
B.add(11, "StoneChapel", "Small stone chapel exterior", CAT, shell, spec="stone_chapel", notes="Nave with open roof trusses and a chancel behind a stone arch, no furniture. The half-sun emblem is an original motif and stands for no real faith.")
B.add(12, "CouncilHall", "Council hall exterior module", CAT, shell, spec="council_hall", notes="Only the arcade on the street side can be walked through (2.4 m deep). Windows have dark backing right behind the glass.", connections=[("arcade_front", (6., 0., 0.), (0, -1, 0)), ("arcade_end_W", (0., 1.2, 0.), (-1, 0, 0)), ("arcade_end_E", (12., 1.2, 0.), (1, 0, 0))])
B.add(13, "HarborWarehouse", "Harbor warehouse shell", CAT, shell, spec="harbor_warehouse", notes="Two floors on timber posts, stair at the back left, double doors front and back. Loft hatches and hoists are fixed.")
B.add(14, "RaisedGranary", "Sloped-roof granary shell", CAT, shell, spec="raised_granary", notes="One room on twelve staddle stones, 0.95 m above ground. The steps stop 0.38 m short of the wall on purpose (keeps rats out): check that the character step-over works, or close the gap with a plank.")
B.add(15, "PierDwelling", "Raised pier dwelling shell", CAT, shell, spec="pier_dwelling", notes="Floor 2.7 m above the sea bed or beach (piles go to z = -3.4; water line painted at z = -1.7). Deck on two sides, timber flight down to z = -2.7. Copper drip edge without downpipes.")
B.add(16, "CourtyardApartments", "Courtyard apartment wing", CAT, shell, spec="courtyard_apartments", notes="Three floors with partitions, inner stair in the west room, two timber access galleries on the yard side (+Y). Street door front, yard doors on every level.", view=dict(az=-58))
B.add(17, "ArcadeBay", "Covered passage arcade bay", CAT, arcade_bay)
B.add(18, "MasonryArchway", "Masonry archway module", CAT, archway)
B.add(19, "StairTower", "Exterior stair tower module", CAT, shell, spec="stair_tower", module=(3.5, 3.5, 3.), pivot="front corner on the building line: the blind west side x = 0 stands against a building, front face y = 0 faces -Y, z = 0 = entrance level", notes="Stone stair round a solid newel, two full turns, lookout room on top. The west side is a party side: two openings, 1.06 x 2.15 m, at z = 3.0 and z = 6.0 lead into the building next to it. Without a building there they open into the air.")
B.add(20, "MarketHall", "Public market hall shell", CAT, market_hall)
REAR = {5: -160, 6: 130, 7: 118, 8: 140, 9: 40, 10: 140, 11: 130, 12: 130, 13: 130, 14: 130, 15: 130, 16: 125, 17: 60, 19: 150}     # second view of everything that has a back
STREET = [(7, (0, 0, 0), 0), (3, (0, 0, 3), 0), (7, (4, 0, 0), 0), (3, (4, 0, 3), 0), (18, (8, 0, -.15), 0), (17, (12, 0, 0), 0), (17, (16, 0, 0), 0), (6, (20, 0, 0), 0), (1, (24, 4, 0), 90), (3, (24, 4, 3), 90)]     # asset, position, turn: only connection points are used
WALLS = [(n, (x, 0, z), 0) for x, a in ((0, 2), (4, 1)) for n, z in ((4, 0), (a, 0), (3, 3))] + [(5, (8, 0, 0), 0), (5, (8, 0, 3), 0), (4, (10, 2, 0), 90), (1, (10, 2, 0), 90), (3, (10, 2, 3), 90)]
def assembly(parts, path, **view):
    """Places copies by their connection points and renders them, to show that the ends meet."""
    objs, me = [], {}
    for n, pos, turn in parts:
        if n not in me: it = next(i for i in B.items if i["num"] == n); d = it["fn"](key_seed(f"ORRA-{n:04d}", it["desc"]), **it["kw"]); me[n] = to_mesh(f"AS_{n}", d["buf"], HERE + "/textures", d.get("clips", ()), d.get("sharp", 52.))
        o = bpy.data.objects.new(f"AS_{n}", me[n]); o.location = pos; o.rotation_euler = (0, 0, math.radians(turn)); bpy.context.scene.collection.objects.link(o); objs.append(o)
    arch_preview(objs, path, **view); [bpy.data.objects.remove(o) for o in objs]

if __name__ == "__main__":
    core.setup_render.__defaults__ = (960, 600, 40, 2); views = {}; fp = core.frame_preview
    def keep(objs, path, **k): views[objs[0].name] = k; fp(objs, path, **k)
    core.frame_preview = keep; objs = B.run()
    if B.a.previews:
        for it in B.items:
            if it["num"] in REAR and it.get("name") in objs: arch_preview([objs[it["name"]]], f"{B.out}/previews/{it['name']}_rear.png", **{**views[it["name"]], "az": REAR[it["num"]], "exposure": .75})
        if not B.a.only: assembly(STREET, f"{B.out}/previews/_assembly_street.png", az=-58, ground_z=-.15); assembly(WALLS, f"{B.out}/previews/_assembly_walls.png", az=-48, ground_z=-.4)
