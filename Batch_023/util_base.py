"""Shared pieces of the water and utilities kit: big flanged mains, copper plumbing, taps, gauges, screw spindles, pump sets, lamps.

GRADE is z = 0. Two pipe systems that never mix:
  MAIN   cast iron, blue-green paint, outer radius 0.40 m, flange radius 0.52 m, axis 0.90 m above grade, 3 m modules, bends with 0.80 m radius.
  HOUSE  copper, outer radius 0.0175 m, 1 m modules, axis 0.045 m in front of the wall; the older town main ORRA-0247 (0.055 m radius) stays as it is."""
from harbor_base import *
def tex_copper_pipe(out, n=512):
    """Copper tube in daily use: brown, brighter where hands and cloths pass, a little green in the dirt. 0.5 m."""
    lo, mid, fine = fbm(n, 4, 4, 5, 991), fbm(n, 16, 18, 5, 992), fbm(n, 120, 120, 2, 993); dark = sstep(-.10, .40, lo * .6 + mid * .7); vg = sstep(.22, .50, fbm(n, 9, 9, 5, 994, .65)) * .75; a = ramp(np.clip(.5 + .35 * mid + .2 * fine, 0, 1), [(0, (.420, .235, .150)), (1, (.640, .385, .260))])
    a = mix(a, col(.205, .125, .090), dark * .70); a = mix(a, col(.330, .470, .400), vg); finish(out, "CopperPipe", .5, a, mid * .12 + fine * .07 + vg * .10, .34 + .22 * dark + .30 * vg + .05 * fine, np.clip(.96 - .30 * dark - .85 * vg, 0, 1), ao_px=(2, 4))
def tex_glaze(out, n=1024):
    """Slate-blue to grey-green running glaze with fine crackle; V runs up the pot, 0.5 m."""
    lo, mid, fine = fbm(n, 3, 3, 5, 961), fbm(n, 20, 6, 4, 962), fbm(n, 160, 160, 2, 963); F1, F2, I = worley(n, 30, 964); cr = sstep(.045, .0, warp(F2 - F1, lo * .02, mid * .01)); run = fbm(n, 44, 3, 4, 965); t = np.clip(.50 + .30 * lo + .28 * run + .10 * fine, 0, 1)
    rgb = ramp(t, [(0, (.120, .195, .215)), (.45, (.215, .315, .325)), (.8, (.355, .445, .415)), (1, (.520, .560, .480))]); sp = (fbm(n, 90, 90, 2, 966) > .52).astype(np.float32); rgb = mix(rgb, col(.23, .15, .10), blur(sp, .7) * .7); finish(out, "GlazedCeramic", .5, mix(rgb, col(.10, .12, .12), cr * .45), lo * .4 + run * .3 - cr * .15, .20 + .07 * fine + .16 * cr, ao_px=(2, 5))
def tex_terracotta(out, n=1024):
    """Fired red clay with throwing marks along U and pale lime bloom, 0.5 m."""
    lo, mid, fine = fbm(n, 4, 4, 5, 971), fbm(n, 6, 70, 3, 972), fbm(n, 180, 180, 2, 973); bl = sstep(.05, .55, lo + fbm(n, 12, 12, 5, 974) * .7); t = np.clip(.5 + .25 * mid + .2 * fine + .25 * lo, 0, 1); rgb = ramp(t, [(0, (.330, .170, .115)), (.5, (.480, .270, .190)), (1, (.605, .385, .285))]); finish(out, "Terracotta", .5, mix(rgb, col(.66, .56, .46), bl * .38), mid * .7 + fine * .2, .84 + .05 * fine, ao_px=(2, 6))
