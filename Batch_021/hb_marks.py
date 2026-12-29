"""ORRA-0596 to 0599 and 1096 to 1099: sea marks, railings, groyne and breakwater, lookouts."""
from hb_houses import *

def ring_stone(b, a0, a1, r0, r1, rin, z0, z1, seed, mat=LIME, gap=.007, ch=.016, amp=.006, moss=.1, grime=.55, wet=0., na=3, inner=False):
    """Curved ashlar: outer face with worn edges, joint faces back to rin. r0, r1 = outer radius at the foot and the head."""
    rm = max(r0, r1); g, c = gap / 2 / rm, ch / rm; A = np.r_[a0 + g, np.linspace(a0 + g + c, a1 - g - c, na), a1 - g]; Z = np.r_[z0 + gap / 2, z0 + gap / 2 + ch, (z0 + z1) / 2, z1 - gap / 2 - ch, z1 - gap / 2]; na_, nz = len(A), len(Z); aa, zz = np.meshgrid(A, Z, indexing="ij"); rr = r0 + (r1 - r0) * (zz - z0) / max(z1 - z0, 1e-6)
    e = np.zeros_like(rr); e[[0, -1]] = 1; e[:, [0, -1]] = 1; rr = rr - e * ch * .75; P = np.stack([rr * np.cos(aa), rr * np.sin(aa), zz], -1).reshape(-1, 3); rr = rr + amp * noise3(P * 5 + seed % 17, 3).reshape(rr.shape); rg = np.random.default_rng(seed); o = rg.random(2); T = TILE_M[mat]; col_ = [wet, np.clip(moss * rg.uniform(.3, 1.7), 0, 1), np.clip(grime * rg.uniform(.7, 1.3), 0, 1), rg.random()]
    V_ = np.stack([rr * np.cos(aa), rr * np.sin(aa), zz], -1).reshape(-1, 3); I = np.arange(na_ * nz).reshape(na_, nz); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); uv = np.stack([(aa * rm).ravel(), zz.ravel()], 1) / T + o; b.add(V_, F, uv[F], col_, mat)
    rim = np.r_[I[:, 0], I[-1, 1:], I[::-1, -1][1:], I[0, ::-1][1:-1]]; m = len(rim); d = np.hypot(V_[rim, 0], V_[rim, 1]); q = np.r_[0, np.cumsum(np.linalg.norm(np.roll(V_[rim], -1, 0) - V_[rim], axis=1))]; W = V_[rim] * np.c_[rin / d, rin / d, np.ones(m)]; k = np.arange(m); k1 = (k + 1) % m
    b.add(np.vstack([V_[rim], W]), np.stack([k, k + m, k1 + m, k1], 1), np.stack([np.c_[q[k], 0 * q[k]], np.c_[q[k], d - rin], np.c_[q[k + 1], (d - rin)[k1]], np.c_[q[k + 1], 0 * q[k]]], 1) / T + o, col_, mat)
    if inner: n = na_; w = np.vstack([np.stack([rin * np.cos(A), rin * np.sin(A), 0 * A + Z[0]], 1), np.stack([rin * np.cos(A), rin * np.sin(A), 0 * A + Z[-1]], 1)]); k = np.arange(n - 1); f = np.stack([k + 1, k, k + n, k + n + 1], 1); u = np.stack([np.r_[A, A] * rin, np.r_[0 * A + Z[0], 0 * A + Z[-1]]], 1) / T + o; b.add(w, f, u[f], col_, mat)
def drum_wall(b, a0, a1, prof, hs, rin, seed, lo=.55, hi=.95, moss=.1, **k):
    """Courses of curved ashlar. prof(z) = outer radius."""
    z = prof[0]; f = prof[1]; full = a1 - a0 > 6.28
    for j, h in enumerate(hs):
        g = np.random.default_rng(key_seed(seed, j)); R = f(z); L_ = (a1 - a0) * R; s = np.r_[0, np.cumsum(split_len(L_, lo, hi, g))] / R + a0 + (g.uniform(0, 1) if full else 0)
        for i, (p, q) in enumerate(zip(s[:-1], s[1:])): ring_stone(b, p, q, f(z), f(z + h), rin, z, z + h, key_seed(seed, j, i), moss=moss, na=max(2, int((q - p) / .10) + 1), **k)
        z += h
    return z

# ---------------------------------------------------------------- sea marks
def withy_perch(seed):
    ctx = Ctx(seed); b = ctx.b; p0, p1 = V(.16, .05, -4.8), V(-.02, 0, 1.55); pile(b, p0, p1, .058, seed, seg=12, taper=.25, amp=.014); growth(b, p0, p1, .058, seed + 1, 20, 70)
    for k, (a, h) in enumerate(((.4, -1.95), (2.5, -2.15), (4.6, -2.05))):                         # three raking poles lashed on below low water
        q = V(1.05 * math.cos(a), 1.05 * math.sin(a), -4.7); t = p0 + (p1 - p0) * ((h - p0[2]) / (p1[2] - p0[2])) + V(.06 * math.cos(a), .06 * math.sin(a), 0); pile(b, q, t + unit(t - q) * .18, .042, key_seed(seed, "r", k), seg=10, taper=.15); growth(b, q, t, .042, key_seed(seed, "rg", k), 6, 18, hi=h - .08); wraps(b, t - (0, 0, .10), .098, .009, 5, k)
    c = V(-.02, 0, 1.78); R = .30                                          # woven basket as topmark
    for a in np.arange(14) * math.pi / 14:
        t = np.linspace(-math.pi / 2 + .12, math.pi / 2 - .12, 15); [tube(b, c + np.stack([s * R * np.cos(t) * math.cos(a), s * R * np.cos(t) * math.sin(a), R * 1.12 * np.sin(t)], 1), .0075, BLEACH, 6, key_seed(seed, "st", a, s)) for s in (-1, 1)]
    for k, t in enumerate(np.linspace(-1.25, 1.25, 17)):
        n = 57; a = np.linspace(0, 2 * math.pi, n); rr = R * math.cos(t) + .009 * np.cos(14 * a + (k % 2) * math.pi); tube(b, c + np.stack([rr * np.cos(a), rr * np.sin(a), 0 * a + R * 1.12 * math.sin(t)], 1)[:-1], .0070, TIMBER, 5, key_seed(seed, "wv", k), closed=True)
    rod(b, p1 - (0, 0, .08), c + (0, 0, .46), .026, TIMBER, 5, 10); [wraps(b, c + (0, 0, z), .028, .007, 4, 6) for z in (-.375, .335)]; ts(b, c + V(-.24, 0, -.62), c + V(.24, 0, -.62), .035, .05, TIMBER, 7, checks=0, r=.006); wraps(b, c + V(0, 0, -.66), .064, .008, 4, 8)
    for s in (-1, 1): line(b, c + V(s * .21, 0, -.62), c + V(s * .03, 0, -.36), 0, .006, 9, 4)
    ctx.hulls.append([tuple(p + (u, v, 0)) for p in (p0, p1) for u in (-.06, .06) for v in (-.06, .06)]); ctx.hulls.append([tuple(c + V(R * x, R * y, 1.12 * R * z)) for x, y, z in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1), (.7, .7, 0), (-.7, .7, 0), (.7, -.7, 0), (-.7, -.7, 0))])
    return hdone(ctx, pivot="axis of the pole at quay level (z = 0); foot at -4.8", view=dict(az=-60, eye=2.0, fill=.95), close=dict(at=(0, 0, 1.5), az=-60, pitch=6, dist=1.5), notes="Perch for small craft: one crooked pole stiffened by three lashed rakers, a woven basket as the mark. Colour, side and meaning are left open for the harbour rules of the game.")
