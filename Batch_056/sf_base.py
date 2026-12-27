"""Shared parts of the sheltered, rain-exposed and repaired street furniture (ORRA-1761 to 2780): materials and helpers on top of the parts of Batch_026."""
import bpy
import kit_tint
from kit_tint import tint_instance, TINTS, PAINT
import orra_core as core
from civ_base import *
from orra_core import finish, fbm, sstep, mix, ramp, col, worley, warp, blur, register_material
WPIV = "on the wall face (y = 0), street side to -Y"

# ---------------------------------------------------------------- materials (names and pictures as in the earlier batches)
def capture(fn, n):
    """Run a core texture builder but keep its arrays instead of writing PNGs."""
    box = {}; old = core.finish
    core.finish = lambda out, name, size, rgb, H, rough, metal=0., **k: box.update(rgb=np.asarray(rgb, np.float32), H=np.asarray(H, np.float32), rough=np.asarray(rough, np.float32))
    try: fn(None, n)
    finally: core.finish = old
    return box

def tex_clay(out, n=1024):
    lo, mid, fine = fbm(n, 4, 4, 5, 341), fbm(n, 18, 18, 5, 342, .58), fbm(n, 180, 180, 2, 343); H = mid * .9 + fine * .3 + lo * .5; t = np.clip(.5 + .4 * lo + .45 * mid, 0, 1)
    rgb = ramp(t, [(0, (.27, .175, .145)), (.4, (.385, .25, .20)), (.75, (.475, .325, .26)), (1, (.55, .41, .335))]); rgb *= (1 + fine * .12)[..., None]
    li = sstep(.13, .33, warp(fbm(n, 12, 12, 6, 344, .62), fine * .004, mid * .006)); rgb = mix(rgb, mix(np.broadcast_to(col(.49, .50, .455), rgb.shape), col(.25, .255, .225), sstep(-.1, .2, fbm(n, 6, 6, 3, 345))), li * .50)
    finish(out, "ClayRoofTile", 1.0, rgb, H, .82 + .08 * mid)
def tex_slate(out, n=1024):
    lo, mid, fine = fbm(n, 4, 4, 5, 351), fbm(n, 14, 22, 6, 352, .6), fbm(n, 190, 190, 2, 353); cl = np.floor((warp(fbm(n, 5, 9, 5, 354), mid * .02, lo * .02) * .5 + .5) * 9) / 9   # cleft steps
    H = blur(cl.astype(np.float32), 1.0) * 5 + mid * .7 + fine * .2; t = np.clip(.5 + .35 * lo + .3 * mid + (cl - .5) * .5, 0, 1)
    rgb = ramp(t, [(0, (.215, .235, .26)), (.5, (.315, .335, .36)), (1, (.43, .445, .455))]); rgb = mix(rgb, col(.39, .325, .27), sstep(.12, .5, fbm(n, 6, 6, 5, 355)) * .30); rgb *= (1 + fine * .10)[..., None]
    finish(out, "RoofSlate", 1.0, rgb, H, .60 + .12 * mid)
def tex_paint(out, n=1024):
    """Neutral paint over timber, grain along U. ORM blue = TINT MASK (1 = paint, 0 = bare wood); metallic is always 0."""
    src = capture(core.tex_timber, n); g, fl = src["H"], fbm(n, 90, 90, 2, 361); a = fbm(n, 5, 34, 6, 362, .6); m = np.clip(sstep(-.36, -.24, a + g * .10 + fl * .10), 0, 1)
    rgb = mix(np.clip(src["rgb"] * .92, 0, 1), ramp(np.clip(.5 + .5 * fbm(n, 6, 20, 5, 363) + g * .12, 0, 1), [(0, (.66, .655, .64)), (1, (.84, .835, .82))]), m); H = g * .5 + blur(m, .8) * .8
    finish(out, "PaintedTimber", 1.0, rgb, H, .58 + .26 * (1 - m) + .06 * fl, m, ao_px=(2, 6))