GLAZE = register_material("M_BM_GlazedCeramic", .5, tex_glaze); TERRA = register_material("M_BM_Terracotta", .5, tex_terracotta)      # the same maps as in Batch_010
MAIN = tint_instance(GIRON, "MainPipe", (.96, 1.27, 1.48), False)          # the pipes in the concept pictures are bluer and paler than the iron frames
PATINA, COPPER = COPPER, register_material("M_BM_CopperPipe", .5, tex_copper_pipe)     # sheet roofs go green, handled pipes stay brown
SIGNAL = tint_instance(PAINT, "SignalRed", (.36, .055, .040), True)            # hand wheels that people must find
PR, FR_, PZ, PM, PB = .40, .52, .90, 3., .80                                  # main: pipe radius, flange radius, axis height, module, bend radius
HR, HW = .0175, .045                                                           # house pipe: radius, distance of the axis from the wall
CLEAR = register_material("M_BM_HallGlass", 1., None, kind="glass", color=(.84, .90, .87))        # roof and wall glass of the iron halls, the same as in Batch_021
def tex_mirror(out, n=512):
    """Silvered glass strips of 0.25 m on a metal back, a little blind at the edges."""
    lo, mid, fine = fbm(n, 3, 3, 5, 1001), fbm(n, 14, 14, 5, 1002), fbm(n, 120, 120, 2, 1003); v = np.linspace(0, 4, n, endpoint=False)[:, None] % 1 * np.ones((1, n)); u = np.linspace(0, 2, n, endpoint=False)[None] % 1 * np.ones((n, 1)); e = np.minimum(np.minimum(v, 1 - v), np.minimum(u, 1 - u) * 2); gap = sstep(.030, .012, e); blind = np.clip(sstep(.16, .02, e + .05 * mid) * .7 + sstep(.25, .6, lo + .4 * mid) * .5, 0, 1)
    finish(out, "MirrorSilvered", 1., mix(mix(col(.78, .80, .80) * (1 + .05 * lo)[..., None], col(.40, .37, .30), blind * .75), col(.05, .05, .05), gap), -gap * .8 + fine * .01, np.clip(.06 + .40 * blind + .6 * gap + .02 * fine, 0, 1), np.clip(1 - .7 * blind - gap, 0, 1), ao_px=(1, 3))
