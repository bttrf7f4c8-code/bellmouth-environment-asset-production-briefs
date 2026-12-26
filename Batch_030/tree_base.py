"""Tree helpers of Batch_030: grown crowns, needles, pollard heads, willow curtains, hedges, dead wood, supports."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from orra_flora import *
import orra_flora as FL
PIV = "centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground"
TV = dict(az=-128, fill=.76); GV = dict(az=-128, fill=.72, eye=1.2)
A = np.array; X, Y, Z = np.eye(3)
def res(b, **k): v = dict(k.pop("view", {})); v.setdefault("ground_z", 0. if v.get("ground", True) else None); return dict(buf=b, pivot=k.pop("pivot", PIV), sharp=k.pop("sharp", 60.), view=v, **k)

def path(seed, pts, wob=.04, n=None):
    """Smooth line through pts, sampled densely, with a little irregularity."""
    p = np.asarray(pts, float); q = crom(p, 6); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; m = n or max(4, int(s[-1] / .22)); t = np.linspace(0, s[-1], m); q = np.stack([np.interp(t, s, q[:, k]) for k in range(3)], 1); w = np.sin(np.pi * np.linspace(0, 1, m))[:, None]
    return q + w * np.stack([noise3(q * .9 + seed % 91 + 7 * k, k) for k in range(3)], 1) * wob

def pick(P, par, r, seed, n, rmax, crown, minz=-9., power=1.0):
    """n leafing places on thin wood, more of them near the outside of the crown."""
    g = np.random.default_rng(seed); c, R = crown; q = np.linalg.norm((P - c) / np.asarray(R), axis=1); i = np.nonzero((r < rmax) & (par >= 0) & (P[:, 2] > minz))[0]; w = np.clip(q[i], .15, 1.3) ** power; i = g.choice(i, n, p=w / w.sum()); f = g.random(n)[:, None]; p = P[i] * f + P[par[i]] * (1 - f); t = nrm(P[i] - P[par[i]]); return p, t, i, np.clip(1.05 - q[i], .02, .75), g

def crown_tree(seed, root, R0, env, box, natt, D, crown, leaf, nsprig, nleaf, L, W, cells, bark=BARK_OAK, bias=(0, 0, .06), e=2.35, di=2.6, dk=.42, tipr=.0045, rleaf=.02, wig=.05, gap=0., moss=.45, roots=6, flare=.65, spr=.26, inertia=.35, jitter=.14, hang=0., droop=.14, outw=.55, probs=None, rough=.07, relax_it=3, minr=0., light=.25, spread=.85, wet=0., stem=.0045, lobes=5, reach=2.7, shape=None, att=None, twigs=True):
    """Grown broadleaf tree: colonised skeleton, pipe-model thickness, leafy sprigs on all thin wood."""
    b = FBuf(); Q = cloud(seed, natt, env, *box, gap=gap); Q = Q if att is None else np.concatenate([Q, att]); P, par = grow(seed + 1, Q, root, D, di, dk, bias, inertia, jitter); r = radii(par, tipr, R0, e); k = len(root); r[:k] = np.maximum(r[:k], np.interp(np.arange(k), [0, k - 1], [R0, R0 * .55]) if k > 4 else 0); P = relax(P, par, relax_it, k // 2)
    w = np.clip((P[:, 2] - .5) / 1.5, 0, 1)[:, None]; P = P + w * wig * np.stack([noise3(P * 1.3 + 11 * j, seed % 997 + j) for j in range(3)], 1)
    st, sw, ph = wood(b, P, par, r, bark, seed + 2, moss, shape or root_flare(flare, .34 * (R0 / .3) ** .5, lobes, seed % 7, -float(root[0][2])), rough=rough, min_r=minr, wet=wet)
    if roots: surface_roots(b, R0, seed + 3, roots, R0 * reach, bark, moss)
    p, t, i, sh, g = pick(P, par, r, seed + 4, nsprig, rleaf, crown); out = nrm((p - crown[0]) / np.asarray(crown[1]) ** 2); d = nrm(t * .55 + out * outw + g.normal(0, .42, (nsprig, 3)) + UP * .12)
    sprigs(b, p, d, nleaf, spr, L, W, cells, seed + 5, crown, leaf, sh, np.clip(sw[i] + .05, 0, .78), ph[i], light=light, droop=droop, hang=hang, probs=probs, spread=spread, stem=stem); H = [h for q in st[:14] for h in hulls(P, r, q, max(.07, R0 * .30), 1.2)]
    return b, H, P, par, r, st

def leader_tree(seed, H, R0, trunk, env, box, natt, D, crown, leaf, nsprig, nleaf, L, W, cells, bark, **k):
    return crown_tree(seed, trunk, R0, env, box, natt, D, crown, leaf, nsprig, nleaf, L, W, cells, bark=bark, **k)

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

def tuft(b, seed, n, R, H, cell="grass_coast", w=.006, tilt=.5, seg=3): g = np.random.default_rng(seed); p, a = disc(seed, n, R); blades(b, p - UP * .01, a + g.normal(0, .6, n), g.uniform(.03, tilt, n), g.uniform(.3, 1.3, n), g.uniform(.5, 1.1, n) * H, g.uniform(.7, 1.3, n) * w, CELL[cell], seed + 1, seg)

def rosette(b, seed, n, L, W, cell, tpl, tilt, bend, stem=.0, rows=6, center=(0, 0, 0), crown=None, cup=0., stalkcell="stalk_green", droop=.35, jitter=.18, sizes=(.7, 1.1), shade=.25):
    """Leaves from one root on curved stalks."""
    g = np.random.default_rng(seed); c0 = np.asarray(center, float); pos, d, u, ln = [], [], [], []
    for k in range(n):
        a = k * GOLD + g.normal(0, jitter); f = k / max(n - 1, 1); th = np.interp(f, [0, 1], tilt) + g.normal(0, .06); sz = np.interp(f, [0, 1], sizes[::-1]) * g.uniform(.85, 1.12); S = stem * sz; h = np.array([math.cos(a), math.sin(a), 0]); q = arc(c0 + h * .012, a, th, bend, S, 5) if S > .02 else np.array([c0 + h * .01] * 2)
        if S > .02: limb(b, q, np.linspace(.0045, .0030, 5) * (W / .12) ** .5, ATLAS, key_seed(seed, k), seg=4, cell=CELL[stalkcell], k_sp=99, sp=(.10, .2), sway=(0, .5), phase=k / n); t = th + bend
        else: t = th
        pos.append(q[-1]); d.append(h * math.sin(t + .25) + UP * math.cos(t + .25)); u.append(UP * math.sin(t + .25) - h * math.cos(t + .25)); ln.append(sz)
    ln = np.array(ln); leaves(b, np.array(pos), np.array(d), np.array(u), L * ln, W * ln, CELL[cell], tpl, droop * g.uniform(.7, 1.3, n), np.array(d) * .3 + UP, .35, shade * (1 - np.linspace(1, 0, n) * .6), .45, np.arange(n) / n, g.random(n), curl=cup); return np.array(pos)

def stalks(b, seed, n, R, H, cell="stalk_green", r=.0016, tilt=.25, bend=.3):
    """n flower stalks; returns top points, directions and phases."""
    g = np.random.default_rng(seed); p, a = disc(seed, n, R); T, D, PH = [], [], []
    for k in range(n): c = arc(p[k], a[k] + g.normal(0, .5), g.uniform(0, tilt), g.uniform(-.1, bend), g.uniform(*H), 6); f = g.random(); limb(b, c, np.linspace(r, r * .6, 6), ATLAS, key_seed(seed, k), seg=3, cell=CELL[cell], k_sp=99, sp=(.07, .15), sway=(0, .85), phase=f); T.append(c); D.append(nrm(c[-1] - c[-2])); PH.append(f)
    return T, D, PH

def flower(b, c, up, R, n, cell, seed, eye=.25, tpl=LEAF8, cup=.45, phase=0., wide=.75, droop=.3):
    """Simple open flower: n petals round an ochre eye."""
    g = np.random.default_rng(seed); up = nrm(np.asarray(up, float)); x = nrm(np.cross(up, [.2, .9, .1])); y = np.cross(up, x); a = np.arange(n) * 2 * np.pi / n + g.uniform(0, 6); o = x * np.cos(a)[:, None] + y * np.sin(a)[:, None]; leaves(b, c + o * R * .10, nrm(o + up * cup), nrm(up - o * cup), R * g.uniform(.9, 1.08, n), R * wide, CELL[cell], tpl, droop, up, .4, .02, .85, phase, np.full(n, g.random())); ball(b, c + up * R * .10, R * eye, "flower_eye", seed, 1, .6, 0, phase, .85)


# =====================================================================================
# GENERAL FORMS (parameters instead of one fixed tree)
# =====================================================================================
def at_z(T, z): return A([np.interp(z, T[:, 2], T[:, j]) for j in range(3)])
def on(T, x): return A([np.interp(x, np.linspace(0, 1, len(T)), T[:, j]) for j in range(3)])
def unit(a, up=0.): return A([math.cos(a), math.sin(a), up])
def post(b, p0, p1, r0, r1, seed, mat=TIMBER, pointed=False):
    """Round stake or prop with a sawn top."""
    limb(b, path(seed, [p0, (A(p0, float) + A(p1, float)) / 2, p1], .012, 9), np.linspace(r0, r1, 9), mat, seed, rough=.08, tip="point" if pointed else "rings", moss=.25, grime=.45, k_sp=1.6)
def rope_turns(b, c, ax, r, n, seed, t=.007):
    """Rope wound n times round a round thing."""
    ax = nrm(A(ax, float)); x = nrm(np.cross(ax, [0, 1., 0] if abs(ax[1]) < .9 else [1., 0, 0])); y = np.cross(ax, x); a = np.linspace(0, n * 2 * np.pi, n * 12 + 1); limb(b, A(c, float) + (x * np.cos(a)[:, None] + y * np.sin(a)[:, None]) * (r + t * .8) + ax * ((a / a[-1] - .5) * n * t * 2.05)[:, None], t, ATLAS, seed, seg=5, cell=CELL["dead_tan"], k_sp=2.2, sp=(.01, .05))
def thorn_knots(b, T, R, seed, n, z=(.4, 3.), k=(.10, .22)):
    """Old healed branch wounds on a trunk."""
    g = np.random.default_rng(seed)
    for i in range(n): zz = g.uniform(*z); c = at_z(T, zz); a = g.uniform(0, 6.283); r = np.interp(zz, T[:, 2], R); s = g.uniform(*k); blob(b, c + unit(a) * r * .82, (s, s, s * 1.15), BARK_OAK, key_seed(seed, i), 3, .28, 2., moss=.45, grime=.55)
def dead_limb(b, p0, v, L, r, seed, mat=TIMBER, forks=3, up=.25, moss=.1, stub=False):
    """Bare grey limb with a torn end and side forks."""
    g = np.random.default_rng(seed); v = nrm(A(v, float)); p = path(seed, [p0, p0 + v * L * .35 + UP * up * L * .10, p0 + v * L * .7 + UP * up * L * .32, p0 + v * L + UP * up * L * .7], .10 * min(1, L), 11); rr = np.linspace(r, r * (.55 if stub else .22), 11); limb(b, p, rr, mat, seed, rough=.10, tip="dead_brown", moss=moss, sway=(0, .06)); splinters(b, p[-1], rr[-1], p[-1] - p[-2], seed + 1, 5, (.04, min(.25, .2 * L)))
    for q in range(forks): x = int(g.integers(3, 9)); w = nrm(g.normal(size=3) * [1, 1, .6] + UP * .5 + v * .6); l = L * g.uniform(.22, .48); limb(b, path(key_seed(seed, q), [p[x], p[x] + w * l * .5, p[x] + w * l + UP * .12 * l], .06 * l, 7), np.linspace(rr[x] * .62, .005, 7), mat, key_seed(seed, "f", q), rough=.08, sway=(.02, .18))
    return p

def pine(seed, trunk, R0, pads, dens, D, ntuft, nn=24, L=.165, W=.0125, zmin=2.6, roots=(6, .75, 0.), flare=.55, moss=.25, r1=None, di=3.2, dk=.24, extra=(), hullr=.075):
    """Pine with flat needle pads. pads = [(centre, radii)]."""
    b = FBuf(); root = path(seed, trunk, .06); Q = np.concatenate([cloud(seed + k, max(30, int(dens * R[0] * R[1])), ellipsoid(c, R), np.subtract(c, R), np.add(c, R)) for k, (c, R) in enumerate(pads)] + [A(e, float) for e in extra]); P, par = grow(seed + 9, Q, root, D, di, dk, (.02, 0, .05), .32, .16); r = radii(par, .006, R0, 2.5); k = len(root); r[:k] = np.maximum(r[:k], np.linspace(R0, R0 * .6 if r1 is None else r1, k)); P = relax(P, par, 3, 5); P = P + np.clip(P[:, 2:] / 3, 0, 1) * .10 * np.stack([noise3(P * 1.6 + 11 * j, 77 + j) for j in range(3)], 1)
    st, sw, ph = wood(b, P, par, r, BARK_PINE, seed + 2, moss, root_flare(flare, .3 * (R0 / .2) ** .5, 4, 1., -float(root[0][2])), rough=.10); surface_roots(b, R0, seed + 3, roots[0], roots[1], BARK_PINE, .2, roots[2]); c0 = A([c for c, _ in pads], float); r0 = A([R for _, R in pads], float); g = np.random.default_rng(seed + 4); tip = np.nonzero((r < max(.019, R0 * .07)) & (P[:, 2] > zmin) & (par >= 0))[0]; i = g.choice(tip, ntuft, replace=len(tip) < ntuft); own = (np.linalg.norm((P[i][:, None] - c0[None]) / r0[None], axis=2)).argmin(1); t = nrm(P[i] - P[par[i]]); d = nrm(t * .5 + UP * .75 + g.normal(0, .30, (len(i), 3))); rel = (P[i] - c0[own])[:, 2] / r0[own][:, 2]
    needles(b, P[i] + g.normal(0, .03, (len(i), 3)), d, nn, L, W, "needle_pine", seed + 5, spread=1., crown=(c0[own] - [0, 0, .7], (1.6, 1.6, .9)), shade=np.clip(.42 - rel * .42, .02, .7), sway=np.clip(sw[i], 0, .8), phase=ph[i]); return b, [h for q in st[:10] for h in hulls(P, r, q, hullr, .9)], P, par, r, st

def spruce_form(b, seed, H, R0, reach, z0, trunk=None, m0=6, gap=.30, sag=.62, lift=.34, ntw=.070, nl=.088, nw=.0165, nn=32, pw=.82, base=(0, 0, 0), roots=True, moss=.45, tier=.10):
    """Whorled conifer added to b. reach = longest branch, z0 = lowest whorl. Returns trunk and radii."""
    g = np.random.default_rng(seed); trunk = path(seed, trunk or [(0, 0, -.3), (.03, 0, H * .26), (.05, .06, H * .6), (.02, .03, H)], .05, 40); tr = np.interp(trunk[:, 2], [trunk[0, 2], max(0, trunk[0, 2] + .3), H], [R0, R0, .008]); limb(b, trunk, tr, BARK_PINE, seed, root_flare(.6, .28 * (R0 / .2) ** .5, 5, 2, .3) if roots else None, moss=moss, sway=(0, .6), rough=.05); zc = z0; pos, dr, ln, sh, sw, ph = [], [], [], [], [], []; k = 0; BR = []
    if roots: surface_roots(b, R0, seed + 1, 6, .4 + R0, BARK_PINE, .4)
    while zc < H - .25:
        f = (zc - z0) / (H - z0); L0 = reach * (1 - f) ** pw * (.62 + .38 * sstep(0, tier, f)) + .10; m = m0 if f < .75 else max(4, m0 - 1); a0 = k * 1.13
        for q in range(m):
            a = a0 + q * 6.283 / m + g.normal(0, .13); L = L0 * g.uniform(.74, 1.12) * (1.10 if math.cos(a) > .3 else .95); z = zc + g.uniform(-.09, .09); c = at_z(trunk, z); s = np.linspace(0, 1, 7); h = unit(a); dz = (.18 - sag * (1 - f) ** .6) * s + lift * (1 - f) ** .6 * s ** 2.6; p = c + h * (s * L)[:, None] + UP * (dz * L)[:, None]; p[:, 2] = np.maximum(p[:, 2], .05 + .03 * np.sin(s * 9 + k)); rb = .0085 + .013 * L * (1 - .3 * f); pf = g.random(); limb(b, p, np.linspace(rb, .004, 7), BARK_PINE, key_seed(seed, k, q), sway=(.05, .45), phase=pf, k_sp=9, sp=(.12, .5)); side = A([-h[1], h[0], 0]); nt = max(4, int(L / ntw)); BR.append((p, pf, f))
            for u in range(nt): x = (u + .7) / nt; c2 = on(p, x); sg = 1 if u % 2 else -1; tw = .40 * L0 ** .5 * (1 - x) ** .7 + .10; pos.append(c2); dr.append(h * (.62 + .5 * x) + side * sg * (.85 - .5 * x) + UP * g.uniform(-.34, .02)); ln.append(tw * g.uniform(.75, 1.1)); sh.append(.62 * (1 - x) + .04); sw.append(.25 + .35 * x); ph.append(pf)
            pos.append(p[-2]); dr.append(p[-1] - p[-2] + UP * .05); ln.append(.24); sh.append(.04); sw.append(.6); ph.append(pf)
        zc += gap * (1 - .35 * f); k += 1
    pos.append(trunk[-1] - UP * .3); dr.append(UP); ln.append(.42); sh.append(.02); sw.append(.7); ph.append(.5); pos, dr, ln = A(pos), nrm(A(dr)), A(ln); spikes(b, pos, pos + dr * ln[:, None], .0045, CELL["twig"], .4, A(sw), A(ph), seed + 5); needles(b, pos, dr, nn, nl, nw, "needle_spruce", seed + 6, along=ln, spread=.9, crown=((0, 0, H * .38), (1.5, 1.5, 7.)), shade=A(sh), sway=A(sw), phase=A(ph), lift=.12); return trunk, tr, BR, len(pos)

def pollard_form(seed, trunk, R0, R1, heads, nshoot, sl, sr, leafL=.125, nsp=11, spr=.16, lean=.95, knob=.17, cells=("orchard", "shrub"), flare=.45, roots=(5, .36), cr=None, sp_leaf=.115, bow=.16, kr=.34):
    """Pruned street tree. heads = [(angle, reach, rise)]; reach 0 = head on the trunk itself."""
    b = FBuf(); g = np.random.default_rng(seed); T = path(seed, trunk, .03); R = np.linspace(R0, R1, len(T)); limb(b, T, R, BARK_OAK, seed, root_flare(flare, .22 * (R0 / .18) ** .5, 5, 1, .3), moss=.45, rough=.09, tip="open"); surface_roots(b, R0, seed + 1, roots[0], roots[1], BARK_OAK, .4); pos, d, ph, sh = [], [], [], []; top = T[-1]
    for k, (a, L, up) in enumerate(heads):
        h = unit(a) if L else A([.1, .05, 0]); e = top + h * L + UP * up; w = R1 * (.62 if L else .95)
        if L: limb(b, A([top - UP * R1 * 1.2, top + h * L * .35 + UP * .10, top + h * L * .75 + UP * up * .45, e]), [w, w * .82, w * .72, w * .80], BARK_OAK, key_seed(seed, k), moss=.4, rough=.14, k_sp=1.4, tip="open")
        kb = knob * (1 if L else 1.15); blob(b, e, (kb, kb * .95, kb * .8), BARK_OAK, key_seed(seed, "k", k), 3, kr, 2.2, moss=.35, grime=.5); pf = g.random()
        for q in range(nshoot):
            v = nrm(g.normal(size=3) * [1, 1, .5] + UP * lean + h * .35); s = g.uniform(*sl); p0 = e + v * kb * .6; t = np.linspace(0, 1, 5); pp = p0 + v * (t * s)[:, None] + (UP * bow + h * .05) * (t ** 2 * s)[:, None]; limb(b, pp, np.linspace(sr, .004, 5), BARK_OAK, key_seed(seed, k, q), moss=0, sway=(.1, .6), phase=pf, k_sp=12 if sr < .02 else 6, sp=(.2, .4)); m = int(s / sp_leaf)
            for u in range(m): x = (u + 1.2) / (m + .6); pos.append(on(pp, x)); d.append(nrm(v * .5 + g.normal(0, .55, 3))); ph.append(pf); sh.append(.55 * (1 - x))
    c = cr or (top + UP * .8, A([1.7, 1.7, 1.5])); sprigs(b, A(pos), A(d), nsp, spr, leafL, leafL * .72, cells, seed + 4, c, LEAF2, A(sh), .6, A(ph), droop=.2); return b, hulls(T, R, np.arange(len(T)), .05, 1.6), T, R

def willow_form(seed, trunk, R0, R1, c, R, natt, D, ncur, drop, floor, dk=.42, di=2.8, zmin=3., shell=.2, ninner=520, leafL=.125, lsp=.048, qmin=.55, zcur=None, bias=(0, 0, .12), roots=(7, .95), shape=None, att=None):
    """Willow with a hanging curtain. drop = length range, floor = how far above the ground the ends stay."""
    b = FBuf(); c, R = A(c, float), A(R, float); root = path(seed, trunk, .05); Q = cloud(seed, natt, ellipsoid(c, R, zmin, shell), c - R, c + R, .7); Q = Q if att is None else np.concatenate([Q, att]); P, par = grow(seed + 1, Q, root, D, di, dk, bias, .35, .15); r = radii(par, .006, R0, 2.5); k = len(root); r[:k] = np.maximum(r[:k], np.linspace(R0, R1, k)); P = relax(P, par, 3, 6); st, sw, ph = wood(b, P, par, r, BARK_OAK, seed + 2, .6, shape or root_flare(.6, .35 * (R0 / .3) ** .5, 5, 1, -float(root[0][2])), rough=.10); surface_roots(b, R0, seed + 3, roots[0], roots[1], BARK_OAK, .6); g = np.random.default_rng(seed + 4); q = np.linalg.norm((P - c) / R, axis=1); i = g.choice(np.nonzero((r < max(.016, R0 * .05)) & (q > qmin) & (P[:, 2] > (zcur or zmin + .3)))[0], ncur); pos, d, sh, w, pf = [], [], [], [], []; o = nrm((P[i] - c) * [1, 1, .4])
    for j, n in enumerate(i):
        L = max(.25, min(g.uniform(*drop), P[n, 2] - g.uniform(*floor))); t = np.linspace(0, 1, 7); reach = g.uniform(.22, .55) * min(1, R[0] / 2.5); s_ = g.normal(0, .10, 3); p = P[n] + o[j] * (reach * (1 - np.exp(-t * 3.2)))[:, None] + UP * (.16 * np.sin(np.clip(t * 5, 0, np.pi)) - L * t ** 1.25)[:, None] + s_ * (t ** 2)[:, None] * L; f = g.random(); limb(b, p, np.linspace(.0065, .0022, 7), ATLAS, key_seed(seed, j), seg=3, sway=(.45, .95), phase=f, k_sp=60, sp=(.25, .45), cell=CELL["stalk_green"]); m = max(3, int(L / lsp)); x = (np.arange(m) + .8) / (m + .2); pp = np.stack([np.interp(x, t, p[:, a]) for a in range(3)], 1); tt = nrm(np.gradient(pp, axis=0)); a = np.arange(m) * GOLD + f * 6; rad = np.stack([np.cos(a), np.sin(a), 0 * a], 1); pos.append(pp); d.append(nrm(tt * .85 + rad * .55)); sh.append(np.clip(.40 - .4 * x, 0, 1)); w.append(.45 + .33 * x); pf.append(np.full(m, f))
    pos, d = np.concatenate(pos), np.concatenate(d); n = len(pos); rn = g.uniform(.75, 1.2, n); leaves(b, pos, d, nrm((pos - c) * [1, 1, .3] + UP * .7 + g.normal(0, .4, (n, 3))), leafL * rn, leafL * .168 * rn, g.choice([CELL["willow"], CELL["birch"]], n, p=[.85, .15]), LEAF2, .10, nrm((pos - c) * [1, 1, .4]), .6, np.concatenate(sh), np.concatenate(w), np.concatenate(pf), g.random(n)); p, t, i2, sh2, g2 = pick(P, par, r, seed + 6, ninner, max(.02, R0 * .06), (c, R)); sprigs(b, p, nrm(t + g2.normal(0, .4, p.shape)), 15, .34, leafL * .92, leafL * .168, ("willow",), seed + 7, (c, R), LEAF2, sh2, .55, ph[i2], hang=.9); return b, [h for q in st[:8] for h in hulls(P, r, q, .10, 1.1)], P, par, r, st

def hedge_form(seed, W_, z0, H, ns, ne, stems, leafL=.068, e=.42, lump=.10, stem_r=.034, over=0, laid=False):
    """2 m hedge module along X: leaf shell between z0 and H, half depth W_, dark core inside. over = loose shoots on top; laid = slanting cut stems."""
    b = FBuf(); g = np.random.default_rng(seed); zc, hz = (z0 + H) / 2 - (H - z0) * .06, (H - z0) * .5
    prof = lambda a, e_: (np.sign(np.cos(a)) * np.abs(np.cos(a)) ** e_, np.where(np.sin(a) > 0, np.abs(np.sin(a)) ** e_, np.sin(a) * 2.6))
    def shell(n, k): r = np.random.default_rng(k); x = r.uniform(0, 2, n); t = np.linspace(-.38, np.pi + .38, 4001); ty, tz = prof(t, e); al = np.r_[0, np.cumsum(np.hypot(np.diff(ty * W_), np.diff(tz * hz)))]; a = np.interp((np.arange(n) + r.random(n)) / n * al[-1], al, t); y, z = prof(a, e); nz = 1 + lump * pnoise_xy(x, a, 2., 3, 61, 2) + lump * .5 * pnoise_xy(x, a, 2., 8, 62, 1); return np.stack([x, y * W_ * nz, zc + z * hz * nz], 1), nrm(np.stack([0 * x, np.sign(y) * np.abs(y) ** 3 + .001, np.clip(z, -.2, 1) ** 3], 1))
    x = np.linspace(.11, 1.89, 13); a = np.linspace(-.38, np.pi + .38, 15); XX, AA = np.meshgrid(x, a, indexing="ij"); cy, cz = prof(AA, .45); V = np.stack([XX, cy * W_ * .74, zc - .02 + cz * hz * .78], -1).reshape(-1, 3); I = np.arange(13 * 15).reshape(13, 15); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); b.add(V, F, cell_uv(CELL["dark_core"], np.zeros(F.shape) + A([[.2, .8, .8, .2]]), A([[-.4, -.4, .4, .4]])), [0, 0, .9, .4], ATLAS)
    for x0, w in ((0, 1), (2, -1)): m0 = len(a); ring = V[I[0 if x0 == 0 else -1]]; f = A([[m0, j, j + 1][::w] for j in range(m0 - 1)] + [[m0, m0 - 1, 0][::w]]); b.add(np.r_[ring, [ring.mean(0)]], f[:, ::-1], cell_uv(CELL["dark_core"], np.full(f.shape, .5), np.full(f.shape, 0.)), [0, 0, .9, .4], ATLAS)
    f = A([I[0, 0], I[0, -1], I[-1, -1], I[-1, 0]]); b.add(V[f], A([[0, 1, 2, 3]]), cell_uv(CELL["dark_core"], A([[.2, .2, .8, .8]]), A([[-.4, .4, .4, -.4]])), [0, 0, 1., .4], ATLAS)                                   # closed underside
    for k in range(stems):
        x0 = (k + .5) * 2 / stems
        if laid: p = path(key_seed(seed, k), [(x0 - .30, g.normal(0, W_ * .3), -.12), (x0 - .26, 0, .16), (x0 + .16, g.normal(0, .06), .58), (min(1.96, x0 + .62), g.normal(0, .08), z0 + (H - z0) * .35)], .05, 11); p[:, 0] = np.clip(p[:, 0], .06, 1.94); limb(b, p, np.linspace(stem_r, stem_r * .45, 11), BARK_OAK, key_seed(seed, "s", k), moss=.6, rough=.16); [splinters(b, p[2] + (-.02, 0, .03), stem_r * .8, (.25, 0, 1.), key_seed(seed, "c", k), 6, (.03, .10))]
        else: limb(b, path(key_seed(seed, k), [(x0, g.normal(0, .05), -.12), (x0, 0, z0 * .6 + .02), (x0 + g.normal(0, .05), 0, zc + hz * .2)], .04, 7), np.linspace(stem_r, stem_r * .55, 7), BARK_OAK, key_seed(seed, "s", k), moss=.5, rough=.12)
    p, o = shell(ns, seed + 1); r9 = np.random.default_rng(seed + 9)
    for x0, w in ((.03, -1), (1.97, 1)): n_ = ne; p = np.r_[p, np.stack([np.full(n_, x0), r9.uniform(-W_ * .84, W_ * .84, n_), r9.uniform(z0 + .02, H - .08, n_)], 1)]; o = np.r_[o, np.tile([w, 0., .05], (n_, 1))]
    k_ = leafL / .068; d = nrm(o + g.normal(0, .5, p.shape) + UP * .25); pos = p - o * (g.uniform(.03, .13, len(p)) * min(1, W_ / .4))[:, None]; r = np.random.default_rng(seed + 2); n, m = 12, len(p); q = (np.arange(n) + .6) / n; X1 = nrm(np.cross(d, r.normal(size=(m, 3)))); Y1 = np.cross(d, X1); an = r.uniform(0, 6.28, (m, 1)) + np.arange(n) * GOLD; rad = X1[:, None] * np.cos(an)[..., None] + Y1[:, None] * np.sin(an)[..., None]; P = pos[:, None] + d[:, None] * (q * .13 * k_)[None, :, None]; sz = r.uniform(.7, 1.2, m * n); shd = np.repeat(np.clip(.55 - .52 * (p[:, 2] - z0) / (H - z0), .05, .7), n) * r.uniform(.6, 1.3, m * n)
    spikes(b, pos, pos + d * .13 * k_, .003, CELL["twig"], .5, .2, p[:, 0] * .5, seed); leaves(b, P.reshape(-1, 3), nrm(d[:, None] * .7 + rad * .8).reshape(-1, 3), nrm(o[:, None] + UP * .35 + r.normal(0, .35, (m, n, 3))).reshape(-1, 3), leafL * sz, leafL * .63 * sz, np.where(r.random(m * n) < .93, CELL["hedge"], CELL["shrub"]), LEAF2, .1, np.repeat(o + UP * .25, n, 0), .55, shd, .25, np.repeat(p[:, 0] * .5, n), r.random(m * n))
    if over:                                                                    # summer shoots that stand above the last cut
        q0 = np.stack([g.uniform(.05, 1.95, over), g.uniform(-W_ * .8, W_ * .8, over), np.full(over, H - .12)], 1); L = g.uniform(.25, .75, over); dd = nrm(UP + g.normal(0, .22, (over, 3))); f = g.random(over); spikes(b, q0, q0 + dd * L[:, None], .0035, CELL["twig"], .3, .45, f, seed + 8); k2 = 5; pp = (q0[:, None] + dd[:, None] * (L[:, None] * ((np.arange(k2) + .8) / k2)[None])[..., None]).reshape(-1, 3); sprigs(b, pp, np.repeat(dd, k2, 0) + g.normal(0, .5, (over * k2, 3)), 7, .10, leafL * 1.05, leafL * .66, ("hedge", "shrub"), seed + 7, ((1., 0, zc), (1.2, W_ + .2, hz + .5)), LEAF2, .08, .5, np.repeat(f, k2), stem=.002)
    return b
