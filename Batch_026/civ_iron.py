"""Shared parts of the vehicle set: gear for boats, track helpers, cargo, and the materials of Batch_024 (dark green iron, hull paints, varnish, tanned sail, awning cloth).

Boats: +X is the bow, z = 0 is the waterline. Land vehicles: +X is forward, z = 0 is the ground. Track: +X along the rails."""
import json, math, os, sys
import numpy as np
import orra_core as core
from orra_core import *
from orra_core import finish, fbm, sstep, mix, ramp, col, worley, warp, register_material
from orra_flora import *
from orra_props import *
from orra_plants import *
from orra_plants import path
from orra_fittings import *
from orra_fittings import painted, canvas
from orra_rooms import *
from orra_textiles import *
from orra_textiles import vcol
from orra_cargo import *
from orra_vehicle import *
CAT = "Lighting and street furniture"
VV = dict(az=-122, eye=1.65, fill=.80)
TM = dict(step=(.16, .06, .06), r=.007, amp=.0014, chips=.004, grime=.65)                 # sound cart timber
OFF, ZF, RC, TURN = (GAUGE + .046) / 2, RTOP - .0823, 12.0, math.radians(22.5)
RV = dict(az=-128, eye=2.3, fill=.62)

# ---------------------------------------------------------------- materials
def tex_iron_green(out, n=1024):
    """Many coats of dark green oil paint on rolled iron: soft brush relief, chalked patches, chips down to rust with brown run-off."""
    lo, mid, fine = fbm(n, 3, 3, 5, 611), fbm(n, 14, 14, 5, 612, .6), fbm(n, 160, 160, 2, 613); br = fbm(n, 6, 90, 3, 614); zone = sstep(.02, .55, fbm(n, 4, 5, 4, 617) + .35 * mid)      # chips gather in a few worn zones
    flake = fbm(n, 26, 26, 5, 618, .72); small = fbm(n, 74, 74, 3, 619, .7); chip = np.clip(sstep(.0, .035, flake - .62 + .50 * zone) + .9 * sstep(.0, .05, small - .74 + .34 * zone), 0, 1)
    halo = np.clip(core.blur(chip.astype(np.float32), 7) * 1.4, 0, 1) * (1 - chip); run = np.clip(core.blur(np.roll(chip, 26, 0).astype(np.float32), 20) * 1.5, 0, 1) * (1 - chip)
    green = ramp(np.clip(.5 + .42 * lo + .22 * mid + .10 * br, 0, 1), [(0, (.150, .215, .190)), (.45, (.196, .280, .246)), (.8, (.252, .345, .302)), (1, (.330, .420, .368))])
    green = mix(green, col(.440, .505, .450), sstep(.25, .85, fbm(n, 5, 6, 5, 616) + .25 * fine) * .38); green = mix(green, col(.27, .205, .145), np.clip(halo * .55 + run * .35, 0, .60))
    rust = ramp(np.clip(.5 + .6 * mid + .5 * fine + .3 * small, 0, 1), [(0, (.150, .100, .075)), (.5, (.262, .168, .115)), (1, (.385, .260, .170))])
    finish(out, "IronPaintGreen", 1.0, mix(green, rust, chip), (1 - chip) * .42 + br * .07 + mid * .12 + fine * (.05 + .30 * chip), .40 + .10 * lo + .42 * chip + .16 * halo + .04 * fine, 0. * lo, ao_px=(2, 5))
def tex_varnish(out, n=1024):
    """Varnished cabin timber, warm red-brown, grain along U, duller where the sun has eaten the varnish, 1 m."""
    dv = (fbm(n, 2, 4, 3, 2401) * .020).astype(np.float32); g = warp(fbm(n, 2, 46, 4, 2402, .6), 0, dv); f = warp(fbm(n, 3, 210, 2, 2403), 0, dv); lo, mid = fbm(n, 3, 4, 5, 2404), fbm(n, 9, 26, 5, 2405); t = np.clip(.50 + .30 * g + .20 * f + .22 * lo, 0, 1); rgb = ramp(t, [(0, (.150, .066, .036)), (.5, (.330, .160, .082)), (1, (.500, .275, .145))]); dull = sstep(.22, .55, lo * .8 + mid * .5)
    finish(out, "TimberVarnished", 1., mix(rgb, col(.46, .33, .22), dull * .45), g * .22 + f * .12, .26 + .34 * dull + .05 * mid, ao_px=(2, 5))