def tex_lead(out, n=1024):
    """Old sheet lead: dull blue-grey with pale carbonate bloom, dressing marks and dark run lines."""
    lo, mid, fine = fbm(n, 3, 3, 5, 821), fbm(n, 14, 14, 5, 822, .58), fbm(n, 160, 160, 2, 823); run = warp(fbm(n, 40, 4, 4, 824), mid * .02, lo * .02); d = worley(n, 34, 825)[0]; bl = sstep(-.05, .45, lo * .6 + mid * .5 + run * .4)
    rgb = ramp(np.clip(.5 + .4 * mid + .3 * run, 0, 1), [(0, (.20, .205, .215)), (.5, (.285, .295, .305)), (1, (.37, .38, .385))]); rgb = mix(rgb, col(.50, .51, .505), bl * .24) * (1 + fine * .05)[..., None]
    finish(out, "LeadSheet", 1.0, rgb, lo * 1.2 + mid * .5 + fine * .08 - sstep(.5, .1, d) * .7, .56 + .20 * bl + .05 * fine, np.clip(.30 - bl * .3, 0, 1), ao_px=(3, 9))
def tex_copper_pipe(out, n=512):
    """Copper tube in daily use: brown, brighter where hands and cloths pass, a little green in the dirt. 0.5 m."""
    lo, mid, fine = fbm(n, 4, 4, 5, 991), fbm(n, 16, 18, 5, 992), fbm(n, 120, 120, 2, 993); dark = sstep(-.10, .40, lo * .6 + mid * .7); vg = sstep(.22, .50, fbm(n, 9, 9, 5, 994, .65)) * .75; a = ramp(np.clip(.5 + .35 * mid + .2 * fine, 0, 1), [(0, (.420, .235, .150)), (1, (.640, .385, .260))])
    a = mix(a, col(.205, .125, .090), dark * .70); a = mix(a, col(.330, .470, .400), vg); finish(out, "CopperPipe", .5, a, mid * .12 + fine * .07 + vg * .10, .34 + .22 * dark + .30 * vg + .05 * fine, np.clip(.96 - .30 * dark - .85 * vg, 0, 1), ao_px=(2, 4))
def tex_mirror(out, n=512):
    """Silvered glass strips of 0.25 m on a metal back, a little blind at the edges."""
    lo, mid, fine = fbm(n, 3, 3, 5, 1001), fbm(n, 14, 14, 5, 1002), fbm(n, 120, 120, 2, 1003); v = np.linspace(0, 4, n, endpoint=False)[:, None] % 1 * np.ones((1, n)); u = np.linspace(0, 2, n, endpoint=False)[None] % 1 * np.ones((n, 1)); e = np.minimum(np.minimum(v, 1 - v), np.minimum(u, 1 - u) * 2); gap = sstep(.030, .012, e); blind = np.clip(sstep(.16, .02, e + .05 * mid) * .7 + sstep(.25, .6, lo + .4 * mid) * .5, 0, 1)
    finish(out, "MirrorSilvered", 1., mix(mix(col(.78, .80, .80) * (1 + .05 * lo)[..., None], col(.40, .37, .30), blind * .75), col(.05, .05, .05), gap), -gap * .8 + fine * .01, np.clip(.06 + .40 * blind + .6 * gap + .02 * fine, 0, 1), np.clip(1 - .7 * blind - gap, 0, 1), ao_px=(1, 3))