def canvas(n, seed):
    x = np.arange(n); wx, wy = .5 + .5 * np.cos(2 * np.pi * x * 128 / n), .5 + .5 * np.cos(2 * np.pi * x * 128 / n); chk = ((x // (n // 256))[:, None] + (x // (n // 256))[None]) % 2; w = np.where(chk == 0, wx[None], wy[:, None]).astype(np.float32); return w, fbm(n, 4, 4, 5, seed), fbm(n, 14, 14, 5, seed + 1), fbm(n, 120, 160, 2, seed + 2)
def tex_canvas(out, n=1024):
    """Unbleached sailcloth, weathered, 1 m."""
    w, lo, mid, fine = canvas(n, 931); t = np.clip(.55 + .28 * lo + .22 * mid + .12 * fine, 0, 1); rgb = ramp(t, [(0, (.440, .400, .325)), (.5, (.610, .575, .490)), (1, (.735, .705, .620))]) * (.90 + .12 * w)[..., None]; stain = sstep(.18, .5, fbm(n, 5, 5, 5, 935)); finish(out, "SailCanvas", 1., mix(rgb, col(.41, .345, .25), stain * .40), w * .22 + mid * .2, .90 + .04 * fine, ao_px=(2, 4))
CANVAS = register_material("M_BM_SailCanvas", 1., tex_canvas)
def tex_willow(out, n=512):
    """Peeled and unpeeled willow rod, along U, 0.25 m."""
    lo, g, f = fbm(n, 3, 6, 4, 921), fbm(n, 4, 40, 3, 922), fbm(n, 30, 120, 2, 923); node = sstep(.93, .99, 1 - np.abs(fbm(n, 7, 2, 2, 924))); t = np.clip(.5 + .32 * lo + .26 * g + .18 * f, 0, 1)
    rgb = ramp(t, [(0, (.185, .132, .082)), (.5, (.325, .245, .160)), (1, (.485, .390, .270))]); finish(out, "WillowRod", .25, mix(rgb, col(.12, .078, .045), node * .7), g * .25 + node * .5 + f * .1, .62 + .1 * g, ao_px=(2, 5))

WILLOW = register_material("M_BM_WillowRod", .25, tex_willow)
P_OCH = tint_instance(PAINT, "Ochre", (.36, .235, .085), True)
def tex_fall(out, n=1024):
    """Water running over an iron crest: white streaks along V on green-blue, 1 m."""
    st, mid, lo = fbm(n, 70, 3, 4, 1011), fbm(n, 22, 2, 4, 1012), fbm(n, 5, 2, 4, 1013); br = fbm(n, 60, 14, 3, 1014); t = np.clip(.50 + .34 * st + .30 * mid + .18 * lo + .12 * br, 0, 1); rgb = ramp(t, [(0, (.060, .165, .160)), (.38, (.150, .300, .285)), (.62, (.420, .560, .540)), (1, (.800, .860, .850))])
    finish(out, "FallingWater", 1., rgb, st * .5 + mid * .6, np.clip(.12 + .30 * t, 0, 1), ao_px=(2, 5))
FALL = register_material("M_BM_FallingWater", 1., tex_fall)
MIRROR = register_material("M_BM_MirrorSilvered", 1., tex_mirror)
GLOW = register_material("M_BM_LampGlow", 1., kind="emissive", color=(1., .56, .22))                # the same glowing slot as in Batches 009 and 010
_gm23 = core.get_material
def _get_glow(name, texdir):
    import bpy
    new = name not in bpy.data.materials; m = _gm23(name, texdir)
    if new and name == GLOW: p = next(q for q in m.node_tree.nodes if q.type == "BSDF_PRINCIPLED"); p.inputs["Emission Color"].default_value = (1., .50, .18, 1); p.inputs["Emission Strength"].default_value = 9.
    return m
core.get_material = _get_glow
X3 = hk.X3; UP = V(0, 0, 1)

def perp(d): B = basis(d); return B[:, 0], B[:, 1]
def flange(b, c, d, r, R, seed, t=.045, n=12, br=.016, mat=MAIN, side=1, hub=True, bore=.30):
    """Flange whose sealing face is the plane through c with outward normal d. Bolt heads on the back. bore = depth of the open end; 0 = closed joint."""
    d = unit(d); c = V(*c); p = [(0 if not hub else r * .98, -t), (R - .006, -t), (R, -t + .006), (R, -.005), (R - .005, 0), *([(r * .80, 0), (r * .80, -bore), (0, -bore)] if bore else [(0, 0)])]; lathe(b, p, c, d, 40 if R > .2 else 24, mat, seed, grime=.55)
    if hub: lathe(b, [(r * .99, -t - .10 * R / .52), (r + .035 * R / .52, -t - .012), (r + .05 * R / .52, -t + .002)], c, d, 40 if R > .2 else 24, mat, seed + 1, grime=.6)
    u, v = perp(d); a = (np.arange(n) + .5) * 2 * math.pi / n; rr = (r + R) / 2 + (.02 if R > .2 else .001)
    for q in a: bolt(b, c + (u * math.cos(q) + v * math.sin(q)) * rr - d * t, -d, br, key_seed(seed, int(q * 100)), IRON)
def main_pipe(b, p0, p1, seed, r=PR, mat=MAIN, rings=(), n=36):
    """Straight barrel between two flange faces, with cast rings."""
    p0, p1 = V(*p0), V(*p1); L_ = np.linalg.norm(p1 - p0); d = (p1 - p0) / L_; s = np.r_[.03, np.arange(.35, L_ - .3, .35), L_ - .03]; rf = lambda P: P; lathe(b, [(r, q) for q in s], p0, d, n, mat, seed, grime=.45)
    for q in rings: lathe(b, [(r - .002, q - .045), (r + .012, q - .032), (r + .012, q + .032), (r - .002, q + .045)], p0, d, n, mat, seed + 3, grime=.6)
def bend(b, c, a, e, R, ang, seed, r=PR, mat=MAIN, seg=5, n=36):
    """Bend built from short cut rings like a boilermaker's elbow. c = centre of the bend, a = unit vector from c to the start, e = direction of travel at the start. Returns the end point and end direction."""
    c, a, e = V(*c), unit(a), unit(e); ax = np.cross(a, e); P = lambda q: c + (a * math.cos(q) + e * math.sin(q)) * R; D = lambda q: -a * math.sin(q) + e * math.cos(q); T = TILE_M[mat]; rg = np.random.default_rng(seed); w = np.arange(n + 1) * 2 * math.pi / n
    cut = np.linspace(0, ang, seg + 1); o = rg.random(2)
    for i in range(seg):
        q0, q1 = cut[i], cut[i + 1]; qm = (q0 + q1) / 2; dm, rm = D(qm), a * math.cos(qm) + e * math.sin(qm); cm = c + rm * R * math.cos((q1 - q0) / 2); ring_ = []
        for q in (q0, (q0 + q1) / 2, q1):             # straight cylinder of this ring cut by the radial planes
            nq = D(q); base = cm + (rm * np.cos(w)[:, None] + ax * np.sin(w)[:, None]) * r; t = ((c - base) @ nq) / (dm @ nq); ring_.append(base + dm * t[:, None])
        A = np.array(ring_); m = n + 1; nn = m * 3; I = np.arange(nn).reshape(3, m); F = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); uv = np.stack([np.tile(w * r, 3), np.concatenate([(A[k] - A[0]) @ dm + i * .3 for k in range(3)])], 1) / T + o; nrm = np.cross(A[0, 1] - A[0, 0], A[1, 0] - A[0, 0]); F = F if nrm @ rm > 0 else F[:, ::-1]; b.add(A.reshape(-1, 3), F, uv[F], [0, .05, .5, .35 + .3 * rg.random()], mat)
        if i: q = q0; nq = D(q); rad = a * math.cos(q) + e * math.sin(q); k_ = 1 / math.cos((q1 - q0) / 2); L_ = np.stack([P(q) + rad * r * math.cos(x) * k_ + ax * r * math.sin(x) for x in w[:-1]]); tube(b, L_, .011, mat, 6, key_seed(seed, "w", i), closed=True, grime=.8)
    return P(ang), D(ang)
def gauge(b, c, d, R, seed, face=.35):
    """Pressure gauge: brass case, pale dial, hand and glass rim. No figures on the dial."""
    d = unit(d); lathe(b, [(0, -.045 * R / .1), (R * .9, -.045 * R / .1), (R, -.03 * R / .1), (R, .004), (R * .94, .010), (R * .86, .004), (R * .85, -.004), (0, -.004)][:7], c, d, 28, BRASS, seed, grime=.35); lathe(b, [(R * .86, -.003), (0, -.003)], c, d, 28, PLASTER, seed + 1, grime=.2)
    u, v = perp(d); a = 2.2 + 2.6 * face; h = u * math.cos(a) + v * math.sin(a); O = V(*c) + d * .001; rod(b, O - h * R * .18, O + h * R * .68, R * .022, IRON, seed, 6); lathe(b, [(R * .09, -.002), (R * .09, .006), (0, .008)], O, d, 10, BRASS, seed)
    for k in range(9): q = 2.2 + 2.6 * 2 * (k / 8 - .5) * .9 + 1.3; w = u * math.cos(q) + v * math.sin(q); rod(b, O + w * R * .70, O + w * R * .80, R * .014, IRON, k, 5)
def brass_tap(b, p, out, seed, s=1., handle="T", drop=.075):
    """Bib tap: p = wall point, out = horizontal direction. Returns the mouth."""
    p, o = V(*p), unit(out); sd = np.cross(UP, o); L_ = .13 * s; lathe(b, [(0, 0), (.030 * s, 0), (.030 * s, .006 * s), (.014 * s, .012 * s), (.013 * s, L_ * .45), (.020 * s, L_ * .5), (.020 * s, L_ * .78), (.013 * s, L_ * .82)], p, o, 14, BRASS, seed, grime=.35)
    a = p + o * L_ * .64; lathe(b, [(.013 * s, .012 * s), (.014 * s, .040 * s), (.018 * s, .042 * s), (.018 * s, .052 * s), (.007 * s, .056 * s), (.006 * s, .085 * s), (0, .086 * s)], a, UP, 12, BRASS, seed + 1); h = a + UP * .080 * s
    if handle == "T": tube(b, [h - sd * .034 * s, h - sd * .02 * s + UP * .003, h + sd * .02 * s + UP * .003, h + sd * .034 * s], .0058 * s, BRASS, 8, seed)
    else: ring(b, h, .030 * s, .0048 * s, UP, BRASS, seed, n=18, seg=6); [rod(b, h, h + (o * math.cos(q) + sd * math.sin(q)) * .030 * s, .004 * s, BRASS, seed, 6) for q in (.5, 2.6, 4.7)]
    q = np.linspace(0, math.pi / 2, 7); c = p + o * L_ * .80 - UP * .045 * s; P = [p + o * L_ * .74] + [c + o * .045 * s * math.sin(x) + UP * .045 * s * math.cos(x) for x in q] + [c + o * .045 * s - UP * (drop * s - .03 * s)]; tube(b, P, np.r_[np.full(len(P) - 1, .0125 * s), .0135 * s], BRASS, 12, seed + 2, grime=.35); return P[-1]
def spindle(b, c, z0, z1, R, seed, rs=.030, wheel=IRON, spokes=5, pitch=.030, shut=False):
    """Rising screw with a hand wheel on top: smooth core, thread as a helix."""
    x, y = c; rod(b, (x, y, z0), (x, y, z1), rs * .80, IRON, seed, 12); n = int((z1 - z0 - .10) / pitch * 14); t = np.linspace(0, (z1 - z0 - .10) / pitch, n); tube(b, np.stack([x + rs * .86 * np.cos(2 * np.pi * t), y + rs * .86 * np.sin(2 * np.pi * t), z0 + .02 + t * pitch], 1), rs * .22, IRON, 5, seed, grime=.7)
    hand_wheel(b, (x, y, z1), R, (0, 0, 1), seed + 1, r=R * .075, n=spokes, mat=wheel, hub=R * .20); lathe(b, [(0, 0)] * shut + [(R * .12, 0), (R * .12, .03), (R * .06, .045), (0, .046)], (x, y, z1 + .03), UP, 8, BRASS, seed)
def copper_run(b, P, r, seed, sockets=(), clips=(), wall=None, mat=COPPER, n=12):
    """Copper pipe through points P with soldered sockets at the given indices; clips = [(point, wall direction)]."""
    tube(b, P, r, mat, n, seed, grime=.4)
    for k in sockets: p = V(*P[k]); d = unit(V(*P[min(k + 1, len(P) - 1)]) - V(*P[max(k - 1, 0)])); lathe(b, [(r, -r * 1.5), (r * 1.22, -r * 1.4), (r * 1.22, r * 1.4), (r, r * 1.5)], p, d, n, mat, seed + k, grime=.55)
    for i, (p, d, w) in enumerate(clips): pipe_clip(b, p, d, w, r, key_seed(seed, "cl", i))
def pipe_clip(b, p, d, w, r, seed, mat=BRASS):
    """Two-part clip: p = pipe axis, d = pipe direction, w = vector to the wall."""
    p, d, w = V(*p), unit(d), V(*w); L_ = np.linalg.norm(w); o = w / L_; s = np.cross(d, o); ring(b, p, r + .003, .0035, d, mat, seed, n=20, seg=6); lathe(b, [(r + .001, -.009), (r + .006, -.009), (r + .006, .009), (r + .001, .009)], p, d, 18, mat, seed, grime=.5); rod(b, p + o * r, p + o * (L_ - .002), .006, mat, seed, 8); lathe(b, [(.022, 0), (.022, .004), (.008, .008), (0, .008)], p + w, -o, 14, mat, seed)
    for e in (-1, 1): bolt(b, p + w + s * e * .015 - o * .004, -o, .0028, seed, IRON)
def flame(b, c, h, seed=0): return lathe(b, [(0, 0), (h * .16, h * .10), (h * .21, h * .28), (h * .15, h * .55), (h * .05, h * .85), (0, h)], c, UP, 10, GLOW, seed)
def street_lantern(b, top, R, h, seed, n=8, mat=None, glow=True):
    """Eight-sided hanging lantern, wider at the top like the ones in the concept art. top = eye of the ring; returns the height of the lowest point."""
    mat = mat or BLACKP; x, y, zt = top; ph = math.pi / n; z = lambda q: zt - h + q * h; O = (x, y, 0); r0, r1 = R * .52, R * .92; zb, zg = z(.14), z(.62)
    facet(b, n, [(0, zb - .012), (r0 * 1.12, zb - .012), (r0 * 1.12, zb + .010), (r0 * .95, zb + .016), (0, zb + .016)], O, mat, seed, ph); lathe(b, [(0, z(0)), (R * .09, z(.012)), (R * .05, z(.035)), (R * .14, z(.055)), (R * .24, z(.10)), (r0 * .8, zb - .010)], O, UP, 14, mat, seed)
    a = ph + np.arange(n) * 2 * math.pi / n; [ts(b, (x + r0 * math.cos(q), y + r0 * math.sin(q), zb + .01), (x + r1 * math.cos(q), y + r1 * math.sin(q), zg), .011, .011, mat, key_seed(seed, i), up=(-math.sin(q), math.cos(q), 0), checks=0, r=.0015) for i, q in enumerate(a)]
    facet(b, n, [(r0 * .97, zb + .014), (r1 * .97, zg)], O, HGLASS, seed, ph); facet(b, n, [(r1 * .95, zg), (r0 * .95, zb + .014)], O, HGLASS, seed, ph)
    facet(b, n, [(0, zg - .004), (r1 * 1.10, zg - .004), (r1 * 1.16, zg + .012), (r1 * 1.10, zg + .022), (r1 * .86, zg + h * .045), (r1 * .50, z(.77)), (r1 * .36, z(.80))], O, mat, seed, ph); facet(b, n, [(r1 * .372, z(.79)), (r1 * .372, z(.845)), (r1 * .42, z(.85)), (r1 * .42, z(.865)), (r1 * .14, z(.925)), (0, z(.93))], O, mat, seed + 1, ph)
    lathe(b, [(0, zb + .014), (R * .22, zb + .014), (R * .22, zb + .04), (R * .10, zb + .055), (R * .10, zb + .075), (0, zb + .075)], O, UP, 14, BRASS, seed); flame(b, (x, y, zb + .072), h * .17, seed) if glow else None; ring(b, (x, y, z(.965)), h * .035, .0045, (0, 1, 0), mat, seed, 14); return z(0)
def scrollwork(b, fr, spirals, r, mat, seed):
    """Forged scrolls in the plane of fr: each entry (cx, cy, R0, turns, start angle, sign) is an opening spiral."""
    O, Q = fr
    for i, (cx, cy, R0, tn, a0, sg) in enumerate(spirals): t = np.linspace(0, 1, int(20 * tn) + 6); a = a0 + sg * t * tn * 2 * math.pi; q = R0 * (1 - .80 * t); P = np.stack([cx + q * np.cos(a), cy + q * np.sin(a), 0 * a], 1) @ Q.T + O; sweep(b, P, r * 2.2, r * .9, Q[:, 2], mat, key_seed(seed, i), .5); lathe(b, [(0, -r * 1.2), (r * 1.5, -r * 1.2), (r * 1.5, r * 1.2), (0, r * 1.2)], P[-1], Q[:, 2], 10, mat, seed)
def crystal(b, prof, c, seed, n=8, mat=None): return lathe(b, prof, c, UP, n, mat or CLEAR, seed, grime=.1)
def bez(P, n=16):
    """Smooth curve through control points (Catmull-Rom)."""
    P = np.asarray(P, float); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); out = []
    for i in range(1, len(Q) - 2):
        t = np.linspace(0, 1, n, endpoint=i == len(Q) - 3)[:, None]; a, p, q, d = Q[i - 1:i + 3]; out.append(.5 * ((2 * p) + (-a + q) * t + (2 * a - 5 * p + 4 * q - d) * t ** 2 + (-a + 3 * p - 3 * q + d) * t ** 3))
    return np.vstack(out)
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
def staves(b, c, R0, R1, z0, z1, seed, n=30, t=.045, hoops=(), lid=None, open_=.12, mat=TIMBER):
    """Straight-staved vat with iron hoops. R0, R1 = outer radius at foot and head; open_ = depth of the inside that is modelled below the rim; the inside follows the taper of the outside.
    The joints are grooves that close at the inside; below the inner floor a plain core stands behind them, so that nobody looks through."""
    x, y = c; rg = np.random.default_rng(seed); H = z1 - z0; Ro = lambda z: R0 + (R1 - R0) * (z - z0) / H; ri = min(R1 - t - .002, Ro(z1 - open_) - .6 * t); dp = Ro(z1 - open_) - ri; e = np.cumsum(rg.uniform(.75, 1.25, n)); e = np.r_[0, e / e[-1]] * 2 * math.pi + rg.uniform(0, 1); g = min(.0022, .007 * R0) / R0; m = 4; A = np.array([1, 1, 1, 1, 0, 0, 0]) * g; e0, e1, e2 = min(.004, .2 * t), min(.010, .3 * t), min(.004, .15 * t)
    for k, (p, q) in enumerate(zip(e[:-1], e[1:])):
        d = rg.uniform(-.002, .003); zt = z1 + rg.uniform(-.006, .004); pr = [(R0 + d, z0), (R0 + (R1 - R0) * .5 + d, z0 + H / 2), (R1 + d - e0, zt - .004), (R1 + d - e1, zt), (R1 - t + e2, zt), (R1 - t, zt - .006), (ri, zt - open_)]
        W = np.linspace(p + A, q - A, m, axis=1); P = np.array([[(x + r * math.cos(w), y + r * math.sin(w), z) for w in a] for (r, z), a in zip(pr, W)]); I = np.arange(m * len(pr)).reshape(len(pr), m); F = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); s_ = np.r_[0, np.cumsum(np.hypot(*np.diff(np.array(pr), axis=0).T))]; uv = np.stack([np.repeat(s_, m), ((W - p) * R0).ravel()], 1) / TILE_M[mat] + rg.random(2); c_ = [0, .15 * rg.random(), rg.uniform(.45, .8), rg.random()]; b.add(P.reshape(-1, 3), F, uv[F], c_, mat)
        zf = pr[6][1]; ro = lambda z: float(np.interp(z, [v[1] for v in pr[:3]], [v[0] for v in pr[:3]])); rn = lambda z: float(np.interp(z, [zf, pr[5][1]], [ri, pr[5][0]])); up, dn = [zf] + [v for v in [pr[1][1]] if v > zf + .004], [z0] + [v for v in [pr[1][1]] if v < zf - .004] + [zf]
        S_ = [[(ro(u), u, 1), (ro(v), v, 1), (rn(v), v, 0), (rn(u), u, 0)] for u, v in zip(up[:-1], up[1:])] + [[(ro(up[-1]), up[-1], 1), (*pr[2], 1), (*pr[5], 0), (rn(up[-1]), up[-1], 0)], [(*pr[2], 1), (*pr[3], 1), (*pr[4], 0), (*pr[5], 0)]] + [[(ro(u), u, 1), (ro(v), v, 1), (Ro(v) - dp, v, 0), (Ro(u) - dp, u, 0)] for u, v in zip(dn[:-1], dn[1:])]
        for w, s in ((p, 1), (q, -1)):          # the narrow side faces, seen in the joints and at the rim: the whole section above the inner floor, a strip below it
            for o in S_: f = np.arange(4)[None][:, ::s]; b.add(np.array([(x + r * math.cos(w + s * g * i), y + r * math.sin(w + s * g * i), z) for r, z, i in o]), f, (np.array([(z - z0, Ro(z) - r) for r, z, i in o]) / TILE_M[mat])[f], c_, mat)
    lathe(b, [(ri + .006, z1 - open_), (0, z1 - open_)], (x, y, 0), UP, 40, mat, seed + 1, grime=.9); lathe(b, [(Ro(z) - dp - .001, z) for z in (z0, z1 - open_)], (x, y, 0), UP, 48, mat, seed + 2, grime=1.)
    for i, z in enumerate(hoops): r = lambda q: R0 + (R1 - R0) * (q - z0) / H + .003; h = .045; lathe(b, [(r(z - h / 2) - .006, z - h / 2), (r(z - h / 2) + .005, z - h / 2), (r(z + h / 2) + .005, z + h / 2), (r(z + h / 2) - .006, z + h / 2)], (x, y, 0), UP, 48, IRON, key_seed(seed, "h", i), grime=.8); w = rg.uniform(0, 6.28); [bolt(b, (x + (r(z) + .005) * math.cos(w + q), y + (r(z) + .005) * math.sin(w + q), z), (math.cos(w + q), math.sin(w + q), 0), .007, i) for q in (-.03, .03)]