def tex_sail(out, n=1024):
    """Sailcloth tanned red-brown, 1 m."""
    w, lo, mid, fine = canvas(n, 2411); t = np.clip(.52 + .30 * lo + .22 * mid + .10 * fine, 0, 1); rgb = ramp(t, [(0, (.190, .070, .050)), (.5, (.330, .135, .095)), (1, (.470, .240, .180))]) * (.88 + .14 * w)[..., None]; finish(out, "SailTanned", 1., rgb, w * .22 + mid * .22, .90 + .04 * fine, ao_px=(2, 4))
def tex_awning(out, n=1024):
    """Awning cloth with broad stripes along U in faded yellow and cream, 1 m."""
    w, lo, mid, fine = canvas(n, 2421); v = (np.arange(n)[:, None] / n * 4 + mid * .006) % 1; k = sstep(.49, .505, v) * sstep(1., .985, v) + sstep(.0, .012, v) * 0; a = ramp(np.clip(.55 + .3 * lo + .2 * mid, 0, 1), [(0, (.60, .555, .455)), (1, (.80, .765, .675))]); b_ = ramp(np.clip(.5 + .3 * lo + .25 * mid, 0, 1), [(0, (.560, .345, .080)), (1, (.780, .555, .200))]); st = sstep(.20, .5, fbm(n, 5, 5, 5, 2425))
    finish(out, "AwningStriped", 1., mix(mix(a, b_, k), col(.36, .30, .21), st * .25) * (.90 + .12 * w)[..., None], w * .22 + mid * .2, .90 + .04 * fine, ao_px=(2, 4))
GIRON = register_material("M_BM_IronPaintGreen", 1., tex_iron_green)
VARN = register_material("M_BM_TimberVarnished", 1., tex_varnish); SAIL = register_material("M_BM_SailTanned", 1., tex_sail); AWN = register_material("M_BM_AwningStriped", 1., tex_awning)
HULLG = register_material("M_BM_PaintHullGreen", 1., painted("PaintHullGreen", 2431, [(0, (.026, .058, .046)), (.5, (.050, .098, .076)), (1, (.105, .170, .135))], .43))
HULLB = register_material("M_BM_PaintHullBlack", 1., painted("PaintHullBlack", 2441, [(0, (.022, .024, .028)), (.5, (.046, .049, .054)), (1, (.100, .102, .106))], .46))
OCHRE = register_material("M_BM_PaintOchre", 1., painted("PaintOchre", 2451, [(0, (.42, .27, .085)), (.5, (.60, .41, .145)), (1, (.73, .55, .245))], .40))
KV = dict(step=(.20, .06, .06), r=.007, amp=.0006, chips=.001, grime=.35)                  # varnished joinery
KG = dict(r=.003, step=.14, amp=.0004, grime=.45)                                         # rolled green iron

# ---------------------------------------------------------------- shapes
def ibar(b, P, side, h, w, seed=0, tw=.010, tf=.012, mat=None, pitch=0., r=.009):
    """Riveted I-section along a curve: P = centre line, side = direction across the web, h = depth, w = flange width."""
    mat = mat or GIRON; P = A(P, float); side = unit(side); t = nrm_rows(np.gradient(P, axis=0)); up = np.cross(side, t); sweep(b, P, side, up, tw, h - tf, mat, seed, 8, 7., .45)
    for s in (-1, 1): sweep(b, P + up * s * (h - tf) / 2, side, up, w, tf, mat, seed + s + 2, 8, 7., .45)
    if pitch:
        s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; q = np.arange(pitch / 2, s_[-1], pitch); f = lambda M: np.stack([np.interp(q, s_, M[:, k]) for k in range(3)], 1); C, U = f(P), nrm_rows(f(up)); [nails(b, C + U * e * h / 2 + side * o * w * .32, U * e, r, key_seed(seed, e, o), mat) for e in (-1, 1) for o in (-1, 1)]
    return b