def tex_iron_rust(out, n=1024):
    """Green paint that rain and salt have lifted: islands of chalky paint on brown iron, rust run-off along V."""
    lo, mid, fine = fbm(n, 3, 3, 5, 2611), fbm(n, 14, 14, 5, 2612, .6), fbm(n, 160, 160, 2, 2613); k = lo * .55 + mid * .55 + fbm(n, 40, 40, 4, 2614, .65) * .45; paint = sstep(-.02, .05, k); edge = np.clip(blur(paint.astype(np.float32), 4) * 2, 0, 1) * (1 - paint)
    green = ramp(np.clip(.5 + .4 * lo + .3 * mid, 0, 1), [(0, (.170, .225, .196)), (.6, (.265, .345, .300)), (1, (.375, .450, .395))]); run = sstep(.05, .5, fbm(n, 60, 4, 4, 2616) + .4 * lo); green = mix(green, col(.30, .205, .135), run * .55)
    rust = ramp(np.clip(.5 + .55 * mid + .5 * fine, 0, 1), [(0, (.130, .080, .056)), (.5, (.275, .158, .098)), (1, (.430, .268, .158))]); finish(out, "IronPaintRusted", 1.0, mix(rust, green, paint), paint * .45 + mid * .20 + fine * (.30 - .22 * paint) + edge * .1, .86 - .30 * paint + .10 * run * paint + .04 * fine, 0. * lo, ao_px=(2, 5))

CLAYT = register_material("M_BM_ClayRoofTile", 1., tex_clay); SLATER = register_material("M_BM_RoofSlate", 1., tex_slate); register_material(PAINT, 1., tex_paint)
LEAD = register_material("M_BM_LeadSheet", 1., tex_lead); CUP = register_material("M_BM_CopperPipe", .5, tex_copper_pipe); MIRROR = register_material("M_BM_MirrorSilvered", 1., tex_mirror); RIRON = register_material("M_BM_IronPaintRusted", 1., tex_iron_rust)
OPAL = register_material("M_BM_OpalGlass", 1., kind="emissive", color=(1., .80, .52)); AMBER = register_material("M_BM_AmberGlass", 1., kind="glass", color=(.86, .56, .20))
SILVER = tint_instance(TIMBER, "Silver", (1.55, 1.62, 1.72)); TNEW = tint_instance(TIMBER, "Replaced", (1.62, 1.34, .98)); LNEW = tint_instance(LIME, "Replaced", (1.20, 1.14, 1.04)); SHEETCU = tint_instance(CUP, "SheetBrown", (.80, .68, .62)); CLAYNEW = tint_instance(CLAYT, "Replaced", (1.28, .98, .82)); SLATENEW = tint_instance(SLATER, "Replaced", (1.45, 1.42, 1.38))
P_GREEN = tint_instance(PAINT, "DeepGreen", (.095, .150, .118), True); P_CREAM = tint_instance(PAINT, "Cream", (.80, .72, .55), True); BLACKP = tint_instance(GIRON, "Black", (.52, .40, .42)); GREENGLZ = tint_instance(GLAZE, "LeafGreen", (.80, 1.02, .58))
Y_RED, Y_BLUE, Y_OCHRE, Y_GREEN = (tint_instance(ROPE, n_, c_) for n_, c_ in (("DyedRed", (1.05, .30, .22)), ("DyedBlue", (.30, .46, .62)), ("DyedOchre", (1.30, .82, .30)), ("DyedGreen", (.46, .62, .36))))
_gm = core.get_material
def get_material(name, texdir):
    new = name not in bpy.data.materials; m = _gm(name, texdir)
    if new and name == OPAL: p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Emission Color"].default_value = (1., .66, .34, 1); p.inputs["Emission Strength"].default_value = 1.1; p.inputs["Roughness"].default_value = .25
    return m
core.get_material = get_material

# ---------------------------------------------------------------- helpers
SK = dict(r=.018, step=.07, amp=.005, chips=.013, moss=.15)                               # dressed stone
OLDS = dict(r=.030, step=.055, amp=.009, chips=.026, moss=.45, wet=.25)                   # old, rounded stone
W5 = dict(step=(.16, .05, .05), r=.009, amp=.0032, chips=.008, grime=.60)                 # timber after many wet winters
NK = dict(step=(.18, .06, .06), r=.004, amp=.0007, chips=.0, grime=.20)                   # new repair timber
def ccw(p):
    q = A(p, float); a = float((q[:, 0] * np.roll(q[:, 1], -1) - q[:, 1] * np.roll(q[:, 0], -1)).sum()); return q if a > 0 else q[::-1]