def facet(b, n, prof, O, mat, seed, phase=0., grime=.5, moss=0., sides=None):
    """Flat-sided turned shape: prof = [(corner radius, z)], outer wall listed upwards; n stays the same in every LOD. sides = which faces to build."""
    P = np.asarray(prof, float); T = TILE_M[mat]; rg = np.random.default_rng(seed); O = V(*O); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P * (math.cos(math.pi / n), 1), axis=0).T))]
    for k in sides if sides is not None else range(n):
        a, c = phase + k * 2 * math.pi / n, phase + (k + 1) * 2 * math.pi / n; A, C_ = [np.c_[P[:, 0] * math.cos(q), P[:, 0] * math.sin(q), P[:, 1]] + O for q in (a, c)]; hw = P[:, 0] * math.sin(math.pi / n); m = len(P); i = np.arange(m - 1); o = rg.random(2); col_ = [0, moss * rg.uniform(.6, 1.2), grime * rg.uniform(.8, 1.2), rg.random()]
        W = np.vstack([A, C_]); uv = np.vstack([np.c_[-hw, s], np.c_[hw, s]]) / T + o; f = np.stack([i, i + m, i + 1 + m, i + 1], 1)
        for q in f:
            u_ = [q[0]]
            for w in q[1:]:
                if np.linalg.norm(W[w] - W[u_[-1]]) > 1e-6: u_.append(w)
            if np.linalg.norm(W[u_[0]] - W[u_[-1]]) < 1e-6: u_.pop()
            if len(u_) > 2: b.add(W[u_], np.arange(len(u_))[None], uv[u_][None], np.array(col_), mat)