def beacon_tower(seed):
    ctx = Ctx(seed); b = ctx.b; f = lambda z: 1.62 - .115 * max(z, -.4) + .22 * max(0, .5 - z) ** 2; z = drum_wall(b, 0, 2 * math.pi, (-.40, f), [.42, .40, .38, .36, .36, .34, .34, .34], .75, key_seed(seed, "w"), .6, 1.0, moss=.16); zt = z
    drum_wall(b, 0, 2 * math.pi, (zt, lambda z: 1.42), [.22], .30, key_seed(seed, "cap"), .8, 1.2, moss=.2); zt += .22; lathe(b, [(1.0, zt - .01), (.0, zt + .015)], n=30, mat=GRIT, seed=2, grime=.7); H = 6.35
    ang = math.pi / 4 + np.arange(4) * math.pi / 2; leg = lambda k, z: V(math.cos(ang[k]), math.sin(ang[k]), 0) * (1.02 - .50 * (z - zt) / (H - zt)) + V(0, 0, z)
    for k in range(4):
        lobox(b, (.26, .26, .03), leg(k, zt + .02), rot("z", ang[k]), GIRON, 3, .0004, .8); [bolt(b, leg(k, zt + .035) + rot("z", ang[k]) @ V(e * .09, g * .09, 0), (0, 0, 1), .014, 4, GIRON) for e in (-1, 1) for g in (-1, 1)]; g = Buf(); u = V(-math.sin(ang[k]), math.cos(ang[k]), 0); n_ = V(math.cos(ang[k]), math.sin(ang[k]), 0); k1 = (k + 1) % 4; km = (k - 1) % 4; angle_in(g, leg(k, zt + .03), leg(k, H), unit(leg(k1, zt) - leg(k, zt)), unit(leg(km, zt) - leg(k, zt)), .085, .010, 5); b.merge(as_green(g))
        for za, zc in ((zt + .10, zt + 1.05),): [rod(b, leg(k, za) + n_ * (.012 * e), leg(k1, zc) + n_ * .012 * e, .012, GIRON, 6, 8) for e in (1,)]; rod(b, leg(k1, za), leg(k, zc), .012, GIRON, 6, 8)
        d = unit(leg(k1, zt) - leg(k, zt)); out = np.cross(d, (0, 0, 1.)); out = out if out @ (leg(k, zt) + leg(k1, zt)) > 0 else -out
        for j, z in enumerate(np.arange(zt + 1.12, H - .10, .185)):          # slatted day mark
            p, q = leg(k, z) + out * .035 - d * .10, leg(k1, z) + out * .035 + d * .10; ts(b, p, q, .024, .115, HRED, key_seed(seed, "sl", k, j), up=(0, 0, 1), checks=0, r=.004); [bolt(b, p + d * e + out * .013, out, .007, 7) for e in (.115,)]; bolt(b, q - d * .115 + out * .013, out, .007, 7)
        lbar(b, leg(k, zt + 1.05), leg(k1, zt + 1.05), .05, .006, (0, 0, 1), 8, GIRON)
    lathe(b, [(0, H), (.92, H), (.95, H + .01), (.95, H + .05), (0, H + .05)], n=36, mat=GIRON, seed=9); [spandrel(b, leg(k, H) * (1, 1, 1), V(math.cos(ang[k]), math.sin(ang[k]), 0), .34, key_seed(seed, "br", k), .04) for k in range(4)]; zg = H + .05
    P = np.arange(10) * math.pi / 5 + .3
    for a in P: c = V(.88 * math.cos(a), .88 * math.sin(a), zg); lathe(b, [(0, 0), (.032, 0), (.032, .012), (.014, .02), (.013, .86), (.026, .885), (.026, .915), (0, .935)], c, n=10, mat=GIRON, seed=10)
    for q in (.42, .90): ring(b, (0, 0, zg + q), .88, .013 if q < .8 else .018, (0, 0, 1), GIRON, 11, 48, 8)
    zl = zg; lathe(b, [(0, zl), (.36, zl), (.36, zl + .34), (.40, zl + .36), (.40, zl + .40), (0, zl + .40)], n=24, mat=GIRON, seed=12, grime=.4)                         # lantern
    for a in np.arange(8) * math.pi / 4: rod(b, (.355 * math.cos(a), .355 * math.sin(a), zl + .40), (.355 * math.cos(a), .355 * math.sin(a), zl + 1.02), .011, GIRON, 13, 6)
    ring(b, (0, 0, zl + .71), .355, .007, (0, 0, 1), GIRON, 14, 32, 6); lathe(b, [(.335, zl + .40), (.335, zl + 1.02)], n=32, mat=HGLASS, seed=15, grime=.1); lathe(b, [(0, zl + .41), (.10, .41 + zl), (.12, zl + .50), (.085, zl + .56), (.10, zl + .66), (.07, zl + .80), (0, zl + .84)], n=16, mat=BRASS, seed=16, grime=.4)
    lathe(b, [(.32, zl + 1.0), (.46, zl + 1.0), (.47, zl + 1.02), (.40, zl + 1.10), (.24, zl + 1.24), (.11, zl + 1.32), (.10, zl + 1.42), (.15, zl + 1.44), (.14, zl + 1.50), (.05, zl + 1.58), (.012, zl + 1.62), (.010, zl + 2.05), (0, zl + 2.05)], n=32, mat=COPPER, seed=17)
    for i, zz in enumerate(np.arange(.20, zt - .15, .30)): r = f(zz) + .0; a = -.0; tube(b, [(r - .06, -.19, zz), (r + .12, -.19, zz), (r + .14, -.17, zz), (r + .14, .17, zz), (r + .12, .19, zz), (r - .06, .19, zz)], .014, IRON, 8, i, grime=.75)
    mx = lambda z: .5 * (leg(0, z) + leg(3, z))[0] + .06                    # ladder on +X, up to a gap in the railing
    for s in (-1, 1): tube(b, [(1.10, s * .19, zt - .02), (1.10, s * .19, zt + .20), (mx(zt + .9) + .13, s * .19, zt + .95), (mx(H) + .30, s * .19, H - .5), (1.0, s * .19, H + .05), (1.0, s * .19, H + .75), (.90, s * .19, H + .92)], .017, GIRON, 8, 18)
    LP = np.array([(1.10, zt + .20), (mx(zt + .9) + .13, zt + .95), (mx(H) + .30, H - .5), (1.0, H + .05)])
    for zz in np.arange(zt + .28, H, .29): x = np.interp(zz, LP[:, 1], LP[:, 0]); rod(b, (x, -.19, zz), (x, .19, zz), .012, GIRON, 19, 8)
    ctx.hulls += [[(r_ * math.cos(a), r_ * math.sin(a), z_) for r_, z_ in ((f(-.4), -.4), (1.45, zt)) for a in np.arange(10) * math.pi / 5], [tuple(leg(k, z_) * (1.05, 1.05, 1)) for k in range(4) for z_ in (zt, H)], disc_hull(.95, H, H + .05, 10), disc_hull(.42, zg, zg + 1.4, 8)]; [ctx.hulls.append([(r_ * math.cos(a), r_ * math.sin(a), z_) for r_ in (.86, .90) for a in (a0, a0 + math.pi / 5) for z_ in (zg, zg + .93)]) for a0 in P if not (abs((a0 + math.pi / 10 + math.pi) % (2 * math.pi) - math.pi) < .25)]
    return hdone(ctx, wet=False, spots=[(1.05 * math.cos(a), 1.05 * math.sin(a), zt, 1.0, .16) for a in ang], pivot="axis of the tower, z = 0 on the mole or rock; stones run 0.4 m deeper", connections=[("ladder", (1.75, 0, 0), (1, 0, 0)), ("lamp", (0, 0, round(zl + .62, 3)), (0, 0, 1))], view=dict(az=-56, eye=1.7, ground_z=0), close=dict(at=(0, 0, 6.9), az=-56, pitch=-4, dist=2.6),
        notes="Beacon tower for the harbour mouth, about 8.5 m: battered drum of curved ashlar, green riveted legs, red slatted day mark, gallery and copper lantern (glass and brass lamp, no light source). Climbing needs a ladder volume in the level; the ladder is on +X.")