def iron_wheel(b, c, R, w, seed, n=6, axis=Y, mat=IRON, hub=.032, spoke=.008):
    """Small cast wheel: rim, hub, round spokes."""
    q = PBuf(); lathe(q, [(R - .022, -w / 2), (R - .003, -w / 2), (R, -w / 2 + .003), (R, w / 2 - .003), (R - .003, w / 2), (R - .022, w / 2)], (0, 0, 0), Z, 36, mat, seed, grime=.7); lathe(q, [(0, -w * .75), (hub, -w * .75), (hub, w * .75), (hub * .6, w * .85), (0, w * .85)], (0, 0, 0), Z, 18, mat, seed, closed=False)
    [rod(q, (hub * .8 * math.cos(a), hub * .8 * math.sin(a), 0), ((R - .012) * math.cos(a), (R - .012) * math.sin(a), 0), spoke, mat, key_seed(seed, i), 8) for i, a in enumerate(np.arange(n) * 2 * np.pi / n)]; return b.merge(q.xform(basis(unit(axis)), A(c, float)))
def cloth(b, G, t, mat, seed, grime=.4, up=True):
    """Sheet of cloth through a grid of points; u runs along the first index."""
    G = A(G, float); nn = np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0]); return slab_grid(b, G if (nn[2] > 0) == up else G[:, ::-1], t, mat, seed, grime=grime)
def awning(b, x0, x1, y0, z0, y1, z1, mat, seed, sag=.05, drop=.16, nx=None, scallop=.20):
    """Awning from the line (y0, z0) down to (y1, z1) between x0 and x1, sagging between the ends, with a hanging edge cut in scallops."""
    nx = nx or max(8, int((x1 - x0) / .14)); u = np.linspace(0, 1, nx + 1); v = np.linspace(0, 1, 9); g = np.random.default_rng(seed); G = [[(x0 + (x1 - x0) * a, y0 + (y1 - y0) * c, z0 + (z1 - z0) * c - sag * math.sin(math.pi * c) * (.75 + .25 * math.cos(a * 7)) - .012 * math.sin(a * math.pi * 6) * c) for c in v] for a in u]; cloth(b, G, .004, mat, seed)
    s = 1 if y1 > y0 else -1; n = max(2, int(round((x1 - x0) / scallop))); w = (x1 - x0) / n
    for i in range(n):
        t = np.linspace(0, 1, 9); hz = [z1 - .012 * math.sin((i + q) / n * math.pi * 6) for q in t]; lo = drop * (.62 + .38 * np.sin(t * np.pi)); F = [[(x0 + w * (i + q), y1 + s * (.004 + .012 * k * math.sin(3 * q + i)), hz[j] - lo[j] * k) for k in (0, .5, 1)] for j, q in enumerate(t)]; G = A(F, float); nn = np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0]); slab_grid(b, G if nn[1] * s > 0 else G[:, ::-1], .004, mat, key_seed(seed, "f", i), grime=.45)
    return b