def pail(b, c, seed, s=1., bail=0.):
    """Small stave pail; c = centre of the bottom. bail = tilt of the handle from upright (rad)."""
    x, y, z = c; staves(b, (x, y), .110 * s, .138 * s, z, z + .25 * s, seed, 13, .015 * s, (z + .05 * s, z + .20 * s), open_=.20 * s); lathe(b, [(0, z + .008), (.105 * s, z + .008)], (x, y, 0), UP, 18, TIMBER, seed + 1, grime=.9); h = .24 * s; a = np.linspace(0, math.pi, 13); tube(b, [(x + .140 * s * math.cos(q), y + .15 * s * math.sin(q) * math.sin(bail), z + h + .17 * s * math.sin(q) * math.cos(bail)) for q in a], .0045 * s, IRON, 6, seed)
    return V(x, y + .15 * s * math.sin(bail), z + h + .17 * s * math.cos(bail))
def pave(b, R, z, seed, poly, h=.42, lo=.5, hi=.9, moss=.12):
    """Flag paving at height z trimmed to a convex outline."""
    lo_, hi_ = np.min(poly, 0), np.max(poly, 0); L_ = hi_ - lo_; hs = split_len(L_[1], h * .85, h * 1.15, np.random.default_rng(seed)); e = ccw(poly); 
    def cl(p):
        for q, w in zip(e, np.roll(e, -1, 0)):
            d = w - q; n_ = V(d[1], -d[0]) / np.linalg.norm(d); p = clip_poly(p, n_, n_ @ q) if p is not None else None
        return p
    st = [(x0 + lo_[0], x1 + lo_[0], y0 + lo_[1], y1 + lo_[1], sid) for x0, x1, y0, y1, sid in courses(L_[0], hs, lo, hi, seed, 0, 0, False, 0.)]; wall_face(b, (V(0, 0, z), I3), st, depth=.10, joint=.010, clip=cl, rr=.014, dome=.006, amp=.004, chips=.014, spacing=.09, moss=moss)