# ---------------------------------------------------------------- railings
def rope_rail(seed):
    ctx = Ctx(seed); b = ctx.b; L_, y = 2., .08
    for x in (.5, 1.5):
        lathe(b, [(0, 0), (.055, 0), (.058, .010), (.040, .022), (.026, .06), (.022, .09), (.017, .12), (.0155, .52), (.026, .535), (.026, .575), (.0155, .59), (.0150, .90), (.026, .915), (.026, .955), (.015, .97), (.020, .985), (.033, 1.005), (.036, 1.03), (.028, 1.055), (.0, 1.066)], (x, y, 0), n=16, mat=GIRON, seed=key_seed(seed, "p", x), grime=.5); [bolt(b, (x + e * .043, y, .012), (0, 0, 1), .006, 3) for e in (-1, 1)]
        for z in (.555, .935): ring(b, (x, y - .036, z), .021, .0055, (1, 0, 0), IRON, 4, 18)
        ctx.hbox(x - .03, x + .03, y - .03, y + .03, 0, 1.06)
    xs = np.linspace(-.1, L_ + .1, 45)
    for z in (.555, .935): tube(b, np.stack([xs, 0 * xs + y - .036, z - .012 - .075 * np.sin(np.pi * (xs - .5)) ** 2], 1), .0125, ROPE, 9, key_seed("ropeV2", z), caps=False, grime=.5)
    ctx.hbox(0, L_, y - .05, y + .02, 0, .93)
    return hdone(ctx, wet=False, clips=tile_clips(0, L_, cap=True), module=(L_, 0, 0), pivot="start of the run on the deck edge (y = 0), rail stands on +Y, z = 0 at the walking surface", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (L_, 0, 0), (1, 0, 0))], view=dict(az=-60, eye=1.5, ground_z=0), close=dict(at=(.5, 0, .85), az=-60, pitch=10, dist=.8), notes="Light railing for jetties and boat landings: turned iron stanchions with two slack ropes, 2 m module that repeats exactly.")
def pipe_rail(seed):
    ctx = Ctx(seed); b = ctx.b; L_ = 3.; kh = .30; yk = .20
    for a, c, _, _, sid in courses(L_, [kh], .75, 1.25, 2971, 0, 0., True, 0.): hew(b, (c - a - .008, .36, kh + .06), ((a + c) / 2, yk, kh / 2 - .03), I3, LIME, sid, r=.030, amp=.005, chips=.022, moss=.12, grime=.55)
    for x in (.75, 2.25):
        lathe(b, [(0, 0), (.085, 0), (.085, .016), (.060, .026), (.052, .07), (.036, .09), (.033, .86), (0, .86)], (x, yk, kh), n=18, mat=GIRON, seed=key_seed(seed, "p", x), grime=.5); [bolt(b, (x + .066 * math.cos(q), yk + .066 * math.sin(q), kh + .016), (0, 0, 1), .009, 5, GIRON) for q in (.785, 2.356, 3.927, 5.498)]
        for z in (.40, .82): r = .030; lathe(b, [(0, -r * 1.75), (r, -r * 1.6), (r * 1.62, -r * .85), (r * 1.82, 0), (r * 1.62, r * .85), (r, r * 1.6), (0, r * 1.75)], (x, yk, kh + z), n=20, mat=GIRON, seed=6, grime=.35); [lathe(b, [(r, 0), (r * 1.3, .002), (r * 1.3, .020), (r, .022)], V(x + s * r * 1.62, yk, kh + z), (s, 0, 0), 16, GIRON, 7) for s in (-1, 1)]; [bolt(b, (x + s * r * 2.0, yk, kh + z + r * 1.26), (0, 0, 1), .005, 8, GIRON) for s in (-1, 1)]
    for z in (.40, .82): tube(b, [(-.1, yk, kh + z), (0, yk, kh + z), (1.5, yk, kh + z), (3., yk, kh + z), (3.1, yk, kh + z)], .030, GIRON, 14, key_seed("pipe", z), caps=False, grime=.35); lathe(b, [(.030, -.05), (.0375, -.047), (.0375, .047), (.030, .05)], (1.5, yk, kh + z), (1, 0, 0), 16, GIRON, 9)
    ctx.hbox(0, L_, yk - .18, yk + .18, 0, kh); ctx.hbox(0, L_, yk - .04, yk + .04, kh, kh + .86)
    return hdone(ctx, wet=False, clips=tile_clips(0, L_, cap=True), module=(L_, 0, 0), spots=[(x, .015, .30, .28, .06) for x in (.75, 2.25)], pivot="start of the run on the quay edge (y = 0), kerb on +Y, z = 0 at the walking surface", connections=[("start", (0, yk, 0), (-1, 0, 0)), ("end", (L_, yk, 0), (1, 0, 0))], view=dict(az=-60, eye=1.6, ground_z=0), close=dict(at=(.75, 0, .95), az=-62, pitch=12, dist=1.1), notes="Heavy railing for cargo quays and pump halls: 60 mm green iron pipe with ball joints on a stone kerb, 1.15 m high, 3 m module that repeats exactly. The matching opening is PierRailing_CargoGate.")
