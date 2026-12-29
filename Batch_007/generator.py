#!/usr/bin/env python3
"""Batch_007 - Trees, woody vegetation and ground cover (ORRA-0161 to ORRA-0200).

    python generator.py [--only 161,185] [--skip-textures] [--previews]        needs: pip install bpy==5.2.6 numpy
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from orra_flora import *
import orra_flora as FL

TREE, COVER = "Trees and woody vegetation", "Understory and ground cover"
NANITE = "Nanite on with Preserve Area for the foliage slot; no manual LODs. Far field (over about 150 m): impostor or HLOD"
SMALL = "Nanite on with Preserve Area, placed as instances (PCG / foliage tool); cull distance 60 to 90 m"
PIV = "centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground"
def res(b, **k): v = dict(k.pop("view", {})); v.setdefault("ground_z", 0. if v.get("ground", True) else None); return dict(buf=b, pivot=k.pop("pivot", PIV), sharp=k.pop("sharp", 60.), view=v, **k)

def path(seed, pts, wob=.04, n=None):
    """Smooth line through pts, sampled densely, with a little irregularity."""
    p = np.asarray(pts, float); q = crom(p, 6); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; m = n or max(4, int(s[-1] / .22)); t = np.linspace(0, s[-1], m); q = np.stack([np.interp(t, s, q[:, k]) for k in range(3)], 1); w = np.sin(np.pi * np.linspace(0, 1, m))[:, None]
    return q + w * np.stack([noise3(q * .9 + seed % 91 + 7 * k, k) for k in range(3)], 1) * wob

def pick(P, par, r, seed, n, rmax, crown, minz=-9., power=1.0):
    """n leafing places on thin wood, more of them near the outside of the crown."""
    g = np.random.default_rng(seed); c, R = crown; q = np.linalg.norm((P - c) / np.asarray(R), axis=1); i = np.nonzero((r < rmax) & (par >= 0) & (P[:, 2] > minz))[0]; w = np.clip(q[i], .15, 1.3) ** power; i = g.choice(i, n, p=w / w.sum()); f = g.random(n)[:, None]; p = P[i] * f + P[par[i]] * (1 - f); t = nrm(P[i] - P[par[i]]); return p, t, i, np.clip(1.05 - q[i], .02, .75), g

def crown_tree(seed, root, R0, env, box, natt, D, crown, leaf, nsprig, nleaf, L, W, cells, bark=BARK_OAK, bias=(0, 0, .06), e=2.35, di=2.6, dk=.42, tipr=.0045, rleaf=.02, wig=.05, gap=0., moss=.45, roots=6, flare=.65, spr=.26, inertia=.35, jitter=.14, hang=0., droop=.14, outw=.55, probs=None, rough=.07, relax_it=3, minr=0., light=.25, spread=.85, wet=0., stem=.0045, lobes=5, reach=2.7):
    """Grown broadleaf tree: colonised skeleton, pipe-model thickness, leafy sprigs on all thin wood."""
    b = FBuf(); A = cloud(seed, natt, env, *box, gap=gap); P, par = grow(seed + 1, A, root, D, di, dk, bias, inertia, jitter); r = radii(par, tipr, R0, e); k = len(root); r[:k] = np.maximum(r[:k], np.interp(np.arange(k), [0, k - 1], [R0, R0 * .55]) if k > 4 else 0); P = relax(P, par, relax_it, k // 2)
    w = np.clip((P[:, 2] - .5) / 1.5, 0, 1)[:, None]; P = P + w * wig * np.stack([noise3(P * 1.3 + 11 * j, seed % 997 + j) for j in range(3)], 1)
    st, sw, ph = wood(b, P, par, r, bark, seed + 2, moss, root_flare(flare, .34 * (R0 / .3) ** .5, lobes, seed % 7, -float(root[0][2])), rough=rough, min_r=minr, wet=wet)
    if roots: surface_roots(b, R0, seed + 3, roots, R0 * reach, bark, moss)
    p, t, i, sh, g = pick(P, par, r, seed + 4, nsprig, rleaf, crown); out = nrm((p - crown[0]) / np.asarray(crown[1]) ** 2); d = nrm(t * .55 + out * outw + g.normal(0, .42, (nsprig, 3)) + UP * .12)
    sprigs(b, p, d, nleaf, spr, L, W, cells, seed + 5, crown, leaf, sh, np.clip(sw[i] + .05, 0, .78), ph[i], light=light, droop=droop, hang=hang, probs=probs, spread=spread, stem=stem); H = [h for q in st[:14] for h in hulls(P, r, q, max(.07, R0 * .30), 1.2)]
    return b, H, P, par, r, st

TV = dict(az=-128, fill=.76)
# =====================================================================================
# TREES
# =====================================================================================
def coastal_oak(seed):
    root = path(seed, [(0, 0, -.3), (.05, .03, .5), (.42, .10, 1.2), (1.05, .16, 1.75)], .05); c, R = np.array([2.3, .25, 2.7]), np.array([3.1, 2.1, 1.75])
    def env(p): q = (p - c) / R; line = 1.55 + .62 * np.clip(p[:, 0] + .9, 0, 9) ** .82; return np.where((p[:, 2] < line + .25 * noise3(p * .9, 5)) & (p[:, 2] > 1.25 + .10 * p[:, 0]), 1 - np.linalg.norm(q, axis=1), -1.)
    b, H, *_ = crown_tree(seed, root, .235, env, (c - R, c + R), 2300, .15, (c - [.3, 0, .6], R), LEAF2, 2300, 13, .110, .068, ("oak_a", "oak_b"), bias=(.16, 0, .03), di=1.5, dk=.27, wig=.09, gap=.72, moss=.5, spr=.22, probs=(.6, .4))
    return res(b, hulls=H, view=dict(TV, az=-100), notes="Sheared by the sea wind: it blows along +X, so turn the low side (-X) to the water. Crown 5.5 m long, starts 1.3 m above ground.")

def broad_oak(seed):
    root = path(seed, [(0, 0, -.35), (.02, 0, 1.2), (.06, .05, 2.6), (.02, .10, 3.4)], .05); c, R = np.array([.25, 0, 6.5]), np.array([6.1, 5.8, 4.3])
    b, H, *_ = crown_tree(seed, root, .50, ellipsoid(c, R, 2.7, .28), (c - R, c + R), 2700, .29, (c - [0, 0, 1.2], R), LEAF2, 3500, 15, .175, .118, ("oak_a", "oak_b", "dead_tan"), bias=(.02, 0, -.02), di=3.6, dk=.52, wig=.14, gap=.66, moss=.6, roots=8, spr=.46, rleaf=.028, probs=(.62, .35, .03), tipr=.006, reach=2.6)
    return res(b, hulls=H, view=dict(TV), notes="Landmark tree: crown about 12 m wide, 11 m high, first limbs at 2.6 m. Give it a square or a crossroads of its own.")

def oak_sapling(seed):
    root = path(seed, [(0, 0, -.2), (.02, .01, .6), (-.02, .03, 1.25), (.03, 0, 1.75)], .03, 14); c, R = np.array([.03, 0, 1.62]), np.array([.62, .58, .92])
    b, H, *_ = crown_tree(seed, root, .024, ellipsoid(c, R, .75), (c - R, c + R), 260, .075, (c, R), LEAF_OAK, 120, 6, .125, .078, ("oak_a", "oak_b"), bias=(0, 0, .22), di=.75, dk=.13, tipr=.0026, wig=.02, moss=.1, roots=0, flare=.5, spr=.13, rleaf=.02, rough=0, droop=.2, stem=.0022)
    return res(b, hulls=[], view=dict(az=-128, fill=.98), close=dict(at=(0, 0, 1.6), dist=1.5), notes="2.5 m high, leaves have real lobed outlines. No collision: too thin to stop a player.")

def salt_pine(seed):
    root = path(seed, [(0, 0, -.3), (-.10, .10, .6), (.28, .32, 1.5), (.72, -.05, 2.4), (.55, -.42, 3.2), (.95, -.25, 4.0)], .06); pads = [((1.5, -.3, 5.2), (1.75, 1.6, .50)), ((-.45, -1.1, 4.3), (1.25, 1.1, .38)), ((2.5, .75, 4.1), (1.15, 1.05, .34)), ((.1, .9, 5.0), (1.2, 1.1, .36)), ((2.1, -1.6, 4.55), (1.0, .9, .32))]; b = FBuf(); A = np.concatenate([cloud(seed + k, int(230 * R[0] * R[1]), ellipsoid(c, R), np.subtract(c, R), np.add(c, R)) for k, (c, R) in enumerate(pads)])
    P, par = grow(seed + 9, A, root, .16, 3.2, .24, (.02, 0, .05), .32, .16); r = radii(par, .006, .215, 2.5); k = len(root); r[:k] = np.maximum(r[:k], np.linspace(.215, .13, k)); P = relax(P, par, 3, 5); P = P + np.clip(P[:, 2:] / 3, 0, 1) * .10 * np.stack([noise3(P * 1.6 + 11 * j, 77 + j) for j in range(3)], 1); st, sw, ph = wood(b, P, par, r, BARK_PINE, seed + 2, .25, root_flare(.55, .3, 4, 1., .3), rough=.10); surface_roots(b, .215, seed + 3, 6, .75, BARK_PINE, .2)
    c0 = np.array([c for c, _ in pads]); g = np.random.default_rng(seed + 4); tip = np.nonzero((r < .019) & (P[:, 2] > 2.6))[0]; i = g.choice(tip, 2300, replace=len(tip) < 2300); own = np.linalg.norm((P[i][:, None] - c0[None]) / [1, 1, .5], axis=2).argmin(1); t = nrm(P[i] - P[par[i]]); d = nrm(t * .5 + UP * .75 + g.normal(0, .30, (len(i), 3))); rel = P[i] - c0[own]; sh = np.clip(.45 - rel[:, 2] * 1.1, .02, .7); needles(b, P[i] + g.normal(0, .03, (len(i), 3)), d, 24, .165, .0125, "needle_pine", seed + 5, spread=1., crown=(c0[own] - [0, 0, .7], (1.6, 1.6, .9)), shade=sh, sway=np.clip(sw[i], 0, .8), phase=ph[i])
    return res(b, hulls=[h for q in st[:8] for h in hulls(P, r, q, .075, .9)], view=dict(TV), notes="Twisted trunk, needles in flat pads at 4 to 5.5 m. Stands salt spray: first row behind the shore.")

def spruce(seed):
    b = FBuf(); g = np.random.default_rng(seed); H = 11.6; trunk = path(seed, [(0, 0, -.3), (.03, 0, 3), (.05, .06, 7), (.02, .03, H)], .05, 40); R0 = .20; tr = np.interp(trunk[:, 2], [-.3, 0, H], [R0, R0, .008]) ** 1.0; limb(b, trunk, tr, BARK_PINE, seed, root_flare(.6, .28, 5, 2, .3), moss=.45, sway=(0, .6), rough=.05); surface_roots(b, R0, seed + 1, 6, .55, BARK_PINE, .4); zc = .75; pos, dr, ln, sh, sw, ph = [], [], [], [], [], []; k = 0
    while zc < H - .25:
        f = (zc - .75) / (H - .75); L0 = 1.55 * (1 - f) ** .82 * (.62 + .38 * sstep(0, .10, f)) + .10; m = 6 if f < .75 else 5; a0 = k * 1.13
        for q in range(m):
            a = a0 + q * 6.283 / m + g.normal(0, .13); L = L0 * g.uniform(.74, 1.12) * (1.10 if math.cos(a) > .3 else .95); z = zc + g.uniform(-.09, .09); c = np.array([np.interp(z, trunk[:, 2], trunk[:, 0]), np.interp(z, trunk[:, 2], trunk[:, 1]), z]); s = np.linspace(0, 1, 7); h = np.array([math.cos(a), math.sin(a), 0]); dz = (.18 - .62 * (1 - f) ** .6) * s + .34 * (1 - f) ** .6 * s ** 2.6; p = c + h * (s * L)[:, None] + UP * (dz * L)[:, None]; rb = .0085 + .013 * L * (1 - .3 * f); pf = g.random(); limb(b, p, np.linspace(rb, .004, 7), BARK_PINE, key_seed(seed, k, q), sway=(.05, .45), phase=pf, k_sp=9, sp=(.12, .5)); side = np.array([-h[1], h[0], 0]); nt = max(4, int(L / .070))
            for u in range(nt):
                x = (u + .7) / nt; c2 = np.array([np.interp(x, s, p[:, j]) for j in range(3)]); sg = 1 if u % 2 else -1; tw = .40 * L0 ** .5 * (1 - x) ** .7 + .10; pos.append(c2); dr.append(h * (.62 + .5 * x) + side * sg * (.85 - .5 * x) + UP * g.uniform(-.34, .02)); ln.append(tw * g.uniform(.75, 1.1)); sh.append(.62 * (1 - x) + .04); sw.append(.25 + .35 * x); ph.append(pf)
            pos.append(p[-2]); dr.append(p[-1] - p[-2] + UP * .05); ln.append(.24); sh.append(.04); sw.append(.6); ph.append(pf)
        zc += .30 * (1 - .35 * f); k += 1
    pos.append(trunk[-1] - UP * .3); dr.append(UP); ln.append(.42); sh.append(.02); sw.append(.7); ph.append(.5); pos, dr, ln = np.array(pos), nrm(np.array(dr)), np.array(ln); spikes(b, pos, pos + dr * ln[:, None], .0045, CELL["twig"], .4, np.array(sw), np.array(ph), seed + 5)
    needles(b, pos, dr, 32, .088, .0165, "needle_spruce", seed + 6, along=ln, spread=.9, crown=((0, 0, H * .38), (1.5, 1.5, 7.)), shade=np.array(sh), sway=np.array(sw), phase=np.array(ph), lift=.12); q = np.arange(len(trunk))
    return res(b, hulls=hulls(trunk, tr, q, .06, 2.2), view=dict(TV, fill=.95), notes=f"Slim, 11.8 m high, crown 3.2 m wide with branches down to 0.6 m. {len(pos)} needle twigs.")

def orchard(seed):
    root = path(seed, [(0, 0, -.25), (.03, .02, .5), (.0, .05, 1.05)], .03); c, R = np.array([.05, 0, 2.55]), np.array([2.0, 1.95, 1.55]); vase = lambda p: np.where(np.hypot(p[:, 0], p[:, 1]) > .55 * np.clip(p[:, 2] - 1.6, 0, 1), ellipsoid(c, R, 1.35)(p), -1)
    b, H, P, par, r, st = crown_tree(seed, root, .135, vase, (c - R, c + R), 1100, .13, (c - [0, 0, .5], R), LEAF2, 1500, 13, .096, .058, ("orchard",), bias=(0, 0, .12), di=1.7, dk=.25, wig=.06, gap=.7, moss=.55, roots=5, flare=.5, spr=.20, lobes=4); g = np.random.default_rng(seed + 8); i = g.choice(np.nonzero((r < .012) & (P[:, 2] > 1.4) & (P[:, 2] < 3.3) & (np.linalg.norm((P - c) / R, axis=1) > .62))[0], 92, replace=False); q = P[i] - UP * g.uniform(.05, .10, len(i))[:, None]; spikes(b, P[i], q, .0022, CELL["stalk_green"], .2, .7, .5, seed)
    for k, p in enumerate(q): ball(b, p - UP * .03, g.uniform(.030, .040), "fruit_gold" if k % 3 else "fruit_red", key_seed(seed, "f", k), 2, .94, .22)
    return res(b, hulls=H, view=dict(TV, fill=.7), close=dict(at=(-.9, -1.2, 2.2), dist=1.3), notes="Open vase form of a pruned orchard tree, 4 m high, picking height from 1.3 m, 92 fruits. Plant on a 4.5 m grid.")

def pollard(seed):
    b = FBuf(); g = np.random.default_rng(seed); T = path(seed, [(0, 0, -.3), (.02, .02, 1.1), (-.02, .04, 2.3), (0, .02, 2.75)], .03); limb(b, T, np.linspace(.185, .165, len(T)), BARK_OAK, seed, root_flare(.45, .22, 5, 1, .3), moss=.45, rough=.09); surface_roots(b, .185, seed + 1, 5, .36, BARK_OAK, .4); H = hulls(T, np.full(len(T), .18), np.arange(len(T)), .05, 1.6); pos, d, ph, sh = [], [], [], []; cr = np.array([0, 0, 3.6]), np.array([1.7, 1.7, 1.5])
    for k in range(6):
        a = k * 6.283 / 6 + g.normal(0, .14); L = g.uniform(.72, 1.05) if k else .3; h = np.array([math.cos(a), math.sin(a), 0]) if k else np.array([.1, .05, 0]); up = g.uniform(.55, .85); p = np.array([T[-1] - UP * .25, T[-1] + h * L * .35 + UP * .10, T[-1] + h * L * .75 + UP * up * .45, T[-1] + h * L + UP * up * (1 if k else 1.0)]); limb(b, p, [.125, .10, .088, .10], BARK_OAK, key_seed(seed, k), moss=.4, rough=.14, k_sp=1.4, tip="open"); blob(b, p[-1], (.17, .16, .135), BARK_OAK, key_seed(seed, "k", k), 3, .34, 2.2, moss=.35, grime=.5); pf = g.random()
        for q in range(19):
            v = nrm(g.normal(size=3) * [1, 1, .5] + UP * .95 + h * .35); s = g.uniform(.75, 1.35); p0 = p[-1] + v * .10; t = np.linspace(0, 1, 5); pp = p0 + v * (t * s)[:, None] + (UP * .16 + h * .05) * (t ** 2 * s)[:, None]; limb(b, pp, np.linspace(.013, .004, 5), BARK_OAK, key_seed(seed, k, q), moss=0, sway=(.1, .6), phase=pf, k_sp=12, sp=(.2, .4)); m = int(s / .115)
            for u in range(m): x = (u + 1.2) / (m + .6); pos.append(np.array([np.interp(x, t, pp[:, j]) for j in range(3)])); d.append(nrm(v * .5 + g.normal(0, .55, 3))); ph.append(pf); sh.append(.55 * (1 - x))
    sprigs(b, np.array(pos), np.array(d), 11, .16, .125, .090, ("orchard", "shrub"), seed + 4, cr, LEAF2, np.array(sh), .6, np.array(ph), droop=.2)
    return res(b, hulls=H, view=dict(TV, fill=.92), notes="Street tree cut back to six knuckles every few years. Clear stem 2.6 m: carts and people pass under it. Crown 4.2 m wide, 5.2 m high, trunk needs a 0.8 m tree pit.")

def low_spreader(seed):
    root = path(seed, [(0, 0, -.3), (.05, .05, .6), (.18, -.05, 1.25)], .05); c, R = np.array([.3, 0, 2.75]), np.array([4.7, 4.2, 1.35])
    b, H, *_ = crown_tree(seed, root, .30, ellipsoid(c, R, 1.75, .15), (c - R, c + R), 2700, .19, (c - [0, 0, 1.6], (4.7, 4.2, 2.4)), LEAF2, 2700, 14, .130, .086, ("shrub", "orchard"), bias=(0, 0, -.05), di=2.8, dk=.36, wig=.16, gap=.72, moss=.55, roots=7, spr=.26, inertia=.45, rleaf=.02, light=.35, reach=2.4, )
    return res(b, hulls=H, view=dict(TV, fill=.7), notes="Wide flat crown, 9 m across and only 4.4 m high, long near-horizontal limbs from 1.3 m. Good over a bench or a low wall.")

def jag(seed, n, amp, sharp=1.5):
    """Broken-end factor over the angle."""
    r = np.random.default_rng(seed); a, f = r.uniform(0, 6.28, n), r.integers(2, 9, n); return lambda th: amp * np.abs(sum(np.sin(th * q + p) for q, p in zip(f, a)) / n ** .5) ** sharp

def splinters(b, c, R, up, seed, n=16, L=(.12, .55)):
    """Torn wood fibres on a broken end."""
    r = np.random.default_rng(seed); up = nrm(np.asarray(up, float)); x = nrm(np.cross(up, [.3, 1, .2])); y = np.cross(up, x)
    for k in range(n): a = k * 6.283 / n + r.normal(0, .12); q = R * r.uniform(.62, .96); p = c + (x * math.cos(a) + y * math.sin(a)) * q; l = r.uniform(*L) * (.35 + .65 * (math.cos(a - 1.) * .5 + .5)); limb(b, [p - up * .15, p + up * l * .45, p + up * l + (x * math.cos(a) + y * math.sin(a)) * r.uniform(-.05, .05)], [R * .24, R * .15, .004], TIMBER, key_seed(seed, k), seg=4, rough=.1, grime=.5)

def bark_shell(b, P, R, seed, cover, mat=BARK_OAK, moss=.5, off=.022):
    """Remaining bark: a second skin that dives under the wood where it has fallen off."""
    o = seed % 83
    def m(s, th): return noise3(np.stack([np.cos(th).ravel() * 1.3, np.sin(th).ravel() * 1.3, s.ravel() * .85 + o], 1), 21).reshape(s.shape) + .35 * noise3(np.stack([np.cos(th).ravel() * 4, np.sin(th).ravel() * 4, s.ravel() * 3 + o], 1), 22).reshape(s.shape) + cover(s)
    rm = float(np.max(R)); limb(b, P, R, mat, seed, shape=lambda s, th: 1 + (off / rm) * (3.2 * sstep(-.10, .12, m(s, th)) - 1.7), mask=lambda s, th, p: m(s, th) + .16, moss=moss, k_sp=.55, seg=30, rough=.05, tip="open")

def snag(seed):
    b = FBuf(); g = np.random.default_rng(seed); T = path(seed, [(0, 0, -.3), (.06, 0, 1.6), (.02, .14, 3.6), (.22, .20, 5.6), (.20, .30, 6.5)], .05); s = np.linspace(0, 1, len(T)); R = np.interp(s, [0, .06, .5, 1], [.40, .36, .27, .19]); limb(b, T, R, TIMBER, seed, root_flare(.55, .4, 6, 2, .3), rough=.10, k_sp=1.1, tip="dead_brown", moss=.12, grime=.45); bark_shell(b, T, R, seed + 1, lambda q: .42 - .16 * q); surface_roots(b, .38, seed + 2, 7, 1.0, TIMBER, .5); splinters(b, T[-1], R[-1], T[-1] - T[-2], seed + 3, 15, (.15, .85))
    for k, (z, a, L, ro) in enumerate(((2.6, .5, .55, .085), (3.3, 2.9, 1.9, .095), (4.0, 4.6, 1.2, .08), (4.7, 1.3, 2.2, .085), (5.2, 3.6, .45, .07), (5.7, 5.6, 1.5, .065), (6.1, 2.2, .9, .05))):
        c = np.array([np.interp(z, T[:, 2], T[:, j]) for j in range(3)]); h = np.array([math.cos(a), math.sin(a), 0]); p = path(key_seed(seed, k), [c, c + h * L * .4 + UP * .22 * L, c + h * L * .75 + UP * .22 * L, c + h * L + UP * .42 * L], .12, 9); rr = np.linspace(ro, ro * (.62 if L < 1 else .3), 9); limb(b, p, rr, TIMBER, key_seed(seed, "b", k), rough=.10, tip="dead_brown", sway=(0, .1)); splinters(b, p[-1], rr[-1], p[-1] - p[-2], key_seed(seed, "s", k), 5, (.05, .22))
        for q in range(4 if L > 1 else 0): x = g.integers(3, 8); v = nrm(g.normal(size=3) + UP * .6 + h * .4); l = g.uniform(.25, .75); limb(b, [p[x], p[x] + v * l * .5, p[x] + v * l + UP * .08], [rr[x] * .5, rr[x] * .3, .004], TIMBER, key_seed(seed, k, q), rough=.05, sway=(.05, .25))
    for k, (z, a) in enumerate(((1.5, 3.4), (1.75, 3.1), (2.15, 3.5))): c = np.array([np.interp(z, T[:, 2], T[:, j]) for j in range(3)]); o = np.array([math.cos(a), math.sin(a), 0]); bracket(b, c + o * .37, o, .13 + .02 * k, .035, key_seed(seed, "br", k))
    return res(b, hulls=hulls(T, R, np.arange(len(T)), .05, 1.6), view=dict(TV), close=dict(at=(0, -.3, 1.6), dist=2.2, pitch=8), notes="Dead for many years: silver wood, last bark on the lower half, 7 m high with a broken top, three shelf fungi. No leaves, no wind needed.")

def willow(seed):
    root = path(seed, [(0, 0, -.35), (.25, 0, .7), (.95, .06, 1.7), (1.75, 0, 2.5)], .05); c, R = np.array([2.5, 0, 4.6]), np.array([2.7, 2.6, 1.9]); b = FBuf(); A = cloud(seed, 900, ellipsoid(c, R, 3., .2), c - R, c + R, .7); P, par = grow(seed + 1, A, root, .20, 2.8, .42, (0, 0, .12), .35, .15); r = radii(par, .006, .31, 2.5); k = len(root); r[:k] = np.maximum(r[:k], np.linspace(.31, .20, k)); P = relax(P, par, 3, 6); st, sw, ph = wood(b, P, par, r, BARK_OAK, seed + 2, .6, root_flare(.6, .35, 5, 1, .35), rough=.10); surface_roots(b, .31, seed + 3, 7, .95, BARK_OAK, .6); g = np.random.default_rng(seed + 4); q = np.linalg.norm((P - c) / R, axis=1); i = g.choice(np.nonzero((r < .016) & (q > .55) & (P[:, 2] > 3.4))[0], 330)
    pos, d, sh, w, pf = [], [], [], [], []; o = nrm((P[i] - c) * [1, 1, .4])
    for j, n in enumerate(i):
        L = min(g.uniform(1.3, 2.7), P[n, 2] - g.uniform(.45, 1.3)); t = np.linspace(0, 1, 7); reach = g.uniform(.22, .55); s_ = g.normal(0, .10, 3); p = P[n] + o[j] * (reach * (1 - np.exp(-t * 3.2)))[:, None] + UP * (.16 * np.sin(np.clip(t * 5, 0, np.pi)) - L * t ** 1.25)[:, None] + s_ * (t ** 2)[:, None] * L; f = g.random(); limb(b, p, np.linspace(.0065, .0022, 7), ATLAS, key_seed(seed, j), seg=3, sway=(.45, .95), phase=f, k_sp=60, sp=(.25, .45), cell=CELL["stalk_green"]); m = int(L / .048); x = (np.arange(m) + .8) / (m + .2); pp = np.stack([np.interp(x, t, p[:, a]) for a in range(3)], 1); tt = nrm(np.gradient(pp, axis=0) if m > 1 else -UP[None]); a = np.arange(m) * GOLD + f * 6; rad = np.stack([np.cos(a), np.sin(a), 0 * a], 1); pos.append(pp); d.append(nrm(tt * .85 + rad * .55)); sh.append(np.clip(.40 - .4 * x, 0, 1)); w.append(.45 + .33 * x); pf.append(np.full(m, f))
    pos, d = np.concatenate(pos), np.concatenate(d); n = len(pos); rn = g.uniform(.75, 1.2, n); leaves(b, pos, d, nrm((pos - c) * [1, 1, .3] + UP * .7 + g.normal(0, .4, (n, 3))), .125 * rn, .021 * rn, g.choice([CELL["willow"], CELL["birch"]], n, p=[.85, .15]), LEAF2, .10, nrm((pos - c) * [1, 1, .4]), .6, np.concatenate(sh), np.concatenate(w), np.concatenate(pf), g.random(n))
    p, t, i2, sh2, g2 = pick(P, par, r, seed + 6, 520, .02, (c, R)); sprigs(b, p, nrm(t + g2.normal(0, .4, p.shape)), 15, .34, .115, .021, ("willow",), seed + 7, (c, R), LEAF2, sh2, .55, ph[i2], hang=.9)
    return res(b, hulls=[h for q in st[:6] for h in hulls(P, r, q, .10, 1.1)], view=dict(TV, az=-105), notes="Leans 1.8 m towards +X: put the trunk on the bank and let +X hang over the water. Curtain ends 0.5 to 1.3 m above ground level.")

def multi_stem(b, seed, n, spread, H, r0, bark, lean=.35, wig=.05):
    """Stems from one stool. Returns nodes, parents and radii of all stems as one forest."""
    g = np.random.default_rng(seed); out = []
    for k in range(n): a = k * 6.283 / n + g.normal(0, .3); h = np.array([math.cos(a), math.sin(a), 0]); L = H * g.uniform(.72, 1.05); s = spread * g.uniform(.5, 1.1); out.append((path(key_seed(seed, k), [h * .06 - UP * .12, h * (.08 + s * .22) + UP * L * .35, h * (.08 + s * .55) + UP * L * .7, h * (.08 + s) + UP * L], wig, 14), r0 * g.uniform(.7, 1.1), h, g.random()))
    return out

def shrub_from(seed, stems, bark, crown, leafargs, twigs=9, tl=(.25, .6), nsp=5, moss=.3, sspr=.14, upb=.5):
    b = FBuf(); g = np.random.default_rng(seed); pos, d, sh, ph = [], [], [], []
    for k, (p, r0, h, f) in enumerate(stems):
        limb(b, p, np.linspace(r0, .005, len(p)), bark, key_seed(seed, "s", k), moss=moss, sway=(0, .5), phase=f, rough=.05, k_sp=4)
        for q in range(twigs):
            x = g.uniform(.28, 1.); c = np.array([np.interp(x, np.linspace(0, 1, len(p)), p[:, j]) for j in range(3)]); v = nrm(g.normal(size=3) * [1, 1, .4] + UP * upb + h * .5); L = g.uniform(*tl) * (1.15 - .4 * x); e = c + v * L + UP * .10 * L; limb(b, [c, c + v * L * .5, e], [max(.004, r0 * (1.05 - x) * .5), .0045, .0022], bark, key_seed(seed, k, q), sway=(.2 * x, .6), phase=f, k_sp=20, sp=(.12, .3))
            for u in range(nsp): y = (u + .8) / nsp; w = c + (e - c) * y; pos.append(w); d.append(nrm(v * .6 + g.normal(0, .55, 3))); sh.append(np.clip(1.0 - np.linalg.norm((w - crown[0]) / crown[1]), .03, .7)); ph.append(f)
    L, W, cells, tpl, nl = leafargs; sprigs(b, np.array(pos), np.array(d), nl, sspr, L, W, cells, seed + 3, crown, tpl, np.array(sh), .6, np.array(ph)); return b

def wetland_shrub(seed):
    c, R = np.array([0, 0, 1.05]), np.array([1.25, 1.2, 1.15]); b = shrub_from(seed, multi_stem(None, seed, 11, .85, 1.85, .022, BARK_PALE), BARK_PALE, (c, R), (.084, .036, ("shrub", "willow"), LEAF2, 11), 9, (.22, .55), 5, .4, .15); g = np.random.default_rng(seed + 5)
    for k in range(5): blob(b, (g.uniform(-.25, .25), g.uniform(-.25, .25), -.02), (.16, .15, .07), MOSS, key_seed(seed, "m", k), 2, .3, 2)
    return res(b, view=dict(az=-128, fill=.7), pivot="centre of the root stool at ground level", notes="Eleven stems from one mossy stool, 2.1 m high. Sits at the waterline: sink it up to 0.1 m. No collision, players push through.")

def dwarf_conifer(seed):
    b = FBuf(); g = np.random.default_rng(seed); c, R = np.array([.12, 0, .42]), np.array([1.15, 1.0, .72]); pos, d, sh, ph = [], [], [], []
    for k in range(13):
        a = k * GOLD + g.normal(0, .2); h = np.array([math.cos(a), math.sin(a), 0]); L = g.uniform(.65, 1.15) * (1.12 if math.cos(a) > 0 else .85); hi = g.uniform(.25, .95) if k < 9 else g.uniform(.9, 1.15); p = path(key_seed(seed, k), [-UP * .1, h * L * .28 + UP * .13 * hi, h * L * .68 * (1.4 - hi * .5) + UP * .42 * hi, h * L * (1.35 - hi * .6) + UP * (.98 * hi)], .07, 12); f = g.random(); limb(b, p, np.linspace(.042, .006, 12), BARK_PINE, key_seed(seed, "l", k), moss=.4, sway=(0, .35), phase=f, rough=.12)
        for u in range(30):
            x = g.uniform(.25, 1.) ** .8; q = np.array([np.interp(x, np.linspace(0, 1, 12), p[:, j]) for j in range(3)]); v = nrm(g.normal(size=3) * [1, 1, .5] + UP * .75 + h * .35); l = g.uniform(.10, .26) * (1.2 - .5 * x); limb(b, [q, q + v * l * .6, q + v * l + UP * .03], [.006, .004, .002], BARK_PINE, key_seed(seed, k, u), seg=3, sway=(.2, .5), phase=f, k_sp=40, sp=(.08, .2))
            for y in (.45, .8, 1.): w = q + v * l * y; pos.append(w); d.append(nrm(v * .8 + UP * .25 + g.normal(0, .3, 3))); sh.append(np.clip(.95 - np.linalg.norm((w - c) / R), .02, .75)); ph.append(f)
    needles(b, np.array(pos), np.array(d), 17, .042, .0072, "needle_dwarf", seed + 2, along=.055, spread=1., crown=(c, R), shade=np.array(sh), sway=.5, phase=np.array(ph))
    return res(b, view=dict(az=-128, fill=.75), close=dict(at=(0, 0, .8), dist=1.6), pivot="centre of the root stool at ground level", notes="Creeping hillside form, 1.25 m high and 1.9 m wide, blue-green. Works on slopes up to 30 degrees: the first 0.1 m of stem is below ground.")

def leader_tree(seed, H, R0, trunk, env, box, natt, D, crown, leaf, nsprig, nleaf, L, W, cells, bark, **k):
    return crown_tree(seed, trunk, R0, env, box, natt, D, crown, leaf, nsprig, nleaf, L, W, cells, bark=bark, **k)

def pale_shade(seed):
    H = 8.2; T = path(seed, [(0, 0, -.3), (.05, .02, 2), (-.04, .10, 4.6), (.05, .05, 7.6)], .06, 34); lay = [(2.9, 1.75), (3.9, 2.05), (4.9, 1.9), (5.9, 1.6), (6.9, 1.15), (7.8, .6)]
    def env(p): rr = np.hypot(p[:, 0] + .05, p[:, 1]); return np.max([np.where(np.abs(p[:, 2] - z - .12 * rr) < .17, R - rr, -1) for z, R in lay], 0)
    c, R = np.array([0, 0, 5.2]), np.array([2.2, 2.2, 3.4]); b, H_, *_ = leader_tree(seed, H, .155, T, env, ((-2.2, -2.2, 2.4), (2.2, 2.2, 8.3)), 1700, .17, (c, R), LEAF8, 1050, 6, .118, .084, ("pale",), BARK_PALE, bias=(0, 0, -.03), di=1.1, dk=.27, e=2.2, wig=.05, moss=.5, roots=5, flare=.5, spr=.20, rleaf=.017, inertia=.5, droop=.18, rough=.03, outw=.8, light=.05)
    return res(b, hulls=H_, view=dict(TV, fill=.84), notes="Shade tree of the dark side of hills: leaves lie flat in six layers with clear air between them. Pale bark reads well in cool shadow. 8.2 m high.")

def sunward(seed):
    root = path(seed, [(0, 0, -.3), (.03, 0, 1.2), (.22, .02, 2.4), (.62, .04, 3.3)], .05); c, R = np.array([1.75, 0, 4.7]), np.array([3.4, 2.6, 2.3]); env = lambda p: np.where(p[:, 0] > -.9 + .18 * (p[:, 2] - 3), ellipsoid(c, R, 2.5, .2)(p), -1)
    b, H, P, par, r, st = crown_tree(seed, root, .25, env, (c - R, c + R), 2200, .19, (c - [.9, 0, .4], R), LEAF2, 2500, 14, .130, .084, ("orchard", "oak_b"), bias=(.17, -.05, .03), di=2.6, dk=.36, wig=.09, gap=.7, moss=.8, roots=6, spr=.26, light=.55, probs=(.65, .35))
    for k, (z, L) in enumerate(((2.3, .5), (2.9, .8), (3.5, .6))): q = np.array([np.interp(z, root[:, 2], root[:, j]) for j in range(3)]); limb(b, [q, q + (-L * .5, .1, .06), q + (-L, .05 + .1 * k, .02)], [.035, .024, .01], BARK_OAK, key_seed(seed, "d", k), moss=.9, tip="dead_brown", rough=.1)
    return res(b, hulls=H, view=dict(TV, az=-98, fill=.84), notes="Turn local +X to the fixed sun. The crown grew only on that side; the dark side keeps three dead mossy stubs. 7 m high, reaches 5 m sunward.")

def fruit_branch(seed):
    b = FBuf(); g = np.random.default_rng(seed); M = path(seed, [(0, 0, 0), (.35, .02, .08), (.8, -.03, .10), (1.35, .02, -.04)], .05, 16); limb(b, M, np.linspace(.021, .005, 16), BARK_OAK, seed, moss=.35, rough=.12, base_cap=True, sway=(0, .35)); pos, d = [], []; n = 0
    for k in range(13):
        x = .16 + .8 * k / 12; c = np.array([np.interp(x, np.linspace(0, 1, 16), M[:, j]) for j in range(3)]); sg = 1 if k % 2 else -1; v = nrm(np.array([.55, sg * .8, g.uniform(-.1, .5)])); L = g.uniform(.16, .36) * (1.15 - .4 * x); e = c + v * L; limb(b, [c, c + v * L * .5 + UP * .02, e], [.007, .005, .0025], BARK_OAK, key_seed(seed, k), k_sp=10, sp=(.04, .1), sway=(.2, .5))
        for y in (.4, .75, 1.): pos.append(c + (e - c) * y); d.append(nrm(v + g.normal(0, .35, 3)))
        for y in g.uniform(.3, 1., 2 if k % 3 else 1): q = c + (e - c) * y; s = q - UP * g.uniform(.035, .06) + g.normal(0, .008, 3); spikes(b, q[None], s[None], .0022, CELL["stalk_green"], .1, .6, .4, k); ball(b, s - UP * .028, g.uniform(.029, .036), "fruit_red" if g.random() < .45 else "fruit_gold", key_seed(seed, "f", n), 3, .93, .25); n += 1
    sprigs(b, np.array(pos), np.array(d), 5, .085, .088, .050, ("orchard",), seed + 4, (np.array([.7, 0, -.4]), (.9, .5, .6)), LEAF8, .12, .55, .4, stem=.002, droop=.25)
    return res(b, view=dict(az=-100, ground=False, refs=False, fill=1.05, eye=.5), pivot="cut end of the branch, +X = growing direction", close=dict(at=(.75, 0, .02), dist=.9), notes=f"1.5 m branch with {n} fruits: push the cut end into a trunk, hang it over a wall or lay it on a market table. Not a whole tree.")

def end_lip(b, inner, outers, out, seed, k_mid=.018):
    """Torn wood between the edge of a hollow (or of the core) and the outermost of the surrounding skins: closes the end of a broken trunk. All rings stand around one axis."""
    out = nrm(np.asarray(out, float)); c = inner.mean(0); x = nrm(np.cross(UP, out)); y = np.cross(out, x); n = 48; th = np.arange(n) * 2 * np.pi / n
    def at(ring): d = ring - c; a = np.arctan2(d @ y, d @ x); o = np.argsort(a); f = lambda v: np.interp(th, a[o], v[o], period=2 * np.pi); return f(np.hypot(d @ x, d @ y)), f(d @ out)
    ri, hi = at(inner); q = [at(r) for r in outers]; j = np.argmax([r for r, _ in q], 0); ro = np.array([r for r, _ in q])[j, np.arange(n)]; ho = np.array([h for _, h in q])[j, np.arange(n)]; ro = np.maximum(ro, ri + .002)
    rg = np.random.default_rng(seed); pt = lambda r, h: c + (x * np.cos(th)[:, None] + y * np.sin(th)[:, None]) * r[:, None] + out * h[:, None]; t = np.clip(.5 + rg.normal(0, .12, n), .2, .8); V = np.vstack([pt(ri - .004, hi), pt(ri + (ro - ri) * t, hi + (ho - hi) * t + rg.uniform(-k_mid, k_mid * .6, n) * np.clip((ro - ri) / .05, 0, 1)), pt(ro + .001, ho)])
    lim = np.vstack(outers); V[:, 1:] = np.clip(V[:, 1:], lim.min(0)[1:], lim.max(0)[1:])                    # never outside the skins
    k = np.arange(n); k1 = (k + 1) % n; F = np.vstack([np.stack([a * n + k, (a + 1) * n + k, (a + 1) * n + k1, a * n + k1], 1) for a in (0, 1)]); d = V - c; uv = np.stack([d @ x, d @ y], 1) / TILE_M[TIMBER]; return b.add(V, F, uv[F], [0, 0, .75, .4], TIMBER)

def fallen_log(seed):
    b = FBuf(); g = np.random.default_rng(seed); T = path(seed, [(-2.7, 0, .30), (-1, .06, .27), (.9, -.03, .24), (2.6, .10, .20)], .05); s = np.linspace(0, 1, len(T)); R = np.interp(s, [0, 1], [.37, .25]); sag = lambda q, th: 1 - .10 * np.clip(-np.sin(th), 0, 1)
    limb(b, T, R, TIMBER, seed, rough=.12, k_sp=.8, tip="open", moss=0, grime=.6, seg=26); wd = b.V[-1]; inner = T[:7] + UP * .02; limb(b, inner[::-1], np.linspace(.03, .27, 7), TIMBER, seed + 1, rough=.25, k_sp=.9, tip="open", grime=1., seg=18); hol = b.V[-1][-18:]; buf = b.F[-1]; b.F[-1] = np.where(buf[:, 3:] >= 0, buf[:, ::-1], buf[:, [2, 1, 0, 3]]); b.U[-1] = np.where((buf[:, 3] >= 0)[:, None, None], b.U[-1][:, ::-1], b.U[-1][:, [2, 1, 0, 3]])
    bark_shell(b, T, R, seed + 2, lambda q: .30 + 0 * q, moss=0); bk = b.V[-1]; splinters(b, T[-1], R[-1], T[-1] - T[-2], seed + 3, 14, (.10, .5)); splinters(b, T[0] + [.02, 0, 0], R[0], T[0] - T[1], seed + 4, 16, (.04, .22)); end_cap(b, T[-1] + np.stack([0 * (a := np.arange(18) * np.pi / 9), np.cos(a), np.sin(a)], 1) * R[-1] * .97, nrm(T[-1] - T[-2]), "dead_brown", 3); end_lip(b, hol, (wd[:26], bk[:30]), T[0] - T[1], 5); end_lip(b, T[-1] + np.stack([0 * a, np.cos(a), np.sin(a)], 1) * R[-1] * .95, (wd[-26:], bk[-30:]), T[-1] - T[-2], 6, .010)
    b.paint(lambda V, K: np.c_[K[:, 0] + .35 * sstep(.16, -.02, V[:, 2]), np.clip(1.25 * sstep(.28, .52, V[:, 2] + .10 * noise3(V * 2.1, 5)) * (.5 + .8 * noise3(V * 1.3, 6)) * (np.abs(V[:, 0]) < 2.65), 0, 1), K[:, 2] + .3 * sstep(.2, 0, V[:, 2]), K[:, 3]])
    for k, (x, a, L) in enumerate(((-.9, .5, .55), (.8, 2.3, .42), (1.7, 1.0, .75))): c = np.array([np.interp(x, T[:, 0], T[:, j]) for j in range(3)]); v = np.array([.45, math.cos(a), math.sin(a)]); limb(b, [c, c + v * L * .5, c + v * L], [.085, .06, .05], TIMBER, key_seed(seed, k), rough=.12, tip="dead_brown", moss=.4); splinters(b, c + v * L, .05, v, key_seed(seed, "q", k), 5, (.04, .14))
    for k in range(9): x = -1.7 + k * .13 + g.normal(0, .05); c = np.array([np.interp(x, T[:, 0], T[:, j]) for j in range(3)]); z = g.uniform(-.02, .20); rr = np.interp(x, T[:, 0], R); y = -math.sqrt(max(rr ** 2 - z ** 2, .01)); bracket(b, c + (0, y, z), (0, -1, 0), g.uniform(.055, .115), .022, key_seed(seed, "f", k))
    for k in range(16): x = g.uniform(-2.3, 2.3); c = np.array([np.interp(x, T[:, 0], T[:, j]) for j in range(3)]); rr = np.interp(x, T[:, 0], R); blob(b, c + UP * rr * .95 + (0, g.normal(0, .07), 0), (g.uniform(.10, .24), g.uniform(.07, .13), .045), MOSS, key_seed(seed, "m", k), 3, .3, 2.2)
    return res(b, hulls=hulls(T, R, np.arange(len(T)), .05, 1.35), view=dict(az=-110, fill=.72, eye=1.4), pivot="middle of the log at ground level, log lies along X", close=dict(at=(-1.2, -.3, .35), dist=1.7, az=-100, pitch=14), notes="6 m long, hollow at the -X end, moss on top, nine shelf fungi on the -Y side. 0.65 m high: the player can climb or jump it.")

def root_network(seed):
    b = FBuf(); g = np.random.default_rng(seed); A, _ = disc(seed, 620, 2.3, .6); A = A[np.hypot(A[:, 0], A[:, 1]) > .55]; relief = lambda p: .05 * noise3(np.c_[p[:, :2] * 1.7, 0 * p[:, 0] + 3], 4) + .05 * noise3(np.c_[p[:, :2] * .8, 0 * p[:, 0]], 9); hs = []
    for k in range(9):
        a = k * 6.283 / 9 + g.normal(0, .15); h = np.array([math.cos(a), math.sin(a), 0]); m = (nrm(A) @ h) > math.cos(.42); r0 = g.uniform(.055, .105); start = [h * .10 + UP * .34, h * .32 + UP * .24, h * .58 + UP * .10]; P, par = grow(key_seed(seed, k), A[m], start, .11, .8, .17, h * .30, .5, .22, project=lambda p: np.c_[p[:, :2], .05 * (p[:, 2] > 0)]); r = radii(par, .008, r0, 2.1); q = np.hypot(P[:, 0], P[:, 1]); f = sstep(.45, .95, q); z = r * .45 + relief(P) + .05 * noise3(P * 2.6 + k * 9, 6) * sstep(.6, 1.2, q) - .13 * sstep(1.55, 2.45, q) - .02; P[:, 2] = P[:, 2] * (1 - f) + z * f; st = strands(par, r)
        for j, s in enumerate(st):
            rr = r[s].copy(); rr[0] = min(rr[0], rr[1] * 1.2) if j else rr[0]; rr[-1] *= .4
            if len(s) > 2: limb(b, P[s], rr, BARK_OAK, key_seed(seed, k, j), moss=.55 * min(1, rr.max() / .04), rough=.12, grime=.55, k_sp=1.8, sp=(.04, .2))
        hs += hulls(P, r, st[0], .045, .55, 1., -.08)
    limb(b, [(0, 0, -.15), (0, 0, .05), (.01, 0, .24), (0, .01, .38)], [.50, .46, .40, .36], BARK_OAK, seed + 1, lambda s, th: 1 + .10 * np.cos(5 * th + 1) * np.exp(-s * 2), moss=.5, rough=.10, k_sp=.25, seg=30, tip="dark_core")
    return res(b, hulls=hs, view=dict(az=-120, fill=.72, eye=1.6), pivot="centre of the root crown at ground level", close=dict(at=(-.6, -.9, .05), dist=1.9), notes="For banks and worn paths where soil has washed away, 4.5 m across. Stand a tree with a trunk radius of 0.25 to 0.40 m on the crown (its flat dark top is meant to be covered). Outer ends dive 0.1 m under ground.")

def stump(seed):
    b = FBuf(); g = np.random.default_rng(seed); T = np.array([(0, 0, -.3), (0, 0, 0), (.01, .01, .28), (.02, .01, .56)]); R = [.44, .42, .37, .355]; sh = lambda s, th: root_flare(.75, .22, 6, 1.3, .3)(s, th) * (1 + .03 * np.cos(3 * th + 1)); limb(b, T, R, BARK_OAK, seed, sh, moss=.75, rough=.08, k_sp=.16, seg=36, tip="open", grime=.5); ring = b.V[-1][-36:]; c = ring.mean(0); saw = c + (ring - c) * .955 + UP * .012; j = np.arange(36); k_ = np.roll(j, -1); V = np.vstack([ring, saw]); F = np.stack([j, k_, k_ + 36, j + 36], 1); b.add(V, F, cell_uv(CELL["dead_brown"], np.array([[.2, .2, .4, .4]]), np.array([[0, .02, .02, 0]])).repeat(36, 0), [0, .1, .5, .4], ATLAS)
    mid = np.array([(RINGS[1] + 1) / 8, 1 - (RINGS[0] + 1) / 8]); th = np.arctan2(saw[:, 1] - c[1], saw[:, 0] - c[0]); V, F, U, o = [c + UP * .004], [], [mid], 1; q = [.35, .7, 1.]
    for i, e in enumerate(q): p = c + (saw - c) * [e, e, 1]; p[:, 2] = c[2] + .012 + .007 * noise3(p * 9, 3) * (e < 1); V += list(p); U += list(mid + np.stack([np.cos(th), np.sin(th)], 1) * e * .94 / 8)
    F = [(0, 1 + a, 1 + (a + 1) % 36, -1) for a in range(36)] + [(1 + 36 * i + a, 1 + 36 * (i + 1) + a, 1 + 36 * (i + 1) + (a + 1) % 36, 1 + 36 * i + (a + 1) % 36) for i in range(2) for a in range(36)]; F = np.array(F); U = np.array(U); b.add(np.array(V), F, U[np.where(F >= 0, F, 0)], [.05, .12, .25, .5], ATLAS)
    surface_roots(b, .42, seed + 1, 7, .75, BARK_OAK, .7)
    for k in range(17): a = 3.9 + g.normal(0, .55) if k < 12 else 1.2 + g.normal(0, .3); z = g.uniform(.16, .50); o = np.array([math.cos(a), math.sin(a), 0]); rr = np.interp(z, [0, .28, .56], [.42, .37, .355]) * (1 + .75 * math.exp(-z / .22) * 1.12); bracket(b, o * rr + UP * z + [.01, .01, 0], o, g.uniform(.05, .135), g.uniform(.016, .03), key_seed(seed, "f", k))
    for k in range(12): a = g.uniform(0, 6.283); q = g.uniform(.42, .68); blob(b, (math.cos(a) * q, math.sin(a) * q, .02 + .10 * (.7 - q)), (.11, .10, .05), MOSS, key_seed(seed, "m", k), 3, .3, 2)
    s = 8; ring = [(math.cos(a) * .40, math.sin(a) * .40, z) for a in np.arange(s) * 2 * np.pi / s for z in (0., .565)]
    return res(b, hulls=[ring], view=dict(az=-120, fill=.95), close=dict(at=(-.25, -.3, .35), dist=1.3, az=-118, pitch=28), notes="Sawn stump 0.57 m high with 17 shelf fungi, moss at the foot. Seat height, flat top.")

def birch(seed):
    T = path(seed, [(0, 0, -.3), (.06, .02, 2.2), (.02, .12, 5.0), (.16, .10, 8.0)], .07, 38); c, R = np.array([.1, .05, 5.3]), np.array([1.35, 1.3, 2.95]); env = lambda p: np.where(np.hypot(p[:, 0] - .1, p[:, 1]) > .12, ellipsoid(c, R, 2.6)(p), -1)
    b, H, *_ = leader_tree(seed, 8, .095, T, env, (c - R, c + R), 620, .16, (c, R), LEAF2, 900, 12, .076, .060, ("birch",), BARK_PALE, bias=(0, 0, .30), di=1.3, dk=.30, e=2.0, tipr=.0035, wig=.04, moss=.3, roots=4, flare=.45, spr=.30, rleaf=.011, hang=1.3, droop=.1, rough=.02, inertia=.5, gap=.8, stem=.0028)
    return res(b, hulls=H, view=dict(TV, fill=1.12), notes="Thin, open crown that lets the low sun through; plant in groups of three to seven. 8.3 m high, trunk 0.19 m.")

def hedge(seed):
    b = FBuf(); g = np.random.default_rng(seed); W_, H = .46, 1.78
    def shell(n, k):
        r = np.random.default_rng(k); x = r.uniform(0, 2, n); e = .42; t = np.linspace(-.30, np.pi + .30, 4001); ty = np.sign(np.cos(t)) * np.abs(np.cos(t)) ** e * W_; tz = np.where(np.sin(t) > 0, np.abs(np.sin(t)) ** e, np.sin(t) * 2.) * .86; al = np.r_[0, np.cumsum(np.hypot(np.diff(ty), np.diff(tz)))]
        a = np.interp((np.arange(n) + r.random(n)) / n * al[-1], al, t); y = np.sign(np.cos(a)) * np.abs(np.cos(a)) ** e; z = np.where(np.sin(a) > 0, np.abs(np.sin(a)) ** e, np.sin(a) * 2.); q = np.stack([x, y, z], 1); nz = 1 + .10 * pnoise_xy(x, a, 2., 3, 61, 2) + .05 * pnoise_xy(x, a, 2., 8, 62, 1); return np.stack([x, y * W_ * nz, .92 + z * .86 * nz], 1), nrm(np.stack([0 * x, np.sign(y) * np.abs(y) ** 3 + .001, np.clip(z, -.2, 1) ** 3], 1))
    x = np.linspace(0, 2, 13); a = np.linspace(-.30, np.pi + .30, 15); X, A = np.meshgrid(x, a, indexing="ij"); Y = np.sign(np.cos(A)) * np.abs(np.cos(A)) ** .45 * W_ * .74; Z = .90 + np.where(np.sin(A) > 0, np.abs(np.sin(A)) ** .45, np.sin(A) * 1.6) * .66; V = np.stack([X, Y, Z], -1).reshape(-1, 3); I = np.arange(13 * 15).reshape(13, 15); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); b.add(V, F, cell_uv(CELL["dark_core"], ((V[:, 2] * .5) % 1)[F] * 0 + np.array([[.2, .8, .8, .2]]), np.array([[-.4, -.4, .4, .4]])), [0, 0, .9, .4], ATLAS)
    for x0, w in ((0, 1), (2, -1)): m0 = len(a); ring = V[I[0 if x0 == 0 else -1]]; c0 = ring.mean(0); f = np.array([[m0, j, j + 1][::w] for j in range(m0 - 1)] + [[m0, m0 - 1, 0][::w]]); b.add(np.r_[ring, [c0]], f[:, ::-1], cell_uv(CELL["dark_core"], np.full(f.shape, .5), np.full(f.shape, 0.)), [0, 0, .9, .4], ATLAS)          # closed ends
    for k in range(6): p = path(key_seed(seed, k), [(.17 + k * .333, g.normal(0, .05), -.12), (.17 + k * .333, 0, .3), (.17 + k * .333 + g.normal(0, .08), 0, .95)], .05, 7); limb(b, p, np.linspace(.034, .018, 7), BARK_OAK, key_seed(seed, "s", k), moss=.5, rough=.12)
    p, o = shell(1450, seed + 1); r9 = np.random.default_rng(seed + 9)
    for x0, w in ((.03, -1), (1.97, 1)): e_ = np.stack([np.full(170, x0), r9.uniform(-.38, .38, 170), r9.uniform(.34, 1.70, 170)], 1); p = np.r_[p, e_]; o = np.r_[o, np.tile([w, 0., .05], (170, 1))]
    d = nrm(o + g.normal(0, .5, p.shape) + UP * .25); cr = np.stack([p[:, 0], 0 * p[:, 0], 0 * p[:, 0] + .8], 1); pos = p - o * g.uniform(.03, .13, len(p))[:, None]; r = np.random.default_rng(seed + 2); n, m = 12, len(p); q = (np.arange(n) + .6) / n; X1 = nrm(np.cross(d, r.normal(size=(m, 3)))); Y1 = np.cross(d, X1); an = r.uniform(0, 6.28, (m, 1)) + np.arange(n) * GOLD; rad = X1[:, None] * np.cos(an)[..., None] + Y1[:, None] * np.sin(an)[..., None]; P = pos[:, None] + d[:, None] * (q * .13)[None, :, None]; sz = r.uniform(.7, 1.2, m * n); shd = np.repeat(np.clip(.55 - .30 * p[:, 2], .05, .7), n) * r.uniform(.6, 1.3, m * n)
    spikes(b, pos, pos + d * .13, .003, CELL["twig"], .5, .2, p[:, 0] * .5, seed); leaves(b, P.reshape(-1, 3), nrm(d[:, None] * .7 + rad * .8).reshape(-1, 3), nrm(o[:, None] + UP * .35 + r.normal(0, .35, (m, n, 3))).reshape(-1, 3), .068 * sz, .043 * sz, np.where(r.random(m * n) < .93, CELL["hedge"], CELL["shrub"]), LEAF2, .1, np.repeat(o * [1, 1, 1] + UP * .25, n, 0), .55, shd, .25, np.repeat(p[:, 0] * .5, n), r.random(m * n))
    return res(b, hulls=[box_hull(0, 2, -.42, .42, 0, 1.72)], module=(2, 0, 0), connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (2, 0, 0), (1, 0, 0))], pivot="centre line of the hedge at ground level, start of the 2 m module", view=dict(az=-115, fill=.8), notes="Clipped windbreak, 2 m module along X, 1.9 m high, 1.2 m deep with leaves. Leaves reach up to 0.15 m past both ends on purpose, so neighbours grow into each other. A dark core blocks the view through it. Blocks the player.")

# =====================================================================================
# GROUND COVER
# =====================================================================================
GP = "centre of the clump at ground level"; GV = dict(az=-125, eye=.75, fill=.60)
def g_coast(seed):
    b = FBuf(); g = np.random.default_rng(seed); n = 150; p, a = disc(seed, n, .13); az = a + g.normal(0, .5, n); blades(b, p - UP * .01, az, g.uniform(.05, .45, n), g.uniform(.5, 1.5, n), g.uniform(.20, .42, n), g.uniform(.005, .009, n), g.choice([CELL["grass_coast"], CELL["grass_dry"]], n, p=[.82, .18]), seed + 1, 4); return res(b, pivot=GP, view=GV, notes="Default grass of the coast, 0.38 m high. Lean it with the wind in the material, not by tilting the mesh.")

def g_river(seed):
    b = FBuf(); g = np.random.default_rng(seed); n = 105; p, a = disc(seed, n, .16); blades(b, p - UP * .02, a + g.normal(0, .6, n), g.uniform(.02, .22, n), g.uniform(.5, 1.7, n), g.uniform(.85, 1.55, n), g.uniform(.010, .017, n), CELL["grass_river"], seed + 1, 6, zfall=1.9)
    for k in range(9):
        q, az = p[k * 7], a[k * 7]; c = arc(q, az, .08, g.uniform(.25, .7), g.uniform(1.3, 1.65), 8, 2.); limb(b, c, np.linspace(.0032, .0014, 8), ATLAS, k, seg=3, cell=CELL["stalk_green"], k_sp=99, sp=(.2, .3), sway=(0, 1), phase=k / 9); m = 26; t = np.sort(g.uniform(.72, 1., m)); pp = np.stack([np.interp(t, np.linspace(0, 1, 8), c[:, j]) for j in range(3)], 1); dd = nrm(nrm(c[-1] - c[-2]) + g.normal(0, .55, (m, 3))); leaves(b, pp, dd, UP, g.uniform(.05, .10, m), .012, CELL["seedhead"], LEAF4, .3, sway=.85, phase=k / 9, shade=.05)
    return res(b, pivot=GP, view=dict(GV, eye=1.3), notes="Bank grass 1.3 to 1.6 m high with nine open seed heads. Hides feet and knees.")

def g_dry(seed):
    b = FBuf(); g = np.random.default_rng(seed); n = 120; p, a = disc(seed, n, .10); blades(b, p - UP * .01, a + g.normal(0, .35, n), g.uniform(.10, .75, n), g.uniform(-.1, .9, n), g.uniform(.22, .52, n), g.uniform(.0035, .0065, n), g.choice([CELL["grass_dry"], CELL["grass_coast"]], n, p=[.9, .1]), seed + 1, 3, twist=.6)
    for k in range(14): q, az = p[k * 5], a[k * 5] + g.normal(0, .3); c = arc(q, az, g.uniform(.05, .5), .25, g.uniform(.45, .68), 5); limb(b, c, np.linspace(.0018, .0009, 5), ATLAS, k, seg=3, cell=CELL["grass_dry"], k_sp=99, sp=(.2, .3), sway=(0, 1), phase=k / 14); dd = nrm(c[-1] - c[-2]); leaves(b, c[-1] - dd * np.linspace(0, .07, 6)[:, None], nrm(dd + g.normal(0, .3, (6, 3))), UP, .034, .008, CELL["seedhead"], LEAF4, .1, sway=.9, phase=k / 14, shade=.05)
    return res(b, pivot=GP, view=GV, notes="Straw-coloured tuft for sunny, stony slopes, 0.65 m high. Mix 1 to 4 with the coastal grass, do not cover whole fields with it.")

def rosette(b, seed, n, L, W, cell, tpl, tilt, bend, stem=.0, rows=6, center=(0, 0, 0), crown=None, cup=0., stalkcell="stalk_green", droop=.35, jitter=.18, sizes=(.7, 1.1), shade=.25):
    """Leaves from one root on curved stalks."""
    g = np.random.default_rng(seed); c0 = np.asarray(center, float); pos, d, u, ln = [], [], [], []
    for k in range(n):
        a = k * GOLD + g.normal(0, jitter); f = k / max(n - 1, 1); th = np.interp(f, [0, 1], tilt) + g.normal(0, .06); sz = np.interp(f, [0, 1], sizes[::-1]) * g.uniform(.85, 1.12); S = stem * sz; h = np.array([math.cos(a), math.sin(a), 0]); q = arc(c0 + h * .012, a, th, bend, S, 5) if S > .02 else np.array([c0 + h * .01] * 2)
        if S > .02: limb(b, q, np.linspace(.0045, .0030, 5) * (W / .12) ** .5, ATLAS, key_seed(seed, k), seg=4, cell=CELL[stalkcell], k_sp=99, sp=(.10, .2), sway=(0, .5), phase=k / n); t = th + bend
        else: t = th
        pos.append(q[-1]); d.append(h * math.sin(t + .25) + UP * math.cos(t + .25)); u.append(UP * math.sin(t + .25) - h * math.cos(t + .25)); ln.append(sz)
    ln = np.array(ln); leaves(b, np.array(pos), np.array(d), np.array(u), L * ln, W * ln, CELL[cell], tpl, droop * g.uniform(.7, 1.3, n), np.array(d) * .3 + UP, .35, shade * (1 - np.linspace(1, 0, n) * .6), .45, np.arange(n) / n, g.random(n), curl=cup); return np.array(pos)

FINE = leaf_shape([.05, .16, .32, .52, .72, .88], [.20, .39, .50, .46, .30, .15], .16)
def g_shade(seed): b = FBuf(); rosette(b, seed, 17, .24, .165, "shade", FINE, (.25, 1.0), .55, .24, droop=.32, cup=.10); return res(b, pivot=GP, view=GV, close=dict(at=(0, 0, .25), dist=.9), notes="Ribbed leaves up to 0.26 m long, for damp shade under trees and north walls. 0.32 m high, 0.8 m wide.")

def g_fern(seed):
    b = FBuf(); g = np.random.default_rng(seed)
    for k in range(12):
        a = k * GOLD + g.normal(0, .12); L = g.uniform(.62, .95); q = arc((math.cos(a) * .02, math.sin(a) * .02, 0), a, g.uniform(.30, .80), g.uniform(.95, 1.45), L, 14, 1.5); limb(b, q, np.linspace(.0045, .001, 14), ATLAS, key_seed(seed, k), seg=3, cell=CELL["stalk_green"], k_sp=99, sp=(.07, .12), sway=(0, .8), phase=k / 12); m = 21; t = np.linspace(.17, .985, m); p = np.stack([np.interp(t, np.linspace(0, 1, 14), q[:, j]) for j in range(3)], 1); T = nrm(np.gradient(p, axis=0)); S = np.array([-math.sin(a), math.cos(a), 0]); N = nrm(np.cross(T, np.broadcast_to(S, T.shape))); N = N * np.sign(N[:, 2:] + 1e-9); w = .20 * np.sin(np.clip((t - .10) / .92, 0, 1) ** .62 * np.pi) ** .9 + .012
        for sg in (-1, 1): leaves(b, p, nrm(S * sg + T * (.28 + .5 * t[:, None]) - N * .10), N, w * g.uniform(.92, 1.08, m), np.clip(w * .27, .010, .042), CELL["fern"], PINNA, .22, N * .4 + UP, .4, np.clip(.45 - .5 * t, .03, 1), .2 + .55 * t, k / 12, g.random(m))
    for k in range(3): a = k * 2.1 + .6; t = np.linspace(0, 1, 22); L = g.uniform(.16, .28); ph = 4.2 * np.pi * np.clip((t - .5) / .5, 0, 1); rr = .034 * (1 - .72 * np.clip((t - .5) / .5, 0, 1)); h = np.array([math.cos(a), math.sin(a), 0]); c = h * (.02 + np.where(t > .5, rr * np.sin(ph - np.pi / 2) * 1. + .034 * 0 + rr, .0))[:, None] + UP * (np.minimum(t * 2, 1) * L + np.where(t > .5, rr * np.cos(ph - np.pi / 2), 0))[:, None]; limb(b, c, np.linspace(.005, .0028, 22), ATLAS, k, seg=5, cell=CELL["fern"], k_sp=3, sp=(.008, .06), sway=(0, .3))
    return res(b, pivot=GP, view=GV, close=dict(at=(.1, -.1, .4), dist=1.), notes="Twelve arching fronds and three young rolled ones, 0.6 m high, 1.3 m wide. For moist shade.")

def g_reeds(seed):
    b = FBuf(); g = np.random.default_rng(seed); n = 34; p, a = disc(seed, n, .30)
    for k in range(n):
        H = g.uniform(1.35, 2.15); c = arc(p[k] - UP * .25, a[k] + g.normal(0, .6), g.uniform(0, .07), g.uniform(.02, .16), H + .25, 6); f = g.random(); limb(b, c, np.linspace(.0058, .0032, 6), ATLAS, key_seed(seed, k), seg=5, cell=CELL["reed"], k_sp=99, sp=(.3, .6), sway=(0, .9), phase=f); m = 5; t = np.linspace(.22, .80, m) + g.normal(0, .02, m); q = np.stack([np.interp(t, np.linspace(0, 1, 6), c[:, j]) for j in range(3)], 1); blades(b, q, a[k] + np.arange(m) * np.pi + g.normal(0, .4, m), g.uniform(.12, .32, m), g.uniform(.5, 1.5, m), g.uniform(.38, .72, m), g.uniform(.016, .024, m), CELL["reed"], key_seed(seed, "l", k), 5, sway=.9, zfall=1.6)
        if k % 5 < 2: s = nrm(c[-1] - c[-2]); hh = c[-1] - s * .02; limb(b, [hh, hh + s * .03, hh + s * .11, hh + s * .17, hh + s * .19], [.004, .0125, .0135, .0115, .003], ATLAS, k, seg=7, cell=CELL["seedhead"], k_sp=99, sp=(.03, .05), sway=(.9, 1.), phase=f); spikes(b, (hh + s * .19)[None], (hh + s * .27)[None], .002, CELL["stalk_green"], 0, 1., f)
    return res(b, pivot="centre of the clump at the waterline; stems go 0.25 m below it", view=dict(GV, eye=1.4, fill=1.08), notes="Reed bed clump up to 2.3 m, brown seed heads, 0.6 m wide at the foot. The plain blades in ORRA-0155 are lower and have no heads.")

def g_succulent(seed):
    b = FBuf(); g = np.random.default_rng(seed); n = 34; p, a = disc(seed, n, .24, .55)
    for k in range(n): m = g.integers(5, 9); q = p[k]; L = g.uniform(.030, .055); [limb(b, arc(q + UP * .004, az := g.uniform(0, 6.283), g.uniform(.1, 1.1), -.5, L * g.uniform(.8, 1.3), 4), [.0055, .0085, .0075, .002], ATLAS, key_seed(seed, k, j), seg=6, cell=CELL["succulent"], k_sp=2, sp=(.012, .03), sway=(0, .05)) for j in range(m)]
    for k in range(0, n, 2): j = (k + 5) % n; limb(b, path(k, [p[k] + UP * .004, (p[k] + p[j]) / 2 + UP * .012, p[j] + UP * .004], .02, 6), .0032, ATLAS, k, seg=4, cell=CELL["stalk_red"], k_sp=99, sp=(.05, .1))
    f = p[g.choice(n, 9, replace=False)] + UP * .05
    for k, q in enumerate(f): leaves(b, np.repeat(q[None], 5, 0), np.stack([np.cos(np.arange(5) * 1.2566 + k), np.sin(np.arange(5) * 1.2566 + k), np.full(5, .45)], 1), UP, .013, .009, CELL["petal_cream"], LEAF4, .1, shade=0, sway=.1); ball(b, q + UP * .002, .003, "flower_eye", k, 1)
    b.deform(lambda V: V + [.06, .02, 0])
    return res(b, pivot=GP, view=dict(GV, eye=.55, fill=.55), close=dict(at=(0, 0, .03), dist=.6), notes="Fleshy finger leaves with red edges on creeping red stems, 7 cm high, 0.4 m wide. For quay cracks and rock ledges inside the spray zone.")

def flower(b, c, up, R, n, cell, seed, eye=.25, tpl=LEAF8, cup=.45, phase=0., wide=.75, droop=.3):
    """Simple open flower: n petals round an ochre eye."""
    g = np.random.default_rng(seed); up = nrm(np.asarray(up, float)); x = nrm(np.cross(up, [.2, .9, .1])); y = np.cross(up, x); a = np.arange(n) * 2 * np.pi / n + g.uniform(0, 6); o = x * np.cos(a)[:, None] + y * np.sin(a)[:, None]; leaves(b, c + o * R * .10, nrm(o + up * cup), nrm(up - o * cup), R * g.uniform(.9, 1.08, n), R * wide, CELL[cell], tpl, droop, up, .4, .02, .85, phase, np.full(n, g.random())); ball(b, c + up * R * .10, R * eye, "flower_eye", seed, 1, .6, 0, phase, .85)

def g_creeper(seed):
    b = FBuf(); g = np.random.default_rng(seed); pos, d = [], []
    for k in range(15):
        a = k * GOLD; L = g.uniform(.28, .52); q = path(key_seed(seed, k), [(0, 0, .01), (math.cos(a) * L * .5, math.sin(a) * L * .5, .022), (math.cos(a + .3) * L, math.sin(a + .3) * L, .012)], .07, 9); q[:, 2] = np.clip(q[:, 2], .006, .05); limb(b, q, .0020, ATLAS, k, seg=3, cell=CELL["stalk_red"], k_sp=99, sp=(.05, .08)); t = np.linspace(.08, 1, int(L / .021)); p = np.stack([np.interp(t, np.linspace(0, 1, 9), q[:, j]) for j in range(3)], 1); T = nrm(np.gradient(p, axis=0)); S = np.cross(UP, T)
        for sg in (-1, 1): pos.append(p); d.append(nrm(S * sg + T * .4 + UP * g.uniform(.15, .7, len(p))[:, None]))
    pos, d = np.concatenate(pos), np.concatenate(d); n = len(pos); leaves(b, pos, d, UP + g.normal(0, .25, (n, 3)), g.uniform(.022, .036, n), g.uniform(.017, .024, n), CELL["creeper"], LEAF8, .3, UP, .5, .2, .08, 0., g.random(n))
    for k in range(26): q = pos[g.integers(n)]; h = g.uniform(.02, .045); spikes(b, q[None], (q + UP * h)[None], .001, CELL["stalk_green"], .1, .1); flower(b, q + UP * h, UP + g.normal(0, .3, 3), .0125, 5, "petal_cream", key_seed(seed, "f", k), .28, LEAF4)
    return res(b, pivot=GP, view=dict(GV, eye=.55, fill=.60), close=dict(at=(.05, -.05, .03), dist=.6), notes="Flat mat, 0.95 m wide, up to 8 cm high, 26 small cream flowers. Fills gaps between paving and along wall feet.")

def g_moss(seed):
    b = FBuf(); g = np.random.default_rng(seed); C_ = [(0, 0, .19, .085), (.24, .07, .13, .06), (-.17, .17, .12, .055), (-.21, -.10, .10, .045), (.10, -.20, .11, .05), (.30, -.10, .07, .03), (.09, .25, .075, .035), (-.32, .06, .06, .026), (-.05, -.31, .06, .025)]
    for k, (x, y, r, h) in enumerate(C_):
        V, F = C._ico(4 if r > .1 else 3); N = V.copy(); keep = (V[F][:, :, 2] > -.25).any(1); F = F[keep]; u, inv = np.unique(F, return_inverse=True); V, N, F = V[u], N[u], inv.reshape(-1, 3); P = V * [r, r * g.uniform(.85, 1.1), h] ; P *= (1 + .16 * noise3(N * 1.6 + k * 7, 3) + .05 * noise3(N * 9 + k, 4))[:, None]; P = P @ rot("z", g.uniform(0, 6)).T + [x, y, 0]; b.add(P, F, P[F][:, :, :2] * 2.2 + k * .37, np.stack([0 * N[:, 0] + .05, 0 * N[:, 0] + .9, np.clip(.75 - .9 * N[:, 2], 0, 1), np.full(len(N), g.random())], 1), MOSS)
        m = int(60 * r / .1); a, q = g.uniform(0, 6.283, m), np.sqrt(g.random(m)) * .72; p = np.stack([x + np.cos(a) * q * r, y + np.sin(a) * q * r, h * np.sqrt(1 - q ** 2) * .97], 1); e = p + np.stack([g.normal(0, .006, m), g.normal(0, .006, m), g.uniform(.018, .034, m)], 1); spikes(b, p, e, .0007, CELL["moss_stalk"], .1, .1, 0., k); leaves(b, e, nrm(UP + g.normal(0, .5, (m, 3))), [0, 1, .2], .0055, .003, CELL["seedhead"], LEAF4, 0, shade=.1, sway=.1)
    return res(b, pivot=GP, view=dict(GV, eye=.5, fill=.52), close=dict(at=(0, 0, .06), dist=.6), notes="Nine cushions up to 9 cm high with fine red-brown spore stalks. Flat underneath: sink 1 to 2 cm into rock, wall foot or stump.")

def g_lichen(seed):
    b = FBuf(); g = np.random.default_rng(seed); zf = lambda x, y: .085 * np.exp(-((x / .52) ** 2 + (y / .40) ** 2) ** 1.5) + .012 * noise3(np.stack([np.ravel(x) * 5, np.ravel(y) * 5, 0 * np.ravel(x)], 1), 5).reshape(np.shape(x)); m, k = 40, 14; a = np.arange(m) * 2 * np.pi / m; q = np.linspace(0, 1, k + 1)[1:]; A, Q = np.meshgrid(a, q, indexing="ij"); rim = 1 + .12 * np.sin(2 * A + 1) + .07 * np.sin(5 * A) + .04 * np.sin(9 * A + 2); X, Y = np.cos(A) * Q * rim * .60, np.sin(A) * Q * rim * .46; Z = zf(X, Y) - .16 * sstep(.86, 1., Q); V = np.vstack([[[0, 0, zf(np.array(0.), np.array(0.)).item()]], np.stack([X, Y, Z], -1).reshape(-1, 3)]); I = 1 + np.arange(m * k).reshape(m, k); i2 = np.roll(I, -1, 0); F = np.vstack([np.stack([0 * I[:, 0], I[:, 0], i2[:, 0], 0 * I[:, 0] - 1], 1), np.stack([I[:, :-1], I[:, 1:], i2[:, 1:], i2[:, :-1]], -1).reshape(-1, 4)]); b.add(V, F, V[np.where(F >= 0, F, 0)][:, :, :2] / 2 + .3, [.05, .12, .3, .5], LIME)
    n = 0; spots = []
    while n < 30 and len(spots) < 400:
        x, y = g.uniform(-.48, .48), g.uniform(-.36, .36); r = g.uniform(.025, .105) * (1 if n > 5 else 1.15); spots.append(0)
        if (x / .50) ** 2 + (y / .38) ** 2 > .9 or any((x - u[0]) ** 2 + (y - u[1]) ** 2 < (.80 * (r + u[2])) ** 2 for u in spots if u): continue
        spots.append((x, y, r)); n += 1; m2 = int(np.clip(r * 260, 12, 26)); a = np.arange(m2) * 2 * np.pi / m2; lob = 1 + .14 * np.sin(a * (m2 // 3) + g.uniform(0, 6)) + g.normal(0, .06, m2); cell = CELL["lichen_ochre" if g.random() < .33 else "lichen_grey"]; Rr = [.45, .85, 1.02]; hh = [.0035, .0052, -.004]; P = [np.array([x, y, zf(np.array(x), np.array(y)).item() + .002])]
        for q_, h in zip(Rr, hh): px, py = x + np.cos(a) * r * q_ * lob, y + np.sin(a) * r * q_ * lob; P += list(np.stack([px, py, zf(px, py) + h + g.normal(0, .0007, m2)], 1))
        P = np.array(P); I = 1 + np.arange(3 * m2).reshape(3, m2); J = np.roll(I, -1, 1); F = [np.stack([0 * I[0], I[0], J[0]], 1)] + [np.stack([I[c], I[c + 1], J[c + 1]], 1) for c in (0, 1)] + [np.stack([I[c], J[c + 1], J[c]], 1) for c in (0, 1)]; F = np.vstack(F); b.add(P, F, cell_uv(cell, np.clip(.5 + (P[:, 1] - y) / r * .42, 0, 1), np.clip((P[:, 0] - x) / r * .42, -.5, .5))[F], [0, 0, .15, g.random()], ATLAS)
    return res(b, pivot="centre of the patch, z = 0 = surface of the rock it lies on", view=dict(GV, eye=.55, fill=.55), close=dict(at=(0, 0, .06), dist=.7), notes=f"Shallow stone cap (1.2 x 0.9 m, 8 cm high) with {n} raised lichen rosettes in grey-green and ochre. Press it onto boulders, wall tops or the kit's rocks; the rim dives 0.1 m under the surface. Keep it within 25 degrees of level.")

def g_dock(seed):
    b = FBuf(); g = np.random.default_rng(seed); rosette(b, seed, 13, .36, .13, "dock", FINE, (.08, .85), .40, .14, droop=.22, cup=.18, stalkcell="stalk_red", sizes=(.55, 1.1))
    for k in range(3):
        c = arc((.02 * k, .01, 0), k * 2.1 + .4, .06, .14, g.uniform(.72, .98), 9); limb(b, c, np.linspace(.0065, .0022, 9), ATLAS, k, seg=5, cell=CELL["stalk_red"], k_sp=99, sp=(.10, .15), sway=(0, .8), phase=k / 3); m = 260; t = .42 + .58 * g.random(m) ** .85; p = np.stack([np.interp(t, np.linspace(0, 1, 9), c[:, j]) for j in range(3)], 1); a = g.uniform(0, 6.28, m); o = np.stack([np.cos(a), np.sin(a), 0 * a], 1); q = .004 + .026 * (1 - t) ** .5 * g.random(m); leaves(b, p + o * q[:, None], nrm(o + UP * g.uniform(-.7, .4, m)[:, None]), nrm(UP + o * .3), .0115, .0095, CELL["seedhead"], LEAF4, .1, o, .4, .2, .7 + .2 * t, k / 3, g.random(m)); x = np.array([.22, .36, .50]); p = np.stack([np.interp(x, np.linspace(0, 1, 9), c[:, j]) for j in range(3)], 1); a = np.arange(3) * GOLD + k; d = np.stack([np.cos(a), np.sin(a), 0 * a + .7], 1); leaves(b, p, d, UP, [.17, .13, .09], [.05, .04, .028], CELL["dock"], LEAF_LONG, .4, UP, .4, .1, .4, k / 3)
    return res(b, pivot=GP, view=dict(GV, eye=.9), close=dict(at=(0, 0, .3), dist=1.1), notes="Wayside plant with red veins and three rust-brown seed stalks, 0.88 m high. Edges of fields, docks and yards.")

def tuft(b, seed, n, R, H, cell="grass_coast", w=.006, tilt=.5, seg=3): g = np.random.default_rng(seed); p, a = disc(seed, n, R); blades(b, p - UP * .01, a + g.normal(0, .6, n), g.uniform(.03, tilt, n), g.uniform(.3, 1.3, n), g.uniform(.5, 1.1, n) * H, g.uniform(.7, 1.3, n) * w, CELL[cell], seed + 1, seg)

def stalks(b, seed, n, R, H, cell="stalk_green", r=.0016, tilt=.25, bend=.3):
    """n flower stalks; returns top points, directions and phases."""
    g = np.random.default_rng(seed); p, a = disc(seed, n, R); T, D, PH = [], [], []
    for k in range(n): c = arc(p[k], a[k] + g.normal(0, .5), g.uniform(0, tilt), g.uniform(-.1, bend), g.uniform(*H), 6); f = g.random(); limb(b, c, np.linspace(r, r * .6, 6), ATLAS, key_seed(seed, k), seg=3, cell=CELL[cell], k_sp=99, sp=(.07, .15), sway=(0, .85), phase=f); T.append(c); D.append(nrm(c[-1] - c[-2])); PH.append(f)
    return T, D, PH

def g_red(seed):
    b = FBuf(); g = np.random.default_rng(seed); T, D, F_ = stalks(b, seed, 13, .11, (.22, .42)); tuft(b, seed + 1, 46, .13, .22); rosette(b, seed + 2, 12, .10, .030, "creeper", LEAF_LONG, (.5, 1.2), .2, .03)
    for k, (c, d, f) in enumerate(zip(T, D, F_)):
        if k < 10: flower(b, c[-1], nrm(d + SUN * .6), g.uniform(.022, .030), 5, "petal_red", key_seed(seed, k), .22, LEAF8, .55, f, .95)
        else: ball(b, c[-1], .008, "stalk_red", k, 1, 1.5, 0, f, .85)
        m = 3; x = np.linspace(.2, .6, m); p = np.stack([np.interp(x, np.linspace(0, 1, 6), c[:, j]) for j in range(3)], 1); a = np.arange(m) * GOLD + k; leaves(b, p, np.stack([np.cos(a), np.sin(a), 0 * a + .8], 1), UP, .045, .011, CELL["creeper"], LEAF_LONG, .3, UP, .4, .1, .4, f)
    return res(b, pivot=GP, view=dict(GV, az=-62), close=dict(at=(0, 0, .3), dist=.75), notes="Ten muted red flowers and three buds on thin stalks, faces turned to the fixed sun (+X), 0.4 m high. Use in small drifts.")

def g_cream(seed):
    b = FBuf(); g = np.random.default_rng(seed); tuft(b, seed + 1, 95, .15, .36, tilt=.4, seg=4); T, D, F_ = stalks(b, seed, 8, .12, (.38, .62), r=.0022)
    for k, (c, d, f) in enumerate(zip(T, D, F_)):
        m = 15; a = np.arange(m) * GOLD; q = np.sqrt((np.arange(m) + .5) / m); R = g.uniform(.035, .055); x = nrm(np.cross(d, [.3, .9, 0])); y = np.cross(d, x); o = x * np.cos(a)[:, None] + y * np.sin(a)[:, None]; e = c[-1] + d * (.045 - .014 * q[:, None] ** 2) + o * (q * R)[:, None]; spikes(b, np.repeat((c[-1])[None], m, 0), e, .0009, CELL["stalk_green"], .15, .85, f, k)
        n = 5; an = np.arange(n) * 2 * np.pi / n; oo = (x * np.cos(an)[:, None] + y * np.sin(an)[:, None]); pp = np.repeat(e, n, 0) + np.tile(oo, (m, 1)) * .0015; dd = np.tile(oo, (m, 1)) + d * .3; leaves(b, pp, dd, d, .0085, .0075, CELL["petal_cream"], LEAF4, .2, d, .5, .02, .88, f, np.repeat(g.random(m), n))
        p = np.stack([np.interp([.25, .5], np.linspace(0, 1, 6), c[:, j]) for j in range(3)], 1); aa = np.array([k, k + 2.6]); [leaves(b, p + u * .0, np.stack([np.cos(aa + s), np.sin(aa + s), 0 * aa + .6], 1), UP, .085 - .02 * abs(s) * 2, .02, CELL["fern"], PINNA, .3, UP, .4, .1, .4, f) for s, u in ((-.6, UP), (0, UP), (.6, UP))]
    return res(b, pivot=GP, view=dict(GV, az=-62), close=dict(at=(0, 0, .5), dist=.85), notes="Meadow grass with eight flat cream flower heads, 0.6 m high.")

def g_purple(seed):
    b = FBuf(); g = np.random.default_rng(seed); T, D, F_ = stalks(b, seed, 16, .13, (.24, .46), r=.0020, tilt=.35); m0 = 230; p, a = disc(seed + 2, m0, .17); leaves(b, p + UP * g.uniform(.01, .16, m0)[:, None], nrm(np.stack([np.cos(a), np.sin(a), g.uniform(.5, 2.2, m0)], 1)), UP, g.uniform(.022, .045, m0), .0055, CELL["shrub"], LEAF4, .1, UP, .5, .35, .3, 0., g.random(m0))
    for k, (c, d, f) in enumerate(zip(T, D, F_)): m = 44; t = np.linspace(.42, 1., m); q = np.stack([np.interp(t, np.linspace(0, 1, 6), c[:, j]) for j in range(3)], 1); a = np.arange(m) * GOLD; o = np.stack([np.cos(a), np.sin(a), 0 * a], 1); w = (.0125 * (1.02 - t) ** .5 * 1.3 + .003); leaves(b, q + o * .002, nrm(o + UP * .55), nrm(UP * .8 - o * .3), w * 1.35, w * .95, CELL["petal_purple"], LEAF4, .25, o + UP * .4, .5, .08, .85, f, g.random(m))
    return res(b, pivot=GP, view=dict(GV, az=-62), close=dict(at=(0, 0, .3), dist=.75), notes="Low hillside plant with 16 dull purple flower spikes, 0.45 m high. Plant in patches of 10 to 40 on slopes.")

def g_spiny(seed):
    b = FBuf(); g = np.random.default_rng(seed); pos, d, th0, th1, ph = [], [], [], [], []; c0, R = np.array([0, 0, .5]), np.array([.75, .7, .6]); A = cloud(seed, 520, ellipsoid(c0, R, .08), c0 - R, c0 + R); P, par = grow(seed + 1, A, [(0, 0, -.12), (0, 0, 0), (.01, 0, .06)], .085, .9, .115, (0, 0, .08), .15, .50); r = radii(par, .0028, .030, 2.1); st, sw, pf = wood(b, P, par, r, BARK_OAK, seed + 2, .15, k_sp=9, rough=0., sway_r=.02); n = 640; i = g.choice(np.nonzero((par >= 0) & (r < .014))[0], n); f = g.random(n)[:, None]; p = P[i] * f + P[par[i]] * (1 - f); t = nrm(P[i] - P[par[i]]); o = nrm(np.cross(t, g.normal(size=(n, 3)))); spikes(b, p, p + nrm(o + t * .25) * g.uniform(.018, .042, n)[:, None], .0019, CELL["dead_tan"], .1, np.clip(sw[i], 0, .5), pf[i], seed); m = 420; j = g.choice(np.nonzero((r < .007) & (par >= 0))[0], m); q = nrm(P[j] - c0); leaves(b, P[j], nrm(g.normal(size=(m, 3)) + q), UP + q, g.uniform(.018, .034, m), g.uniform(.009, .015, m), g.choice([CELL["bramble"], CELL["dead_tan"]], m, p=[.8, .2]), LEAF4, .1, q, .5, .15, .4, pf[j], g.random(m))
    return res(b, hulls=[box_hull(-.5, .5, -.45, .45, 0, .95)], pivot=GP, view=dict(GV, eye=1.1, fill=.9), close=dict(at=(0, 0, .7), dist=1.1), notes="Tangled thorn bush, 1.1 m high, 1.3 m wide, few leaves: reads as an outline against the low sun. Blocks the player; use it instead of an invisible wall.")

def ivy_leaves(b, seed, p, out, g, size=(.045, .085), phase=0., hang=.8):
    n = len(p); out = np.broadcast_to(out, (n, 3)); s = np.cross(out, UP); lat = g.normal(0, .8, n)[:, None]; d = nrm(-UP * hang + s * lat + out * .35); L = g.uniform(*size, n); base = p + out * g.uniform(.012, .035, n)[:, None] + g.normal(0, .02, (n, 3)) * (1 - np.abs(out)); spikes(b, p, base, .0011, CELL["stalk_green"], .3, .1, phase, seed); leaves(b, base, d, out + UP * .45 + g.normal(0, .22, (n, 3)), L, L * .92, np.where(g.random(n) < .9, CELL["ivy"], CELL["shrub"]), LEAF_IVY, .15, out + UP * .3, .4, .15, .25, phase, g.random(n))

def g_ivy(seed):
    b = FBuf(); g = np.random.default_rng(seed); o = np.array([0, -1., 0])
    for k in range(7):
        x0 = -.33 + k * .11 + g.normal(0, .03); L = g.uniform(1.1, 2.35) * (1 - .25 * abs(k - 3) / 3); q = path(key_seed(seed, k), [(x0, .10, .0), (x0 + .01, -.015, .02), (x0 + g.normal(0, .06), -.022, -.35 * L), (x0 + g.normal(0, .12), -.022, -.7 * L), (x0 + g.normal(0, .16), -.022, -L)], .10, 22); q[:, 1] = np.where(q[:, 2] < .0, np.clip(q[:, 1], -.040, -.012), q[:, 1]); f = g.random(); limb(b, q, np.linspace(.0065, .0016, 22), BARK_OAK, key_seed(seed, "s", k), seg=4, k_sp=99, sp=(.07, .12), sway=(0, .3), phase=f); m = int(L * 34); t = g.uniform(.04, 1., m); p = np.stack([np.interp(t, np.linspace(0, 1, 22), q[:, j]) for j in range(3)], 1); ivy_leaves(b, key_seed(seed, "l", k), p, o, g, phase=f)
    return res(b, pivot="top edge of the wall: wall face is y = 0 facing -Y, z = 0 = wall top", view=dict(az=-100, ground=False, refs=False, fill=1.2, eye=1.1), close=dict(at=(0, -.05, -.4), dist=1.), notes="Seven strands hang up to 2 m down a wall that faces -Y (Unreal: +Y). Stems root 0.1 m behind the wall face. Not a climber: hang it from wall tops, balconies and window boxes.")

def g_vine(seed):
    b = FBuf(); g = np.random.default_rng(seed); L = 2.; zr = .95
    for k, (turns, ph, r0, sg) in enumerate(((3, 0., .0085, 1), (4, 2.1, .006, -1), (2, 4.0, .005, 1))): t = np.linspace(0, 1, 60); a = sg * turns * 2 * np.pi * t + ph; rr = .034 + .008 * np.sin(2 * np.pi * (3 * t) + k) + r0; q = np.stack([t * L, np.cos(a) * rr, zr + np.sin(a) * rr], 1); limb(b, q, r0 * (1 + .12 * np.sin(2 * np.pi * 5 * t)), BARK_OAK, key_seed(seed, k), seg=6, k_sp=5, sp=(.03, .05), rough=0., tip="open", moss=.15); m = 62; u = g.random(m); p = np.stack([np.interp(u, t, q[:, j]) for j in range(3)], 1); o = nrm((p - [0, 0, zr]) * [0, 1, 1] + [0, 0, .010]); ivy_leaves(b, key_seed(seed, "l", k), p, nrm(o + UP * .25), g, (.040, .072), k / 3, .55)
    for k in range(7): x = .15 + k * .28 + g.normal(0, .05); H = g.uniform(.20, .55); sd = -1 if k % 3 else 1; q = path(key_seed(seed, "h", k), [(x, 0, zr), (x + .02, sd * .05, zr - .02), (x + g.normal(0, .06), sd * .055, zr - H * .5), (x + g.normal(0, .09), sd * .05, zr - H)], .05, 9); limb(b, q, np.linspace(.004, .0012, 9), ATLAS, k, seg=3, cell=CELL["stalk_green"], k_sp=99, sp=(.06, .1), sway=(0, .8), phase=k / 7); u = g.uniform(.2, 1, 9); ivy_leaves(b, key_seed(seed, "hl", k), np.stack([np.interp(u, np.linspace(0, 1, 9), q[:, j]) for j in range(3)], 1), np.array([0, sd * 1., 0]), g, (.035, .06), k / 7)
    return res(b, module=(2, 0, 0), connections=[("start", (0, 0, zr), (-1, 0, 0)), ("end", (2, 0, zr), (1, 0, 0))], pivot="start of the rail at ground level; rail axis is y = 0, z = 0.95", view=dict(az=-105, fill=.95, eye=1.2), close=dict(at=(1., -.05, .95), dist=1.), notes="Three stems wind round a rail of up to 6 cm thickness at 0.95 m height, seven shoots hang down. The rail itself is not included. Stems meet at both ends of the 2 m module; for other rail heights move it up or down.")

def g_litter(seed):
    b = FBuf(); g = np.random.default_rng(seed); n = 250; p, a = disc(seed, n, .62, .62); up = nrm(UP + g.normal(0, .22, (n, 3))); z = g.uniform(.002, .022, n) + .016 * np.exp(-(np.hypot(p[:, 0], p[:, 1]) / .35) ** 2) * g.random(n); L = g.uniform(.055, .115, n); half = n // 2; cell = g.choice([CELL["dead_brown"], CELL["dead_tan"], CELL["oak_b"]], n, p=[.55, .38, .07]); d = np.stack([np.cos(g.uniform(0, 6.283, n)), np.sin(g.uniform(0, 6.283, n)), g.uniform(-.03, .12, n)], 1)
    for s, tpl in ((np.s_[:half], LEAF_OAK), (np.s_[half:], LEAF8)): k = len(L[s]); leaves(b, p[s] + UP * z[s][:, None], d[s], up[s], L[s], L[s] * g.uniform(.45, .62, k), cell[s], tpl, g.uniform(-.25, .35, k), UP, .35, g.uniform(0, .5, k), .12, g.random(k), g.random(k), curl=g.uniform(-.05, .28, k))
    q, _ = disc(seed + 5, 14, .5); t = g.uniform(0, 6.28, 14); e = np.stack([np.cos(t), np.sin(t), 0 * t], 1) * g.uniform(.04, .13, 14)[:, None]; spikes(b, q + UP * .008, q + e + UP * .010, .0022, CELL["twig"], .3); b.deform(lambda V: np.c_[V[:, :2], np.maximum(V[:, 2], .0008)]); return res(b, pivot="centre of the patch at ground level", view=dict(GV, eye=.8, fill=.60), close=dict(at=(0, 0, .02), dist=.7), notes="250 curled leaves of two shapes in a loose 1.3 m patch, thinning out to the edge, plus a few twigs. Overlap patches at random angles; no ground plane included.")

def twig(b, seed, c, a, L, r, z=0.):
    g = np.random.default_rng(seed); h = np.array([math.cos(a), math.sin(a), 0]); s = np.array([-h[1], h[0], 0]); q = path(seed, [c, c + h * L * .35 + s * g.normal(0, .04) * L, c + h * L * .7 + s * g.normal(0, .08) * L, c + h * L + s * g.normal(0, .12) * L], .03 * L, 9); rr = np.linspace(r, r * .35, 9); q[:, 2] = z + rr * .9 + g.uniform(0, .02) * np.sin(np.linspace(0, np.pi, 9)); limb(b, q, rr, BARK_OAK, seed, rough=.12, k_sp=5, sp=(.03, .15), tip="dead_tan", base_cap=True, moss=.2, seg=6 if r > .008 else 5)
    for k in range(int(L / .13)): x = g.integers(2, 8); sg = 1 if k % 2 else -1; l = L * g.uniform(.12, .34); v = nrm(h * .8 + s * sg * .75 + UP * g.uniform(0, .25)); limb(b, [q[x], q[x] + v * l * .5, q[x] + v * l], [rr[x] * .6, rr[x] * .4, rr[x] * .15], BARK_OAK, key_seed(seed, k), k_sp=8, sp=(.05, .15))
def g_twigs(seed):
    b = FBuf(); g = np.random.default_rng(seed); p, _ = disc(seed, 21, .55, .6); [twig(b, key_seed(seed, k), p[k], g.uniform(0, 6.283), g.uniform(.14, .55), g.uniform(.003, .010), .012 * (k % 3)) for k in range(21)]; return res(b, pivot="centre of the patch at ground level", view=dict(GV, eye=.8, fill=.60), close=dict(at=(0, 0, .03), dist=.8), notes="21 broken twigs in a loose 1.4 m patch. Companions: two single sticks for hand placement.")
def g_stick(seed, L=.7, r=.013): b = FBuf(); twig(b, seed, np.array([-L / 2, 0, 0]), 0., L, r); return res(b, pivot="middle of the stick at ground level, along X", view=dict(GV, eye=.6, fill=.55), notes="Companion of ORRA-0199, light enough for a physics prop (add a capsule).")

def g_meadow(seed):
    b = FBuf(); g = np.random.default_rng(seed); p, _ = disc(seed, 30, .92, .55)
    for k, q in enumerate(p[:17]): t = FBuf(); tuft(t, key_seed(seed, k), 40, .10, g.uniform(.25, .55), "grass_river" if k % 3 else "grass_coast", .008, .45, 4); b.merge(t.xform(t=q))
    for k, q in enumerate(p[17:21]): t = FBuf(); rosette(t, key_seed(seed, "d", k), 8, .22, .085, "dock", LEAF_LONG, (.35, 1.1), .3, .07, stalkcell="stalk_red"); b.merge(t.xform(t=q))
    for k, q in enumerate(p[21:26]):
        t = FBuf(); T, D, F_ = stalks(t, key_seed(seed, "s", k), 4, .07, (.35, .62)); [flower(t, c[-1], nrm(d + SUN * .4), .016, 6, "petal_cream" if k % 2 else "petal_purple", key_seed(seed, k, j), .3, LEAF4, .35, f) for j, (c, d, f) in enumerate(zip(T, D, F_))]; b.merge(t.xform(t=q))
    for k, q in enumerate(p[26:]): t = FBuf(); n = 9; pp, a = disc(k, n, .06); [limb(t, arc(pp[j], a[j], .05, .15, h_ := g.uniform(.45, .85), 5), [.0035, .003, .0028, .0024, .001], ATLAS, j, seg=4, cell=CELL["reed"], k_sp=99, sp=(.15, .3), sway=(0, .9), phase=j / n) for j in range(n)]; b.merge(t.xform(t=q))
    m = 170; q, a = disc(seed + 9, m, .95, .5); leaves(b, q + UP * g.uniform(.01, .06, m)[:, None], nrm(np.stack([np.cos(a * 7), np.sin(a * 7), g.uniform(.1, .9, m)], 1)), UP, g.uniform(.03, .06, m), g.uniform(.018, .034, m), CELL["creeper"], LEAF8, .3, UP, .5, .35, .1, 0., g.random(m)); return res(b, pivot="centre of the patch at ground level", view=dict(GV, az=-62, eye=1.1, fill=.95), close=dict(at=(0, 0, .25), dist=1.2), notes="Round mixed patch, 2 m wide: 17 grass tufts, four docks, 20 small flowers, rush stems, low leaves. Overlap by a third and turn at random. No ground included; the plants of ORRA-0181 to 0194 can be mixed in.")

import orra_core, orra_dock, dock_list
orra_dock.named(orra_core, dock_list.PARTS)          # parts that hung in the air (named one by one in dock_list.py)
B = FBatch("Batch_007", "Trees, woody vegetation and ground cover", __file__, grid=.5)
def main():
    for n, d, nm, f in ((161, "WindShapedOak", "Wind-shaped coastal oak", coastal_oak), (162, "MatureBroadOak", "Mature broad-canopy oak", broad_oak), (163, "OakSapling", "Young oak sapling", oak_sapling), (164, "TwistedSaltPine", "Twisted salt-tolerant pine", salt_pine), (165, "TallNarrowSpruce", "Tall narrow spruce analogue", spruce), (166, "OrchardTree", "Broadleaf orchard tree", orchard), (167, "PollardStreetTree", "Pollarded street tree", pollard), (168, "LowSpreadingTree", "Low spreading deciduous tree", low_spreader), (169, "StandingSnag", "Long-dead standing snag", snag), (170, "LeaningWillow", "Leaning river willow", willow), (171, "WetlandShrub", "Multi-stem wetland shrub", wetland_shrub), (172, "DwarfConifer", "Dwarf hillside conifer", dwarf_conifer), (173, "PaleShadeTree", "Shade-side pale-bark tree", pale_shade), (174, "SunwardTree", "Sunward asymmetrical canopy tree", sunward), (175, "FruitBranch", "Fruit-bearing branch cluster", fruit_branch), (176, "FallenLog", "Fallen decaying tree trunk", fallen_log), (177, "RootNetwork", "Exposed root network", root_network), (178, "StumpFungi", "Old stump with shelf fungi", stump), (179, "ThinBirch", "Sparse thin birch analogue", birch), (180, "WindbreakHedge_2m", "Dense windbreak hedge module", hedge)):
        B.add(n, d, nm, TREE, f, lod=NANITE)
    for n, d, nm, f in ((181, "CoastalGrass", "Low coastal grass clump", g_coast), (182, "RiverGrass", "Tall river grass clump", g_river), (183, "DryGrassTuft", "Dry sun-facing grass tuft", g_dry), (184, "BroadleafShade", "Broadleaf shade plant", g_shade), (185, "WoodlandFern", "Feathery woodland fern", g_fern), (186, "ReedCluster", "Clustered wetland reeds", g_reeds), (187, "SaltSucculent", "Low salt-tolerant succulent", g_succulent), (188, "FloweringCreeper", "Flowering creeping ground cover", g_creeper), (189, "MossCushions", "Moss cushion cluster", g_moss), (190, "LichenOverlay", "Lichen-covered rock overlay", g_lichen), (191, "DockPlant", "Broad-leaf dock plant", g_dock), (192, "RedWildflowers", "Small red wildflower cluster", g_red), (193, "CreamMeadowTuft", "Cream flower meadow tuft", g_cream), (194, "PurpleHillFlowers", "Purple hillside flower cluster", g_purple), (195, "SpinyShrub", "Spiny shrub silhouette", g_spiny), (196, "WallIvyStrand", "Trailing wall ivy strand", g_ivy), (197, "RailingVine_2m", "Railing climbing vine", g_vine), (198, "LeafLitterPatch", "Leaf litter scatter patch", g_litter), (199, "TwigScatter", "Broken twig scatter set", g_twigs)):
        B.add(n, d, nm, COVER, f, lod=SMALL)
    B.add(199, "TwigScatter_Stick70", "Broken twig scatter set", COVER, g_stick, role="companion", lod=SMALL); B.add(199, "TwigScatter_Stick40", "Broken twig scatter set", COVER, g_stick, role="companion", lod=SMALL, L=.4, r=.008); B.add(200, "WetMeadowPatch", "Mixed wet meadow vegetation patch", COVER, g_meadow, lod=SMALL)
    return B.run()

if __name__ == "__main__": main()