def ngon(n, R, phase=0.): return np.array([(R * math.cos(phase + k * 2 * math.pi / n), R * math.sin(phase + k * 2 * math.pi / n)) for k in range(n)])
def round_lid(b, c, R, z, seed, t=.030, mat=TIMBER, w=.16, battens=True):
    """Board lid with two battens and a turned knob handle."""
    x, y = c; xs = np.arange(-R, R - 1e-6, 2 * R / max(3, round(2 * R / w))); d = xs[1] - xs[0]; circ = np.array([(R * math.cos(a), R * math.sin(a)) for a in np.arange(40) * math.pi / 20])
    for k, u in enumerate(xs):
        p = clip_poly(clip_poly(circ, (1, 0), u + d - .002), (-1, 0), -(u + .002))
        if p is not None and len(p) > 2 and abs(poly_area(p)) > 1e-4: prism(b, ccw(p), (V(x, y, z + t + .002 * (k % 2)), I3), t, mat, key_seed(seed, k), uvang=math.pi / 2, grime=.55, moss=.1)
    if battens: [tb(b, (V(x, y, z + t), I3), -math.sqrt(R * R - s * s * R * R) * .92, math.sqrt(R * R - s * s * R * R) * .92, s * R - .03, s * R + .03, 0, .024, mat, key_seed(seed, "b", s), checks=0, r=.004) for s in (-.5, .5)]
    lathe(b, [(0, 0), (.022, 0), (.015, .015), (.014, .03), (.028, .045), (.030, .060), (.020, .072), (0, .075)], (x, y, z + t), UP, 14, mat, seed, grime=.6)
def arch_ring(b, fr, r0, r1, depth, n, seed, a0=0., a1=math.pi, mat=LIME, moss=.1, key=.0):
    """Voussoirs of a round arch in the plane of fr, centre at its origin; front at w = 0. key = extra height of the middle stone."""
    e = np.linspace(a0, a1, n + 1); g = .004
    for k in range(n): R = r1 + (key if k == n // 2 else (.012 if k % 2 else 0)); a = np.linspace(e[k] + g / r0, e[k + 1] - g / r0, 4); q = [(R * math.cos(t), R * math.sin(t)) for t in a] + [(r0 * math.cos(t), r0 * math.sin(t)) for t in a[::-1]]; d = .012 * (k % 2 == 0) + (.02 if k == n // 2 and key else 0); bracket(b, (fr[0] + fr[1][:, 2] * d, fr[1]), q, depth + d, key_seed(seed, k), mat)
def udone(ctx, **k): return hdone(ctx, wet=False, **k)