def soak(b, seed, wet=.45, moss=.55, top=.9, run=.45):
    """Rain-exposed look: wet all over, moss low down and on the side away from the sun, dark run-off lines. Call before leaves are added."""
    def fn(V, C):
        C = C.copy(); n = noise3(V * 2.7 + seed % 71, 5) * .5 + noise3(V * 10 + seed % 53, 6) * .25; k = sstep(top, 0, V[:, 2]); r_ = sstep(.15, .7, noise3(np.stack([V[:, 0] * 22, V[:, 1] * 22, V[:, 2] * 1.1], 1) + seed % 37, 7)); C[:, 0] = np.maximum(C[:, 0], np.clip(wet * (.75 + .6 * n) + .35 * k, 0, 1)); C[:, 2] = np.clip(C[:, 2] + run * r_ + .25 * k, 0, 1); C[:, 1] = np.clip(C[:, 1] + moss * (.25 + .75 * k) * np.clip(.35 + 1.3 * n, 0, 1), 0, .95); return C
    return b.paint(fn)
def arcblock(b, r0, r1, a0, a1, z0, z1, mat, seed, c=(0, 0), gap=.005, new=False, tilt=0., **k):
    """Stone of a round course: a block bent on a circle round c. a0 < a1 in radians, counter-clockwise."""
    rm = (r0 + r1) / 2; q = PBuf(); kk = {**SK, **k}; block(q, ((a1 - a0) * rm - gap, r1 - r0, z1 - z0 - gap * .6), ((a0 + a1) / 2 * rm, rm, (z0 + z1) / 2), mat=mat, seed=seed, **{**kk, "step": min(kk["step"], .075)}); f = lambda V: np.stack([c[0] + V[:, 1] * np.cos(V[:, 0] / rm), c[1] + V[:, 1] * np.sin(V[:, 0] / rm), V[:, 2] + tilt * (V[:, 1] - rm)], 1); q.deform(f); return b.merge(flipped(q))
def flipped(q):
    """Polar bending turns the faces inside out; put them right again (one closed solid per buffer)."""
    V = np.concatenate(q.V); vol = 0.
    for F in q.F: v = V[np.where(F >= 0, F, F[:, :1])]; vol += float(np.einsum("ij,ij->i", v[:, 0] - V.mean(0), np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0])).sum() + np.einsum("ij,ij->i", v[:, 0] - V.mean(0), np.cross(v[:, 2] - v[:, 0], v[:, 3] - v[:, 0])).sum())
    if vol < 0:
        for i, (f, u) in enumerate(zip(q.F, q.U)): o = np.where(f[:, 3:] >= 0, [[3, 2, 1, 0]], [[2, 1, 0, 3]]); q.F[i] = np.take_along_axis(f, o, 1); q.U[i] = np.take_along_axis(u, o[..., None], 1)
    return q
def cramp(b, p0, p1, seed, n=Z, w=.022, mat=IRON):
    """Iron cramp let into two stones, its ends run in with lead."""
    p0, p1, n = A(p0, float), A(p1, float), unit(n); e = unit(p1 - p0); beam(b, p0 - e * .012 + n * .003, p1 + e * .012 + n * .003, w, .009, mat, seed, up=n, **IP); [lathe(b, [(0, -.002), (w * 1.15, -.002), (w * 1.05, .0045), (0, .0055)], p, n, 12, LEAD, key_seed(seed, i), closed=False) for i, p in enumerate((p0, p1))]; return b