def crate(b, c, L, W, H, yaw, seed, mat=PINE, fill=None, sub=2):
    """Slatted crate, open at the top. fill = material of round produce in it."""
    q = PBuf(); n = max(2, int(H / .09)); w = (H - .012 * (n - 1)) / n
    for s in (-1, 1): slats(q, (-L / 2, s * (W / 2 - .007), .002), (L / 2, s * (W / 2 - .007), .002), Z, n, w, .013, key_seed(seed, "a", s), mat, .012); slats(q, (s * (L / 2 - .007), -W / 2 + .015, .002), (s * (L / 2 - .007), W / 2 - .015, .002), Z, n, w, .013, key_seed(seed, "b", s), mat, .012)
    slats(q, (-L / 2 + .01, -W / 2 + .012, .008), (L / 2 - .01, -W / 2 + .012, .008), Y, 3, (W - .05) / 3, .012, seed, mat, .012); [beam(q, (sx * (L / 2 - .030), sy * (W / 2 - .028), .01), (sx * (L / 2 - .030), sy * (W / 2 - .028), H - .004), .026, .026, mat, seed, up=X, **PK) for sx in (-1, 1) for sy in (-1, 1)]
    if fill:
        g = np.random.default_rng(seed); r = .042; [blob(q, (x + g.uniform(-.008, .008), y + g.uniform(-.008, .008), H - .035 + g.uniform(-.012, .018)), (r * g.uniform(.9, 1.1),) * 2 + (r * .92,), fill, key_seed(seed, i, j), sub, .03) for i, x in enumerate(np.arange(-L / 2 + .06, L / 2 - .045, .082)) for j, y in enumerate(np.arange(-W / 2 + .06, W / 2 - .045, .082))]; prism(q, [(-L / 2 + .02, -W / 2 + .02), (L / 2 - .02, -W / 2 + .02), (L / 2 - .02, W / 2 - .02), (-L / 2 + .02, W / 2 - .02)], (A([0, 0, H - .055]), np.eye(3)), .02, STOVE, seed)
    return b.merge(q.xform(rot("z", yaw), A(c, float)))
def cask(b, c, R, L, seed, mat=OILED): return barrel(b, c, R, L, seed, 18, .14, mat=mat)
def lamp_globe(b, c, r, seed, base=BRASS): lathe(b, [(0, 0), (r * .5, 0), (r * .5, .01), (r * .9, r * .5), (r, r), (r * .8, r * 1.6), (r * .35, r * 1.95), (0, r * 2)], c, Z, 20, GLASS, seed, closed=False); lathe(b, [(0, 0), (r * .28, 0), (r * .34, r * .6), (r * .2, r * 1.2), (0, r * 1.4)], A(c, float) + Z * r * .2, Z, 12, GLOW, seed, closed=False); return lathe(b, [(0, -.03), (r * .62, -.03), (r * .62, .012), (0, .012)], c, Z, 18, base, seed, closed=False)
def window_pane(b, p, w, h, n, seed, frame=VARN, t=.05, bars=0, up=Z, r=.05):
    """Framed light: p = middle of the pane, n = outward normal."""
    n = unit(n); u = unit(up); e = np.cross(u, n); f = lambda x, z, o=0.: A(p, float) + e * x + u * z + n * o; K = {**KV, "r": .005}; [beam(b, f(-w / 2 - r, s * (h / 2 + r / 2)), f(w / 2 + r, s * (h / 2 + r / 2)), t, r, frame, key_seed(seed, s), up=u, **K) for s in (-1, 1)]; [beam(b, f(s * (w / 2 + r / 2), -h / 2), f(s * (w / 2 + r / 2), h / 2), t, r, frame, key_seed(seed, "v", s), up=e, **K) for s in (-1, 1)]; [beam(b, f(-w / 2 + w * (i + 1) / (bars + 1), -h / 2), f(-w / 2 + w * (i + 1) / (bars + 1), h / 2), t * .5, .022, frame, key_seed(seed, "b", i), up=e, **K) for i in range(bars)]
    return prism(b, [(-w / 2 - .005, -h / 2 - .005), (w / 2 + .005, -h / 2 - .005), (w / 2 + .005, h / 2 + .005), (-w / 2 - .005, h / 2 + .005)], (f(0, 0, .002), np.stack([e, u, n], 1)), .005, PANE, seed)