def cargo_gate(seed):
    ctx = Ctx(seed); b = ctx.b; L_, yk = 3., .20
    for s, x in ((1, .20), (-1, L_ - .20)):
        hew(b, (.40, .40, .40), (x, yk, .14), I3, LIME, key_seed(seed, "k", x), r=.035, amp=.006, chips=.03, moss=.15); lathe(b, [(0, 0), (.105, 0), (.105, .02), (.075, .034), (.064, .09), (.050, .11), (.046, .92), (.060, .935), (.060, .965), (.046, .98), (.056, 1.0), (.080, 1.03), (.084, 1.07), (.060, 1.115), (0, 1.13)], (x, yk, .34), n=22, mat=GIRON, seed=4, grime=.45)
        for z in (.40, .82): r = .030; rod(b, (x - s * .20, yk, .30 + z), (x, yk, .30 + z), r, GIRON, 5, 14)
        xe = 1.5 - s * .018; xh = x + s * .085; pts = [(xh, .46), (xh, 1.18), (xe, 1.18), (xe, .46)]          # leaf: pipe frame, brace, pickets
        for a, c in zip(pts, pts[1:] + pts[:1]): rod(b, (a[0], yk, a[1]), (c[0], yk, c[1]), .021, GIRON, 6, 12)
        for q in pts: lathe(b, [(0, -.030), (.022, -.024), (.030, 0), (.022, .024), (0, .030)], (q[0], yk, q[1]), n=12, mat=GIRON, seed=7)
        rod(b, (xh, yk, .46), (xe, yk, 1.18), .013, GIRON, 8, 8); rod(b, (xh, yk, .82), (xe, yk, .82), .013, GIRON, 8, 8); [rod(b, (u, yk, .46), (u, yk, .82), .009, GIRON, 9, 8) for u in np.linspace(xh, xe, 9)[1:-1]]
        for z in (.55, 1.09): lathe(b, [(0, -.035), (.030, -.035), (.030, .035), (0, .035)], (xh - s * .005, yk, z), n=12, mat=IRON, seed=10); ts(b, (x, yk, z), (xh, yk, z), .030, .024, IRON, 11, checks=0, r=.003)
        ctx.hbox(x - .2, x + .2, yk - .2, yk + .2, 0, .34); ctx.hbox(x - .08, x + .08, yk - .08, yk + .08, .34, 1.47)
    ring(b, (1.5, yk, 1.02), .055, .008, (0, 1, 0), IRON, 12, 20); chain(b, [(1.5, yk - .03, .97), (1.53, yk - .05, .84), (1.60, yk - .045, .80), (1.66, yk - .03, .86)], .0065, 13); ctx.hbox(.28, L_ - .28, yk - .03, yk + .03, .1, 1.2)
    return hdone(ctx, wet=False, module=(L_, 0, 0), pivot="as the railing: start of the run on the quay edge, z = 0 at the walking surface", connections=[("start", (0, yk, 0), (-1, 0, 0)), ("end", (L_, yk, 0), (1, 0, 0))], view=dict(az=-60, eye=1.6, ground_z=0), close=dict(at=(1.5, 0, 1.), az=-64, pitch=10, dist=1.4), notes="Two-leaf gate for a run of PierRailing_PipeRail3m, closed. For an open gate split the leaves in the .blend; hinges are on the vertical axes next to the posts.")