def staples(b, P, N, D, seed, L=.034, r=.0019, mat=IRON):
    """Wire staples across a mended crack: P points on the crack, N outward normals, D directions across the crack."""
    for i, (p, n, d) in enumerate(zip(A(P, float), A(N, float), A(D, float))): n, d = unit(n), unit(d); tube(b, [p - d * L / 2 - n * .003, p - d * L / 2 + n * r * .9, p - d * L * .25 + n * r * 1.6, p + d * L * .25 + n * r * 1.6, p + d * L / 2 + n * r * .9, p + d * L / 2 - n * .003], r, mat, 6, key_seed(seed, i))
    return b
def strap(b, p0, p1, n, w, seed, t=.007, mat=IRON, bolts=2, r=.010):
    """Flat iron strap on a surface with normal n, bolted at its ends."""
    p0, p1, n = A(p0, float), A(p1, float), unit(n); e = unit(p1 - p0); L = np.linalg.norm(p1 - p0); beam(b, p0 + n * t * .45, p1 + n * t * .45, w, t, mat, seed, up=n, **IP); [bolt(b, p0 + e * q + n * t * .94, n, r, key_seed(seed, i)) for i, q in enumerate(np.linspace(min(.035, L * .2), L - min(.035, L * .2), bolts))]; return b
def hoop(b, w, d, z, h, seed, c=(0, 0), t=.007, mat=IRON, bolts=1, r=.008):
    """Flat iron band round a square post of w x d."""
    for s in (-1, 1): beam(b, (c[0] - w / 2 - t, c[1] + s * (d / 2 + t * .45), z), (c[0] + w / 2 + t, c[1] + s * (d / 2 + t * .45), z), t, h, mat, key_seed(seed, "a", s, z), **IP); beam(b, (c[0] + s * (w / 2 + t * .45), c[1] - d / 2, z), (c[0] + s * (w / 2 + t * .45), c[1] + d / 2, z), t, h, mat, key_seed(seed, "b", s, z), **IP)
    for s in (-1, 1) if bolts else (): bolt(b, (c[0], c[1] + s * (d / 2 + t * .94), z), (0, s, 0), r, seed)
    return b
def scarf(b, x, y, z, w, d, lo, hi, seed, L=.36, axis="x"):
    """Post cut on a slope at height z: old part above, new foot below, two bolted iron plates. Returns nothing; lo and hi are the ends of the post."""
    e = A([1., 0, 0]) if axis == "x" else A([0, 1., 0]); f = A([0, 1., 0]) if axis == "x" else A([1., 0, 0]); we, wf = (w, d) if axis == "x" else (d, w); fr = np.stack([e, Z, np.cross(e, Z)], 1); c = A([x, y, 0.]); o = c - np.cross(e, Z) * -wf / 2
    prism(b, [(-we / 2, lo), (we / 2, lo), (we / 2, z + L / 2), (-we / 2, z - L / 2)], (c + np.cross(e, Z) * wf / 2, fr), wf, TNEW, key_seed(seed, "n"), math.pi / 2, grime=.2); prism(b, [(-we / 2, z - L / 2 + .003), (we / 2, z + L / 2 + .003), (we / 2, hi), (-we / 2, hi)], (c + np.cross(e, Z) * wf / 2, fr), wf, TIMBER, key_seed(seed, "o"), math.pi / 2, grime=.6)
    for s in (-1, 1): strap(b, c + f * s * wf / 2 + Z * (z - L * .72), c + f * s * wf / 2 + Z * (z + L * .72), f * s, .046, key_seed(seed, "p", s), bolts=4, r=.009)
    return b
def cupglass(b, c, R, H, seed, mat=GLASS):
    """Open glass cup with a candle stump in it."""
    lathe(b, [(0, 0), (R * .70, 0), (R * .80, .006), (R, H * .5), (R * 1.02, H), (R * .97, H + .002), (R * .94, H - .002), (R * .92, H * .5), (R * .72, .010), (0, .010)], c, Z, 26, mat, seed, closed=False, grime=.1); lathe(b, [(0, .0105), (R * .62, .0105), (R * .62, H * .42), (R * .50, H * .46), (0, H * .44)], c, Z, 16, WAX, seed, closed=False); return flame(b, A(c, float) + Z * H * .44, H * .55, seed)