# ---------------------------------------------------------------- parts first made for Batch_015
def coil(b, c, R, r, turns, layers, seed, R3=None):
    """Rope laid down in a flat coil."""
    q = PBuf(); a = np.linspace(0, turns * layers * 2 * np.pi, turns * layers * 22); k = a / (2 * np.pi); ly = np.floor(k / turns); u = k / turns - ly; rr = R - (np.where(ly % 2 == 0, u, 1 - u)) * turns * r * 2.02; tube(q, np.stack([rr * np.cos(a), rr * np.sin(a), r + ly * r * 1.8 + .10 * r * np.sin(a * .7)], 1), r, ROPE, 7, seed); tube(q, path(seed, [(R, 0, r), (R + .03, .08, r), (R + .015, .20, r), (R + .09, .30, r)], 0, 14), r, ROPE, 7, seed + 1); return b.merge(q.xform(np.eye(3) if R3 is None else R3, A(c, float)))
def oar(b, L, seed, blade=.135, mat=OILED, tip=None):
    """Oar along +X: grip at 0, blade tip at L, blade flat in the XY plane."""
    x = L * A([0, .006, .045, .050, .10, .28, .60, .70, .76, .82, .90, .97, .995, 1.]); w = A([.020, .032, .034, .046, .050, .052, .044, .042, .070, blade * .86, blade, blade * .96, blade * .80, blade * .55]); h = A([.020, .032, .034, .046, .050, .052, .044, .040, .032, .024, .018, .014, .012, .010]); t = np.linspace(0, 1, 40); X_ = np.interp(t, np.linspace(0, 1, 14), x); sweep(b, np.stack([X_, 0 * X_, 0 * X_], 1), Y, Z, np.interp(X_, x, w), np.interp(X_, x, h), mat, seed, 14, 2.3, .4); rnd(b, [(.024, 0), (.0290, 0), (.0290, .24), (.024, .24)], (L * .28, 0, 0), LEATHER, seed, 18, axis=X); rnd(b, [(.024, 0), (.040, 0), (.040, .022), (.024, .022)], (L * .28 - .022, 0, 0), LEATHER, seed + 1, 18, axis=X)
    if tip: sweep(b, [(L * .90, 0, 0), (L * .95, 0, 0), (L * .985, 0, 0)], Y, Z, [blade * 1.02, blade * 1.0, blade * .90], [.0205, .0180, .0158], tip, seed + 2, 14, 2.3, .4)
    return b
def rowlock(b, p, seed, yaw=0., s=1.):
    """Brass crutch on a pin, in its socket plate."""
    q = PBuf(); a = np.linspace(-.25, np.pi + .25, 17); P = np.stack([-.036 * np.cos(a), 0 * a, .062 - .036 * np.sin(a)], 1); tube(q, P, np.interp(np.linspace(0, 1, 17), [0, .5, 1], [.0050, .0080, .0050]), BRASS, 8, seed); [blob(q, e, (.0078, .0078, .0078), BRASS, seed, 1, 0.) for e in (P[0], P[-1])]; rod(q, (0, 0, -.045), (0, 0, .030), .0065, BRASS, seed, 10); lobox(q, [(.090, .036, .006)], [(0, 0, .002)], np.eye(3), BRASS, seed, 0.); [dome_boss(q, (x, 0, .005), Z, .0045, seed) for x in (-.032, .032)]; return b.merge((q.xform(np.eye(3) * s) if s != 1 else q).xform(rot("z", yaw), A(p, float)))
def deck(b, h, z, t0, t1, seed, n, w, mat=OILED, inset=.0, th=.026, cover=.13, under=True):
    """Boarded deck cut to the hull, with a covering board along the side and a tarred bed below so nothing shows through the seams."""
    T = np.linspace(t0, t1, 24); hb = A([max(h.half(t, z) - inset, .004) for t in T]); xs = (T - .5) * h.L; P = [(x, -y) for x, y in zip(xs, hb)] + [(x, y) for x, y in zip(xs[::-1], hb[::-1])]
    if under: prism(b, P, (A([0, 0, z - th + .002]), np.eye(3)), .016, STOVE, seed)
    floorboards(b, h, t0 + .004, t1 - .012, z - th, n, w, mat, seed, .006, th - .003, inset + cover * .55, step=(.70, .08, .05))
    for s in (-1, 1): C = np.stack([xs, s * np.maximum(hb - cover / 2 - .004, .002), 0 * xs + z - th / 2 + .001], 1); keep = hb > cover * .62; sweep(b, C[keep], np.repeat(Y[None], keep.sum(), 0), np.repeat(Z[None], keep.sum(), 0), cover, th, mat, key_seed(seed, "cv", s), 8, 8., .5)
    return b