# ---------------------------------------------------------------- against the waves
def groyne(seed):
    ctx = Ctx(seed); b = ctx.b; L_, zt = 4., -.55; g = np.random.default_rng(seed)
    for k, x in enumerate((.5, 1.5, 2.5, 3.5)):
        for s in (-1, 1): h = zt + g.uniform(.10, .55); p0, p1 = V(x + (.24 if s > 0 else 0), s * .205, -6.), V(x + (.24 if s > 0 else 0) + g.uniform(-.02, .02), s * .205, h); pile(b, p0, p1, .115, key_seed(seed, "p", k, s), seg=14, taper=.12); growth(b, p0, p1, .115, key_seed(seed, "g", k, s), 24, 80)
        rod(b, (x + .12, -.33, zt - .35), (x + .12, .33, zt - .35), .014, IRON, 3)
    z = zt
    for j, h in enumerate((.27, .25, .28, .26, .24, .27, .28, .26, .25, .27, .28, .26, .27)):
        tb(b, FL, .003, L_ - .003, -.085, .085, z - h, z - .008, TIMBER, key_seed(seed, "pl", j), checks=2, step=.6, r=.016, wear=.012 if j == 0 else .004, grime=.8, moss=.2); z -= h
        if j in (0, 3, 7, 10): [bolt(b, (x + .12, s * .086, z + h / 2), (0, s, 0), .018, 4) for x in (.0 + .9, 1.9, 2.9) for s in (-1, 1)]
    for s in (-1, 1): tb(b, FL, .003, L_ - .003, s * .37 - .055, s * .37 + .055, zt - .42, zt - .22, TIMBER, key_seed(seed, "wl", s), checks=2, step=.8, r=.014, grime=.85); [bolt(b, (x + (.24 if s > 0 else 0), s * .425, zt - .32), (0, s, 0), .020, 5) for x in (.5, 1.5, 2.5, 3.5)]
    for i in range(16):                                                    # stones heaped against the foot
        s = -1 if i % 2 else 1; w = g.uniform(.38, .75); x = (i + .5) / 16 * L_; x = float(np.clip(x + g.uniform(-.1, .1), .36, L_ - .36)); armour(b, (x, s * g.uniform(.62, 1.15), BED + g.uniform(.0, .25)), (w, w * .8, w * .62), rot("z", g.uniform(0, 3)) @ rot("x", g.uniform(-.3, .3)), LIME if i % 3 else BASALT, key_seed(seed, "st", i), moss=.1, step=.14)
    q = clusters(26, 9, (.12, .05), (.1, LOW - .5), (L_ - .1, zt - .30), seed + 5); [fronds(b, np.c_[q[:, 0], np.full(len(q), s * .088), q[:, 1]], np.tile([0, s, 0.], (len(q), 1)), .24, .028, seed + s) for s in (-1, 1)]; q = clusters(30, 12, (.10, .07), (.1, MEAN - .6), (L_ - .1, zt - .05), seed + 8); barnacles(b, np.c_[q[:, 0], np.full(len(q), -.088), q[:, 1]], np.tile([0, -1., 0], (len(q), 1)), seed + 9, .013)
    ctx.hbox(0, L_, -.09, .09, z, zt); [ctx.hbox(x - .12 + (.24 if s > 0 else 0), x + .12 + (.24 if s > 0 else 0), s * .205 - .12, s * .205 + .12, -6, zt + .15) for x in (.5, 1.5, 2.5, 3.5) for s in (-1, 1)]; [ctx.hbox(0, L_, s * .37 - .055, s * .37 + .055, zt - .42, zt - .22) for s in (-1, 1)]
    return hdone(ctx, module=(L_, 0, 0), pivot="start of the run on the centre line, z = 0 at quay level; top edge at -0.55, bed at -4", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (L_, 0, 0), (1, 0, 0))], view=dict(az=-58, eye=1.0, ground_z=BED, fill=.95), close=dict(at=(1.5, -.2, -.9), az=-60, pitch=12, dist=2.2), notes="Timber groyne that breaks small waves in front of a boat landing: stacked baulks between paired piles, stones at the foot. The top stays 0.35 m above high water. Run it out from the shore, 4 m per piece.")