def drink_cup(b, c, R, H, seed, mat=BRASS, R3=None):
    """Drinking cup with a rolled rim and a flat handle."""
    q = PBuf(); lathe(q, [(0, 0), (R * .82, 0), (R * .86, .004), (R, H - .003), (R * 1.03, H), (R * .98, H + .001), (R * .95, H - .004), (R * .81, .006), (0, .005)], n=24, mat=mat, seed=seed, closed=False, grime=.3); a = np.linspace(-1.25, 1.25, 12); tube(q, np.stack([R * .88 + H * .30 * np.cos(a) - H * .05, 0 * a, H * .50 + H * .30 * np.sin(a)], 1), .0032, mat, 7, seed); return b.merge(q.xform(np.eye(3) if R3 is None else R3, A(c, float)))
def slates(b, O, along, down, width, length, seed, mat=SLATER, moss=.4, new=()):
    """Slate courses on a slope; new = set of rows that were laid again with pale slate."""
    a, d = unit(along), unit(down); n = np.cross(a, d); n = n if n[2] > 0 else -n; g = np.random.default_rng(seed); expo = .135; rows = int(math.ceil((length - .02) / expo)); ln = .255
    for m_, pick in ((mat, lambda i, x: (i, int(x / .6)) not in new), (SLATENEW, lambda i, x: (i, int(x / .6)) in new)):
        S, P, Q = [], [], []; g = np.random.default_rng(seed)
        for i in range(rows):
            x = 0.
            for wd in split_len(width, .15, .235, g):
                j1, j2, j3 = g.uniform(-.006, .006), g.uniform(0, .002), g.uniform(-.015, .015)
                if pick(i, x + wd / 2): t = .052 + j3 * .3; dx = d * math.cos(t) + n * math.sin(t); nz = n * math.cos(t) - d * math.sin(t); top = min(i * expo, length - ln); S.append((ln, wd - .004, .0085)); P.append(A(O, float) + a * (x + wd / 2) + d * (top + ln / 2 + j1) + n * (.0165 + j2 + .0022 * (i % 2))); Q.append(np.stack([dx, np.cross(nz, dx), nz], 1))
                x += wd
        if S: lobox(b, S, P, A(Q), m_, key_seed(seed, m_), .0018, .5, moss=moss if m_ == mat else .05, wet=.15)
    return b
def dome_sheet(b, R, z0, h, seed, mat=COPPER, n=40, c=(0, 0, 0), lip=.02, t=.003, ribs=0, power=1.):
    """Round sheet-metal hood, open below: outer skin, drip edge, inner skin."""
    q = np.linspace(0, np.pi / 2, 9); o = [(R, z0), (R + .002, z0 + lip * .4)] + [(R * math.cos(a) ** power if a < 1.57 else 0., z0 + lip + h * math.sin(a)) for a in q]; i_ = [(max(r - t, 0.) if r else 0., z - t) for r, z in o[2:][::-1]] + [(R - t, z0)]; o[-1] = (0., o[-1][1]); i_[0] = (0., i_[0][1]); f = (lambda th, r: r * (1 + .014 * np.cos(ribs * th) * (r > R * .2))) if ribs else None
    return lathe(b, i_ + o, c, Z, n, mat, seed, closed=False, rfn=f, grime=.4)