def fender(b, p, L, r, seed, up=.35):
    """Rope fender hanging from a rail at p."""
    p = A(p, float); q = p - Z * (up + L); lathe(b, [(0, 0), (r * .55, .01), (r * .9, .05), (r, L * .5), (r * .9, L - .05), (r * .45, L - .005), (0, L)], q, Z, 14, ROPE, seed, closed=False, rfn=lambda th, rr: rr * (1 + .05 * np.sin(th * 5))); [lathe(b, [(r * .84, 0), (r * 1.10, .004), (r * 1.10, .020), (r * .84, .024)], q + Z * z_, Z, 14, ROPE, seed, closed=True) for z_ in np.linspace(.05, L - .075, 5)]; return tube(b, [p, q + Z * (L - .01)], .010, ROPE, 6, seed)
def ribbed(b, h, n, seed, w=.034, d=.026, t0=.07, t1=.93, mat=OILED): return frames(b, h, np.linspace(t0, t1, n), w, d, mat, seed, .965)
def gunwale(b, h, seed, mat=OILED, w=.055, t_=.034, t0=0., t1=1.):
    for s in (-1, 1): rail_along(b, h, 1., s, w, t_, mat, key_seed(seed, "g", s), out=-.002, up=.004, t0=t0, t1=t1); rail_along(b, h, .965, s, .022, .040, mat, key_seed(seed, "i", s), out=-.030, up=.0, t0=t0 + .03, t1=t1 - .05)
    return b
def pier_view(h, up=.0, **k): return dict(VV, **{**dict(ground_z=-h.draft - .075), **k})
def boat_side(b, h, t, z, s, out=.0):
    """Point on the planking at height z and the horizontal normal there."""
    q = h.q_at(t, z); n = h.nrm(t, q, s); return h.pt(t, q, s) + n * out, n
def arc_c(R, a, n): t = np.linspace(0, a, n); return np.stack([R * np.sin(t), R * (1 - np.cos(t)), 0 * t], 1)
def ends(b, C, seed, which=(0, 1)):
    """Joint halves on both rails at the start and / or the end of the centre line C."""
    T_ = np.gradient(A(C, float), axis=0, edge_order=2)
    for w in which: p, d = (C[0], T_[0]) if w == 0 else (C[-1], -T_[-1]); d = unit(d); yaw = math.atan2(d[1], d[0]); [railjoint(b, p + np.cross(Z, d) * s * OFF + Z * ZF, yaw, key_seed(seed, "j", w, s)) for s in (-1, 1)]
def bed_hull(C, w=1.15, w1=.80, h=.20): C = A(C); T_ = nrm_rows(np.gradient(C, axis=0)); S_ = np.cross(Z, T_); return [[tuple(C[k] + S_[k] * y + Z * z) for k in (i, i + 1) for y, z in ((-w, 0), (w, 0), (-w1, h), (w1, h))] for i in range(len(C) - 1)]
def flags_floor(b, x0, x1, y0, y1, z, t, seed, rows, lo=.48, hi=.84, mat=LIME):
    """Paving slabs in rows along X, cut flush at both ends."""
    w = (y1 - y0) / rows
    for r in range(rows):
        x = x0
        for i, l in enumerate(split_len(x1 - x0, lo, hi, np.random.default_rng(key_seed(seed, r)))): block(b, (l - .009, w - .009, t), (x + l / 2, y0 + (r + .5) * w, z - t / 2), mat=mat, seed=key_seed(seed, r, i), r=.010, step=(.11, .11, .05), amp=.0030, freq=6, chips=.008, moss=.10, grime=.5, skip="z-"); x += l
    return b