def mole(seed):
    ctx = Ctx(seed); b = ctx.b; L_ = 8.; once = lambda st: [q for q in st if q[0] >= -1e-6]          # a stone that straddles the seam is made once: it juts out where the next piece leaves a pocket
    g = np.random.default_rng(seed); G = Buf(); line_ = np.array([(-9.9, BED - .3), (-3.15, .75), (-2.05, .95)]); seg = np.linalg.norm(np.diff(line_, axis=0), axis=1); s = np.r_[0, np.cumsum(seg)]; rows = np.linspace(.45, s[-1] - .35, 10)
    for i, q in enumerate(rows):                                          # armour in staggered rows on the sea slope
        k = min(int(np.searchsorted(s, q, "right")) - 1, 1); p = line_[k] + (line_[k + 1] - line_[k]) * (q - s[k]) / seg[k]; tn = (line_[k + 1] - line_[k]) / seg[k]; nrm = np.array([-tn[1], tn[0]]); n = 6 if i % 3 else 5; ph = g.uniform(0, L_ / n) + (i % 2) * L_ / n / 2
        for j in range(n):
            sd = key_seed(seed, i, j); r = np.random.default_rng(sd); w = L_ / n * r.uniform(.94, 1.12); d = r.uniform(1.0, 1.25); h = r.uniform(.85, 1.15); x = (ph + (j + .5) * L_ / n + r.uniform(-.10, .10)) % L_; c = p + nrm * (r.uniform(-.12, .18) - h * .40) + tn * r.uniform(-.08, .08); B_ = np.stack([(1, 0, 0), (0, tn[0], tn[1]), (0, nrm[0], nrm[1])], 1)
            armour(G, (x, c[0], c[1]), (w, d, h), B_ @ rot("z", r.uniform(-.22, .22)) @ rot("x", r.uniform(-.12, .12)) @ rot("y", r.uniform(-.12, .12)), LIME if r.random() < .72 else BASALT, sd, moss=.15, step=.17)
    [prism(G, np.array(q, float), frame((L_ - .001, 0, 0), (1, 0, 0)), L_ - .002, BASALT, 3, grime=1., wet=.6) for q in ([(-9.0, BED - .3), (-2.9, BED - .3), (-2.9, .05)], [(-2.9, BED - .3), (-1.9, BED - .3), (-1.9, .25), (-2.9, .05)])]
    G.paint(lambda V_, C: np.c_[np.maximum(tide()(V_, C)[:, 0], sstep(1.2, -.4, V_[:, 2] + .3 * noise3(V_ * 1.7, 31)) * .75), tide()(V_, C)[:, 1:]]); b.merge(G)
    [hew(b, (c - a - .010, .90, .285), ((a + c) / 2, -1.535, -.0375), I3, LIME, sid, r=.022, amp=.006, chips=.02, moss=.16, grime=.6, wet=.1) for a, c, _, _, sid in once(courses(L_, [.285], 1.0, 1.5, 3005, 0, 0., True, 0.))]      # plinth: closes the slit under the crown wall
    zz = .10; Z0 = .10
    for j, (h, dp) in enumerate(((.52, .96), (.48, .92), (.46, .88))):     # crown wall with a recurved head
        for a, c, _, _, sid in once(courses(L_, [h], .9, 1.6, 3000 + j, 0, zz, True, 0.)): hew(b, (c - a - .012, dp, h - .010), ((a + c) / 2, -1.12 - dp / 2, zz + h / 2), I3, LIME, sid, r=.040, amp=.010, chips=.035, moss=.12 if j == 0 else .06, grime=.55)
        zz += h
    zh = zz
    for a, c, _, _, sid in once(courses(L_, [.5], 1.0, 1.7, 3010, 0, zz, True, 0.)): prof = [(-2.0, zh + .005), (-1.10, zh + .005), (-1.10, zh + .50), (-1.16, zh + .55), (-2.36, zh + .47), (-2.42, zh + .42), (-2.40, zh + .36), (-2.27, zh + .27), (-2.14, zh + .16), (-2.05, zh + .08)]; bracket(b, frame((c - .006, 0, 0), (1, 0, 0)), [(y, z) for y, z in prof], c - a - .012, sid, LIME)
    x_ = -1.12
    for i, d in enumerate((.86, .78, .84, .80)):                          # walkway
        for a, c, _, _, sid in once(courses(L_, [.2], .7, 1.25, 3020 + i, 0, 0., True, 0.)): hew(b, (c - a - .010, d - .010, .24), ((a + c) / 2, x_ + d / 2, -.12 - .004 * i), I3, LIME, sid, r=.014, amp=.005, chips=.014, moss=.12, grime=.5, wet=.1)
        x_ += d
    ye = x_ + .62
    for a, c, _, _, sid in once(courses(L_, [.34], .9, 1.5, 3030, 0, 0., True, 0.)): hew(b, (c - a - .010, .70, .36), ((a + c) / 2, ye - .33, -.18), I3, LIME, sid, r=.045, amp=.007, chips=.030, moss=.1, grime=.55, wet=.1)
    masonry_box(b, .002, L_ - .002, -2.0, ye - .30, BED - .3, -.24, 5); f = frame((0, ye, 0), (0, 1, 0)); wall_face(b, f, [(-c, -a, p, q, i) for a, c, p, q, i in once(courses(L_, [.52, .50, .48, .50, .46, .48, .46, .52], .8, 1.4, 3040, 0, -.36 - 3.92, True, 0.))], depth=.32, joint=.012, rr=.024, dome=.022, amp=.008, chips=.02, spacing=.10, moss=.12)
    q = clusters(50, 9, (.12, .02), (.1, LOW - .8), (L_ - .1, HIGH - .15), seed); fronds(b, np.c_[q[:, 0], np.full(len(q), ye - .004), q[:, 1]], np.tile([0, 1., 0], (len(q), 1)), .27, .028, seed + 2); q = clusters(44, 14, (.10, .08), (.1, MEAN - .7), (L_ - .1, HIGH + .06), seed + 3); barnacles(b, np.c_[q[:, 0], np.full(len(q), ye - .002), q[:, 1]], np.tile([0, 1., 0], (len(q), 1)), seed + 4, .013)
    from mathutils.bvhtree import BVHTree
    A_, F_ = G.arrays()[:2]; bv = BVHTree.FromPolygons(A_.tolist(), [[int(i) for i in f_ if i >= 0] for f_ in F_]); P, N_ = [], []
    for x, z in clusters(60, 8, (.10, .06), (.3, LOW - .3), (L_ - .3, HIGH), seed + 9):
        h = bv.ray_cast((float(x), -14., float(z)), (0, 1, 0))
        if h[0] is not None and h[1].y < -.2: P.append(np.array(h[0]) + np.array(h[1]) * .004); N_.append(unit(np.array(h[1]) * (1, 1, .3)))
    fronds(b, P, N_, .28, .030, seed + 10)
    for x in (2., 6.): c = V(x, ye - .34, .0); lobox(b, (.30, .30, .03), c + (0, 0, .012), hk.X3, IRON, 6, .0005, .8); lathe(b, [(0, .02), (.115, .02), (.120, .05), (.095, .10), (.085, .30), (.125, .36), (.160, .40), (.165, .44), (.14, .49), (.07, .515), (0, .52)], c, n=26, mat=IRON, seed=7, grime=.6); [bolt(b, c + (e * .115, k * .115, .027), (0, 0, 1), .015) for e in (-1, 1) for k in (-1, 1)]; ctx.hulls.append(disc_hull(.15, 0, .52, 8, (x, ye - .34)))        # mushroom bollards
    ctx.hulls += [[(x, y, z) for x in (0, L_) for y, z in q] for q in ([(-10.1, BED - .3), (-3.2, .95), (-3.2, BED - .3)], [(-3.2, BED - .3), (-3.2, .95), (-2.05, 1.10), (-2.05, BED - .3)], [(-2.08, BED - .3), (-2.08, zh), (-1.10, zh), (-1.10, BED - .3)], [(-2.40, zh + .3), (-2.36, zh + .5), (-1.10, zh + .54), (-1.10, zh)], [(-1.10, BED - .3), (-1.10, 0), (ye, 0), (ye, BED - .3)])]
    return hdone(ctx, wet=False, module=(L_, 0, 0), pivot="start of the run on the walkway, z = 0 at quay level; open sea on -Y, harbour on +Y", connections=[("start", (0, 1, 0), (-1, 0, 0)), ("end", (L_, 1, 0), (1, 0, 0)), ("berth", (4, round(ye, 2), 0), (0, 1, 0))], view=dict(az=-128, eye=4.0, ground_z=BED, fill=.92), close=dict(at=(4, .5, .3), az=60, pitch=12, dist=5.),
        notes=f"Harbour mole, 8 m per piece: armour slope towards the sea, recurved crown wall {zh + .55:.2f} m high, 3.9 m of paved walkway and a quay face with two iron mushroom bollards on the lee side. Stones that cross the seam stick out at the end of a piece and fill the pockets of the next one; close the last piece with a head of rocks or a stair.") 