def hank(b, c, H, mat, seed, r=.0070, W=.045, n=6):
    """Hank of dyed yarn hanging over a pole at c (pole along X)."""
    g = np.random.default_rng(seed); c = A(c, float)
    for i in range(n): x = (i - (n - 1) / 2) * .0125 + g.normal(0, .001); h = H * g.uniform(.95, 1.04); R_ = .030 + .004 * (i % 3); a = np.linspace(0, np.pi, 9); f = 1 - .22 * abs(i - (n - 1) / 2) / n; w = W * f; P = [(x, R_ * math.cos(t), R_ * math.sin(t)) for t in a] + [(x * .85, -R_ - .002, -h * .30), (x * .8, -w * .78, -h * .70)] + [(x * .8, -w * .78 * math.cos(t), -h + w * .80 - w * .80 * math.sin(t)) for t in np.linspace(.35, np.pi - .35, 7)] + [(x * .8, w * .78, -h * .70), (x * .85, R_ + .002, -h * .30)]; tube(b, c + A(P), r, mat, 5, key_seed(seed, i), closed=True, grime=.25)
    for y in (-1, 1): wrap(b, c + A([0, y * .024, -H * .52]), Z, .026, .003, 3, .007, key_seed(seed, "w", y), LINEN)
    return b
def round_top(b, R, z, t, w, seed, mats, c=(0, 0), hole=0.):
    """Round table top from straight boards, each cut to the circle."""
    a = np.arange(48) * 2 * np.pi / 48; C = np.stack([R * np.cos(a), R * np.sin(a)], 1); n = int(math.ceil(2 * R / w)); w = 2 * R / n
    for i in range(n):
        y0, y1 = -R + i * w + .0012, -R + (i + 1) * w - .0012; q = clip_poly(clip_poly(C, A([0, 1.]), y1), A([0, -1.]), -y0)
        if q is not None and len(q) > 2: prism(b, q, (A([c[0], c[1], z]), np.eye(3)), t, mats[i % len(mats)], key_seed(seed, i), grime=.35)
    return b
def arcslat(b, r, a0, a1, z, w, h, mat, seed, c=(0, 0), n=16):
    """Bent seat board along a circle."""
    a = np.linspace(a0, a1, n); P = np.stack([c[0] + r * np.cos(a), c[1] + r * np.sin(a), 0 * a + z], 1); S_ = np.stack([np.cos(a), np.sin(a), 0 * a], 1); return sweep(b, P, S_, np.broadcast_to(Z, P.shape), w, h, mat, seed, 10, 5., .35)
def corr(b, P0, P1, r, seed, mat=CUP, seg=14, wob=0.): return tube(b, path(seed, [P0, (A(P0, float) + A(P1, float)) / 2, P1], wob, 6), r, mat, seg, seed, grime=.45)
def clip_ring(b, c, r, n, seed, mat=IRON):
    """Pipe clip with its stud into the wall; n points away from the wall."""
    c, n = A(c, float), unit(n); lathe(b, [(r + .001, -.011), (r + .006, -.011), (r + .006, .011), (r + .001, .011)], c, Z, 20, mat, seed); return rod(b, c - n * (r + .004), c - n * (r + .045), .006, mat, seed)

# ---------------------------------------------------------------- ferns and rushes (from Batch_031)
def on_(q, t): q = A(q); return np.stack([np.interp(t, np.linspace(0, 1, len(q)), q[:, j]) for j in range(3)], -1)
def stem(b, q, r0, r1, seed, cell="stalk_green", seg=4, sway=(0, .8), phase=None, k=99, sp=(.07, .15)):
    f = np.random.default_rng(seed).random() if phase is None else phase; limb(b, q, np.linspace(r0, r1, len(q)), ATLAS, seed, seg=seg, cell=CELL[cell], k_sp=k, sp=sp, sway=sway, phase=f); return f