def sack_body(b, c, L, W, H, yaw, seed, mat=JUTE, tilt=0.):
    """Filled sack lying flat: sewn flat seams at both ends, sagging middle. c = middle underneath."""
    q = PBuf(); t = np.linspace(0, 1, 23); e = np.clip(1 - np.abs(2 * t - 1) ** 5.5, 0, 1) ** .5; g = np.random.default_rng(seed); w = W * (.80 + .20 * e); h = .012 + (H - .012) * e; x = (t - .5) * L
    sweep(q, np.stack([x, 0 * x, h / 2], 1), Y, Z, w, h, mat, seed, 22, 2.9, .45); o = g.uniform(-40, 40, 3); q.deform(lambda V: V + np.stack([0 * V[:, 0], .010 * noise3(V * 7 + o, 1), .016 * noise3(V * 6 + o, 2) * np.clip(V[:, 2] / H, 0, 1)], 1))
    for d in (-1, 1): tube(q, [(d * (L / 2 - .016), y, .0125 + .002 * (-1) ** i) for i, y in enumerate(np.linspace(-W * .39, W * .39, 13))], .0022, ROPE, 5, seed)
    return b.merge(q.xform(rot("z", yaw) @ rot("y", tilt), A(c, float)))
def taut(b, V, ax, at_, half, z0, r, seed, k=.045):
    """Rope pulled tight over a load: upper convex hull of the points V near the plane coordinate[ax] = at_, tied off at height z0 on both sides."""
    o = 1 - ax; P = V[np.abs(V[:, ax] - at_) < k][:, [o, 2]]; P = np.vstack([P + [0, r * .8], [(-half, z0), (half, z0)]]); P = P[np.abs(P[:, 0]) <= half + 1e-6]; P = P[np.argsort(P[:, 0], kind="stable")]; H = []
    for p in P:
        while len(H) > 1 and (H[-1][0] - H[-2][0]) * (p[1] - H[-2][1]) - (H[-1][1] - H[-2][1]) * (p[0] - H[-2][0]) >= 0: H.pop()
        H.append(p)
    H = A(H); s = np.r_[0, np.cumsum(np.hypot(*np.diff(H, axis=0).T))]; u = np.linspace(0, s[-1], 44); Q = np.zeros((44, 3)); Q[:, ax] = at_; Q[:, o] = np.interp(u, s, H[:, 0]); Q[:, 2] = np.interp(u, s, H[:, 1]); return tube(b, Q, r, ROPE, 7, seed)
def pallet_body(b, seed, L=1.20, W=.90):
    K = {**TM, "chips": .008, "r": .006}
    for y in (-W / 2 + .040, 0, W / 2 - .040): beam(b, (-L / 2, y, .070), (L / 2, y, .070), .080, .096, TIMBER, key_seed(seed, "ru", y), **K)
    slats(b, (-L / 2, -W / 2, .131), (-L / 2, W / 2, .131), X, 9, .1200, .026, seed, PINE, .015, **K); [beam(b, (x, -W / 2, .011), (x, W / 2, .011), .12, .022, PINE, key_seed(seed, "bt", x), **K) for x in (-L / 2 + .06, 0, L / 2 - .06)]
    nails(b, [(-L / 2 + .06 + i * .135 + dx, y, .1435) for i in range(9) for y in (-W / 2 + .040, 0, W / 2 - .040) for dx in (-.028, .028)], Z, .0050, seed)
    for s in (-1, 1):
        for x in (-.36, .36): beam(b, (x - .045, s * (W / 2 + .002), .070), (x + .045, s * (W / 2 + .002), .070), .006, .050, IRON, seed, **IK); loop(b, (x, s * (W / 2 + .017), .062), .024, .0055, X, IRON, seed, 18, 7)
        beam(b, (s * (L / 2 + .0015), -W / 2 + .003, .070), (s * (L / 2 + .0015), -W / 2 + .077, .070), .003, .050, IRON, seed, **IK); beam(b, (s * (L / 2 + .0015), W / 2 - .077, .070), (s * (L / 2 + .0015), W / 2 - .003, .070), .003, .050, IRON, seed, **IK)
    return b