# ---------------------------------------------------------------- lookouts
def crows_nest(seed):
    ctx = Ctx(seed); b = ctx.b; H, a = 3.6, .74; top = lambda sx, sy: V(sx * .62, sy * .62, H - .16); ft = lambda sx, sy: V(sx * 1.05, sy * 1.05, -.35); at = lambda sx, sy, z: ft(sx, sy) + (top(sx, sy) - ft(sx, sy)) * (z + .35) / (H + .19); C_ = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    for sx, sy in C_: p, q = ft(sx, sy), at(sx, sy, H + 1.02); logwood(b, [(0, 0), (.080, 0), (.074, 2.), (.060, np.linalg.norm(q - p)), (0, np.linalg.norm(q - p))], key_seed(seed, "l", sx, sy), n=14, checks=2, O=p, axis=q - p); hew(b, (.42, .42, .20), at(sx, sy, .0) * (1, 1, 0) + V(0, 0, -.02), rot("z", sx * sy * .3), LIME, key_seed(seed, "f", sx, sy), r=.05, amp=.012, moss=.35, grime=.7); ctx.hulls.append([tuple(c + V(u, v, 0)) for c in (ft(sx, sy), at(sx, sy, H + 1.02)) for u in (-.07, .07) for v in (-.07, .07)])
    for k in range(4):
        A, B_ = C_[k], C_[(k + 1) % 4]; out = V((A[0] + B_[0]) / 2, (A[1] + B_[1]) / 2, 0)
        for z0, z1 in ((.35, 1.75), (1.85, 3.15)):
            if k == 2 and z0 < 1: continue
            for m, (p, q) in enumerate(((at(*A, z0), at(*B_, z1)), (at(*B_, z0), at(*A, z1)))): d = unit(q - p); o = out * (.075 + .055 * m); logwood(b, [(0, 0), (.028, 0), (.032, .7), (.027, np.linalg.norm(q - p) + .24), (0, np.linalg.norm(q - p) + .24)], key_seed(seed, "x", k, z0, m), n=10, checks=0, O=p + o - d * .12, axis=d)
            c = (at(*A, (z0 + z1) / 2) + at(*B_, (z0 + z1) / 2)) / 2 + out * .10; wraps(b, c - V(0, 0, .04), .062, .007, 4, k, (0, 0, 1))
        for z in (H + .48, H + .92): p, q = at(*A, z), at(*B_, z); d = unit(q - p); (logwood(b, [(0, 0), (.030, 0), (.034, .6), (.029, np.linalg.norm(q - p) + .26), (0, np.linalg.norm(q - p) + .26)], key_seed(seed, "r", k, z), n=10, checks=0, O=p - d * .13 + out * .075, axis=d) if not (k == 2) else [logwood(b, [(0, 0), (.028, 0), (.028, .30), (0, .30)], 5, n=10, checks=0, O=e_ + s_ * d * -.10 + out * .075, axis=s_ * d) for e_, s_ in ((p, 1), (q, -1))]); [wraps(b, at(*A, z) - V(0, 0, .045), .072, .008, 4, key_seed(seed, "wr", k, z), (0, 0, 1))]
    for y in (-.62, .62): logwood(b, [(0, 0), (.052, 0), (.056, .9), (.050, 1.8), (0, 1.8)], key_seed(seed, "b", y), n=12, checks=1, O=(-.90, y * 1.02 + .0, H - .165), axis=(1, 0, 0)); 
    for x in (-.40, 0, .40): logwood(b, [(0, 0), (.040, 0), (.042, .9), (.038, 1.7), (0, 1.7)], key_seed(seed, "j", x), n=10, checks=0, O=(x, -.85, H - .075), axis=(0, 1, 0))
    planks(b, -.82, .82, -.82, .82, key_seed(seed, "dk"), "u", H, .035, .13, .18, .010, joists=(-.40, 0, .40), rag=.03)
    for s in (-1, 1): p0, p1 = V(s * .21, 1.62, -.05), V(s * .19, .64, H + .95); logwood(b, [(0, 0), (.033, 0), (.034, 2), (.028, np.linalg.norm(p1 - p0)), (0, np.linalg.norm(p1 - p0))], key_seed(seed, "ls", s), n=10, checks=1, O=p0, axis=p1 - p0)
    for z in np.arange(.26, H + .02, .29): t = (z + .05) / (H + 1.0); y = 1.62 - .98 * t; rod(b, (-.25, y + .0, z), (.25, y, z), .017, TIMBER, key_seed(seed, "rg", z), 8); [wraps(b, (s * (.21 - .02 * t), y, z - .015), .037, .005, 2, 3) for s in (-1, 1)]
    ctx.hulls.append([(x, y, z) for x in (-.24, .24) for y, z in ((1.56, 0), (1.66, 0), (.61, H + .9), (.69, H + .9))]); ctx.hbox(-.82, .82, -.82, .82, H - .12, H); [ctx.hbox(*e, H, H + .95) for e in ((-.72, .72, -.74, -.62), (-.74, -.62, -.72, .72), (.62, .74, -.72, .72))]
    p = at(-1, -1, H + 1.0); rod(b, p - V(0, 0, .3), p + V(0, 0, 1.15), .020, TIMBER, 9, 8); G_ = np.array([[(p[0] + .02 + u, p[1] + .05 * math.sin(u * 9) * u * 2, p[2] + 1.08 - v * (1 - .55 * u / .6) - .07 * u) for v in np.linspace(0, .30, 5)] for u in np.linspace(0, .60, 13)]); slab_grid(b, G_, .003, TANNED, 10, grime=.6)       # pennant shows the wind
    return hdone(ctx, wet=False, pivot="centre, z = 0 at grade; ladder on +Y, seaward side on -Y; deck at 3.6 m", connections=[("ladder_foot", (0, 1.62, 0), (0, 1, 0)), ("deck", (0, .8, H), (0, 1, 0))], view=dict(az=-58, eye=1.6, ground_z=0), close=dict(at=(0, 0, 3.8), az=-52, pitch=0, dist=2.6), notes="One-person fishers' lookout on four lashed poles, 1.6 x 1.6 m deck at 3.6 m, steep ladder with a gap in the rail. The ladder needs a ladder volume or climbing logic.")