def frond(b, root, a, tilt, bend, L, wmax, seed, m=20, cell="fern", stalk="stalk_green", phase=0., fall=1.5, r=.0045, t0=.17, droop=.22, shade=.45, tpl=PINNA, pw=.62):
    """Feathered fern leaf."""
    g = np.random.default_rng(seed); q = arc(root, a, tilt, bend, L, 14, fall); stem(b, q, r, r * .25, seed, stalk, 3, (0, .8), phase, 99, (.07, .12)); t = np.linspace(t0, .985, m); p = on_(q, t); T = nrm(np.gradient(p, axis=0)); S = A([-math.sin(a), math.cos(a), 0]); N = nrm(np.cross(T, np.broadcast_to(S, T.shape))); N = N * np.sign(N[:, 2:] + 1e-9) if abs(tilt + bend) < 2.2 else N * np.sign(N[0, 2] + 1e-9); w = wmax * np.sin(np.clip((t - t0 + .07) / (1.02 - t0 + .04), 0, 1) ** pw * np.pi) ** .9 + wmax * .06
    for sg in (-1, 1): leaves(b, p, nrm(S * sg + T * (.28 + .5 * t[:, None]) - N * .10), N, w * g.uniform(.92, 1.08, m), np.clip(w * .27, wmax * .05, wmax * .22), CELL[cell], tpl, droop, N * .4 + UP, .4, np.clip(shade - .5 * t, .03, 1), .2 + .55 * t, phase, g.random(m))
    return q
def fern(b, c, n, L, seed, w=.075, tilt=(.35, 1.05), a=None):
    """Fern plant with n fronds; a = (centre, half width) keeps them on one side."""
    g = np.random.default_rng(seed)
    for i in range(n): k = i * 2.4 + g.normal(0, .15) if a is None else a[0] + g.uniform(-a[1], a[1]); frond(b, A(c, float), k, g.uniform(*tilt), g.uniform(.5, 1.1), L * g.uniform(.65, 1.1), w * L / .45, key_seed(seed, i), m=16)
    return b
def reeds(b, c, n, H, R, seed, cell="reed", w=.011):
    g = np.random.default_rng(seed); a = g.uniform(0, 6.283, n); r = R * np.sqrt(g.random(n)); p = A(c, float) + np.stack([r * np.cos(a), r * np.sin(a), 0 * r - .01], 1); return blades(b, p, a + g.normal(0, .5, n), g.uniform(.02, .28, n), g.uniform(.15, .8, n), H * g.uniform(.6, 1.05, n), w * g.uniform(.8, 1.2, n), CELL[cell], key_seed(seed, 1), 5)
def trail(b, P, seed, n=40, size=(.035, .062), out=None, r=.0035):
    """Ivy shoot along P with leaves."""
    g = np.random.default_rng(seed); q = path(seed, P, .015, 16); limb(b, q, np.linspace(r, r * .4, 16), ATLAS, seed, seg=4, cell=CELL["stalk_green"], k_sp=99, sp=(.05, .1), sway=(.05, .5)); t = g.random(n) ** .9; p = on_(q, t); o = nrm(g.normal(0, 1, (n, 3)) * [1, 1, .3]) if out is None else np.broadcast_to(nrm(A(out, float)), (n, 3)); ivy_leaves(b, seed + 1, p, o, g, size, phase=g.random()); return b
def chain(b, path_, r=.008, seed=0):
    """Welded oval links along a polyline; every other link is turned a quarter. Half the triangles of the harbour chain: these are thin lamp chains."""
    P = np.asarray(path_, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; pitch = r * 6.4; n = max(2, int(s[-1] / pitch)); q = lambda d: np.array([np.interp(d, s, P[:, k]) for k in range(3)])
    for i in range(n):
        d = (i + .5) * s[-1] / n; c = q(d); t = unit(q(min(d + .01, s[-1])) - q(max(d - .01, 0))); B = basis(t); side = B[:, i % 2]; a = np.arange(10) * 2 * np.pi / 10; tube(b, c + (np.clip(np.cos(a) * 1.3, -1, 1) * r * 4.2)[:, None] * t + (np.sin(a) * r * 2.4)[:, None] * side, r, IRON, 5, key_seed(seed, i), closed=True, grime=.75)