def drum_platform(seed):
    ctx = Ctx(seed); b = ctx.b; R, rise, n = 2.6, .175, 14; H = rise * n; Rs = 3.78; a0 = .20; da = .30 / 3.19; al = a0 + n * da; ae = al + .36
    drum_wall(b, 0, 2 * math.pi, (-.35, lambda z: R + .10 - .10 * min(1, max(0, z + .35) / .7)), [.35] * 7 + [.21], 1.9, key_seed(seed, "w"), .6, 1.05, moss=.14)
    zc = H - .14; g = np.random.default_rng(seed); drum_wall(b, 0, 2 * math.pi, (zc, lambda z: R + .07), [.14], 1.95, key_seed(seed, "cp"), .7, 1.1, moss=.12)
    for r0, r1, m, ph in ((1.30, 1.945, 13, .2), (.62, 1.295, 9, .1), (.0, .615, 1, 0)):               # paving in rings
        if m == 1: prism(b, ccw([(r1 * math.cos(t), r1 * math.sin(t)) for t in np.arange(20) * math.pi / 10]), (V(0, 0, H), I3), .12, LIME, 5, grime=.5); continue
        for k in range(m): t0, t1 = 2 * math.pi * k / m + ph + .005 / r0, 2 * math.pi * (k + 1) / m + ph - .005 / r0; ti = np.linspace(t0, t1, 6); lp = [(r1 * math.cos(t), r1 * math.sin(t)) for t in ti] + [(r0 * math.cos(t), r0 * math.sin(t)) for t in ti[::-1]]; bracket(b, (V(0, 0, H - .001 - g.uniform(0, .003)), I3), lp, .12, key_seed(seed, "pv", r0, k), LIME)
    masonry_box(b, -1.3, 1.3, -1.3, 1.3, H - .3, H - .10, 6); lathe(b, [(1.96, H - .11), (0, H - .11)], n=30, mat=GRIT, seed=7)
    for k in range(n):                                                     # stair wound round the drum
        t0, t1 = a0 + k * da, a0 + (k + 1) * da if k < n - 1 else ae; z = rise * (k + 1); ti = np.linspace(t0 - .012, t1, 5 if k == n - 1 else 3); lp = [(Rs * math.cos(t), Rs * math.sin(t)) for t in ti] + [((R - .02) * math.cos(t), (R - .02) * math.sin(t)) for t in ti[::-1]]; ring_stone(b, t0 - .010, t1 + .004, Rs + .02, Rs + .02, R - .02, z - rise, z, key_seed(seed, "tr", k), ch=.016, gap=.004, moss=.12, na=5 if k == n - 1 else 2); ctx.hulls.append([(r * math.cos(t), r * math.sin(t), q) for r in (R - .1, Rs) for t in (t0, t1) for q in (0, z)])
    for j in range(6 + 1):                                                 # masonry under the treads
        zb, zt_ = .35 * j, .35 * (j + 1); k0 = 2 * j + 2
        if k0 < n: L_ = (ae - (a0 + k0 * da)) * Rs; s = np.r_[0, np.cumsum(split_len(L_, .5, .9, np.random.default_rng(key_seed(seed, "u", j))))] / Rs + a0 + k0 * da; [ring_stone(b, p, q, Rs, Rs, R - .02, zb, min(zt_, H - rise), key_seed(seed, "us", j, i), moss=.16 if j == 0 else .08, na=3) for i, (p, q) in enumerate(zip(s[:-1], s[1:]))]
        if 2 * j + 1 < n: t0 = a0 + (2 * j + 1) * da; ring_stone(b, t0, t0 + da if 2 * j + 1 < n - 1 else ae, Rs, Rs, R - .02, zb, zb + rise, key_seed(seed, "uh", j), na=2)
    hp = lambda t: H * np.clip((t - a0) / (al - a0), 0, 1) + rise * .5 * ((t - a0) < n * da)
    T_ = np.linspace(a0 + .5 * da, ae - .02, 7); zp = [rise * (min(n - 1, int((t - a0) / da)) + 1) for t in T_]; pt = [V((Rs - .09) * math.cos(t), (Rs - .09) * math.sin(t), z) for t, z in zip(T_, zp)]
    def stanchion(c, h=.98): lathe(b, [(0, 0), (.050, 0), (.050, .012), (.030, .022), (.020, .05), (.017, .07), (.0165, h - .05), (.030, h - .03), (.034, h), (.030, h + .03), (0, h + .042)], c, n=12, mat=GIRON, seed=8, grime=.5)
    for c in pt: stanchion(c)
    tt = np.linspace(T_[0], T_[-1], 40); base = np.interp(tt, T_, zp)
    for q in (.50, .98): tube(b, np.stack([(Rs - .09) * np.cos(tt), (Rs - .09) * np.sin(tt), base + q], 1), .017 if q > .9 else .012, GIRON, 9, 9)
    e0, e1 = pt[-1], V((R - .10) * math.cos(ae), (R - .10) * math.sin(ae), H); [rod(b, e0 + (0, 0, q), e1 + (0, 0, q), .017 if q > .9 else .012, GIRON, 10, 9) for q in (.50, .98)]
    for i, (c0, c1) in enumerate(zip(pt[:-1], pt[1:])): ctx.hulls.append([tuple(c + V(u, v, w)) for c in (c0, c1) for u in (-.03, .03) for v in (-.03, .03) for w in (0, 1.0)])
    ctx.hulls.append([tuple(c + V(u, v, w)) for c in (e0, e1) for u in (-.03, .03) for v in (-.03, .03) for w in (0, 1.0)])
    gap0 = al - .02; A = np.linspace(ae, gap0 + 2 * math.pi, 15); Q = [V((R - .10) * math.cos(t), (R - .10) * math.sin(t), H) for t in A]
    for c in Q: stanchion(c, 1.02)
    tt = np.linspace(A[0], A[-1], 90)
    for q in (.36, .69, 1.02): tube(b, np.stack([(R - .10) * np.cos(tt), (R - .10) * np.sin(tt), 0 * tt + H + q], 1), .018 if q > 1 else .012, GIRON, 9, 11)
    for c0, c1 in zip(Q[:-1], Q[1:]): ctx.hulls.append([tuple(c + V(*(unit(c * (1, 1, 0)) * u)[:2], w)) for c in (c0, c1) for u in (-.03, .03) for w in (0, 1.06)])
    for t0, t1 in ((-2.05, -1.60), (-1.60, -1.15), (-1.15, -.70)): ti = np.linspace(t0 + .004, t1 - .004, 6); bracket(b, (V(0, 0, H + .46), I3), [(2.20 * math.cos(t), 2.20 * math.sin(t)) for t in ti] + [(1.76 * math.cos(t), 1.76 * math.sin(t)) for t in ti[::-1]], .10, key_seed(seed, "bn", t0), LIME); ctx.hulls.append([(r * math.cos(t), r * math.sin(t), z) for r in (1.76, 2.20) for t in (t0, t1) for z in (H, H + .46)])
    for t in (-1.95, -1.375, -.80): hew(b, (.30, .16, .36), (1.98 * math.cos(t), 1.98 * math.sin(t), H + .18), rot("z", t), LIME, key_seed(seed, "bl", t), r=.012, amp=.003, chips=.012, grime=.55)
    ctx.hulls.append([(R * math.cos(t), R * math.sin(t), z) for t in np.arange(16) * math.pi / 8 for z in (-.35, H)])
    return hdone(ctx, wet=False, pivot="axis of the drum, z = 0 at grade; stair starts at +X and rises anticlockwise, seaward bench on -Y; deck at 2.45 m", connections=[("stair_foot", (round(3.19 * math.cos(a0 - .1), 3), round(3.19 * math.sin(a0 - .1), 3), 0), (0, -1, 0)), ("deck", (0, 0, H), (0, 0, 1))], view=dict(az=38, eye=1.7, ground_z=0), close=dict(at=(0, -1.0, 3.0), az=-50, pitch=14, dist=3.2), notes="Round lookout of curved ashlar, 5.2 m across, deck at 2.45 m, reached by fourteen steps of 175 mm wound round the drum. Green iron railing with an opening at the stair head, curved stone bench facing the sea.")
