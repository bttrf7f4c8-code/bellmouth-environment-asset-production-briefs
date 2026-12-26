"""Plant library for Orra / Bellmouth: branch growth, limbs, leaves, needles, blades, bark and one shared foliage atlas.

Everything is opaque geometry (no alpha cards), so Nanite can use it. Leaf slots are two-sided.
Extra data per vertex: second UV set "Wind": U = how far the point may sway (0 trunk .. 1 leaf tip), V = phase, equal within one branch or sprig.
Sun convention: local +X faces the fixed sun. Moss grows on the -X side.
"""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import orra_core as C; from orra_core import *

SUN = np.array([.86, -.35, .37]); SUN /= np.linalg.norm(SUN); UP = np.array([0, 0, 1.])
nrm = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)

# =====================================================================================
# 1. TEXTURES
# =====================================================================================
BARK_OAK, BARK_PALE, BARK_PINE, ATLAS = "M_BM_BarkFissured", "M_BM_BarkPale", "M_BM_BarkPlated", "M_BM_FoliageAtlas"

def tex_bark_oak(out, n=1024):
    """Deep fissures along U (= along the limb)."""
    lo, mid, fine = fbm(n, 4, 5, 5, 701), fbm(n, 10, 40, 4, 702), fbm(n, 60, 160, 2, 703); wy = (fbm(n, 5, 4, 4, 704) * .045 + mid * .006).astype(np.float32); wx = mid * .01
    a = 1 - np.abs(warp(fbm(n, 4, 15, 2, 705, .35), wx, wy)) * 2.4; b_ = 1 - np.abs(warp(fbm(n, 9, 26, 2, 706, .3), wx, wy)) * 2.6; crack = np.clip(np.maximum(sstep(.45, .98, a), .75 * sstep(.55, .99, b_)), 0, 1); cross = sstep(.90, .995, 1 - np.abs(warp(fbm(n, 16, 9, 2, 707), mid * .02, wx))) * (1 - crack)
    H = (1 - crack) * 7 + mid * 1.6 + fine * .7 - cross * 2.2 + lo * 1.5; t = np.clip(.50 + .30 * mid + .20 * fine + .22 * lo, 0, 1); rgb = ramp(t, [(0, (.225, .195, .160)), (.5, (.345, .310, .262)), (1, (.480, .445, .385))])
    rgb = mix(rgb, col(.105, .085, .066), np.clip(crack * .88 + cross * .45, 0, 1)); rgb = mix(rgb, col(.40, .42, .33), sstep(.10, .5, fbm(n, 7, 7, 5, 708)) * (1 - crack) * .42); finish(out, "BarkFissured", 1., rgb, H, .90 + .05 * fine, ao_px=(3, 10, 24))

def tex_bark_pale(out, n=1024):
    """Pale smooth bark with short dark dashes across the limb (V) and dark scars."""
    lo, mid, fine = fbm(n, 4, 4, 5, 711), fbm(n, 30, 9, 4, 712), fbm(n, 150, 60, 2, 713); r = np.random.default_rng(714); D = np.zeros((n, n), np.float32); S = D.copy(); yy, xx = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
    for k in range(230):
        cx, cy = r.random(2) * n; w, l = r.uniform(1.2, 3.0), r.uniform(8, 44) * (r.random() ** .7 + .2); ys = np.arange(int(cy - l) - 2, int(cy + l) + 3); xs = np.arange(int(cx - w * 3), int(cx + w * 3) + 1); q = ((ys - cy)[:, None] / l) ** 2 + ((xs - cx - 2 * np.sin((ys - cy)[:, None] * .1))[None][0] / w) ** 2 if False else ((ys - cy)[:, None] / l) ** 2 + ((xs - cx)[None] / w) ** 2; ix = np.ix_(ys % n, xs % n); D[ix] = np.maximum(D[ix], np.clip(1.25 - q, 0, 1))
    for k in range(9):
        cx, cy = r.random(2) * n; w, l = r.uniform(16, 34), r.uniform(26, 70); d = np.hypot(((xx - cx + n / 2) % n - n / 2) / w, ((yy - cy + n / 2) % n - n / 2) / l) + mid * .5 + lo * .35; S = np.maximum(S, sstep(1., .55, d))
    peel = sstep(.90, .99, 1 - np.abs(warp(fbm(n, 9, 3, 3, 715), mid * .02, lo * .05))); H = lo * .8 + mid * .7 + fine * .25 - D * 1.1 - S * 2.4 + S * fine * 2 + peel * .7; t = np.clip(.55 + .30 * lo + .22 * mid + .12 * fine, 0, 1)
    rgb = ramp(t, [(0, (.470, .445, .395)), (.5, (.640, .620, .570)), (1, (.755, .740, .695))]); rgb = mix(rgb, col(.56, .44, .33), np.clip(peel * .4 + sstep(.1, .5, fbm(n, 5, 6, 4, 716)) * .28, 0, 1)); rgb = mix(rgb, col(.13, .115, .10), np.clip(D * .82 + S * .9, 0, 1)); rgb = mix(rgb, col(.42, .45, .36), sstep(.2, .55, fbm(n, 6, 6, 5, 717)) * .30); finish(out, "BarkPale", 1., rgb, H, .72 + .08 * mid + .16 * S, ao_px=(2, 8))

def worley2(n, fx, fy, seed):
    """Like worley(), but with cells stretched along the limb."""
    r = np.random.default_rng(seed); px, py, rid = (r.random((fy, fx)).astype(np.float32) for _ in range(3)); x, y = np.arange(n) * fx / n, np.arange(n) * fy / n; xi, yi = x.astype(int), y.astype(int); F1 = np.full((n, n), 9., np.float32); F2 = F1.copy(); I = np.zeros((n, n), np.float32)
    for oy in (-1, 0, 1):
        for ox in (-1, 0, 1): ix = np.ix_((yi + oy) % fy, (xi + ox) % fx); d = np.hypot(px[ix] + ox - (x - xi)[None], py[ix] + oy - (y - yi)[:, None]).astype(np.float32); m = d < F1; F2 = np.where(m, F1, np.minimum(F2, d)); I = np.where(m, rid[ix], I); F1 = np.where(m, d, F1)
    return F1, F2, I

def tex_bark_pine(out, n=1024):
    """Long scaly plates with red-brown gaps."""
    lo, mid, fine = fbm(n, 4, 4, 5, 721), fbm(n, 14, 26, 4, 722), fbm(n, 90, 120, 2, 723); F1, F2, I = worley2(n, 5, 15, 724); w = mid * .016; wx = lo * .10 + mid * .03; wy = lo * .035 + w; G1, G2, J = worley2(n, 12, 34, 725); a, b_, i_ = warp(F1, wx, wy), warp(F2, wx, wy), warp(I, wx, wy); c, d = warp(G1, wx, wy), warp(G2, wx, wy)
    gap = np.clip(sstep(.20 + .10 * mid, .02, b_ - a), 0, 1); fl = sstep(.16, .02, d - c) * (1 - gap); H = (1 - gap) * 6 + (i_ - .5) * 2.5 - fl * 1.3 + mid * 1.1 + fine * .5; t = np.clip(.45 + .30 * mid + .28 * (i_ - .5) + .15 * fine + .15 * lo, 0, 1)
    rgb = ramp(t, [(0, (.245, .180, .140)), (.5, (.385, .300, .240)), (1, (.520, .435, .360))]); rgb = mix(rgb, col(.30, .145, .085), np.clip(fl * .55 + gap * .55, 0, 1)); rgb = mix(rgb, col(.085, .058, .045), sstep(.55, 1, gap) * .8); rgb = mix(rgb, col(.42, .40, .35), sstep(.0, .45, lo) * (1 - gap) * .35); finish(out, "BarkPlated", 1., rgb, H, .88 + .06 * fine, ao_px=(3, 10))

# name: (dark, light, vein colour, vein strength, side veins, blotch colour, blotch amount, roughness, style)
G_ = (.30, .27, .13)
CELLS = {
    "oak_a": ((.125, .170, .070), (.235, .295, .120), (.36, .38, .20), .55, 7, (.30, .27, .12), .25, .58, "leaf"), "oak_b": ((.165, .200, .075), (.300, .335, .135), (.42, .42, .22), .55, 7, (.38, .31, .13), .35, .60, "leaf"),
    "willow": ((.190, .230, .130), (.335, .385, .225), (.46, .48, .32), .45, 12, (.40, .38, .18), .25, .55, "leaf"), "birch": ((.180, .230, .080), (.330, .385, .145), (.44, .46, .22), .5, 8, (.45, .39, .15), .30, .55, "leaf"),
    "orchard": ((.140, .195, .075), (.265, .335, .130), (.40, .43, .22), .5, 8, (.36, .30, .13), .25, .55, "leaf"), "pale": ((.125, .180, .125), (.250, .325, .225), (.40, .46, .34), .45, 9, (.30, .33, .20), .20, .52, "leaf"),
    "shrub": ((.150, .185, .080), (.290, .325, .150), (.40, .41, .23), .45, 7, (.36, .30, .14), .30, .60, "leaf"), "hedge": ((.095, .140, .065), (.200, .260, .115), (.32, .36, .19), .4, 7, (.24, .25, .11), .20, .50, "leaf"),
    "dead_brown": ((.180, .115, .065), (.360, .245, .145), (.42, .31, .19), .5, 7, (.12, .085, .055), .45, .85, "leaf"), "dead_tan": ((.330, .250, .150), (.545, .440, .290), (.40, .30, .18), .5, 7, (.25, .17, .10), .40, .85, "leaf"),
    "dock": ((.140, .200, .080), (.275, .345, .140), (.46, .27, .20), .8, 10, (.42, .20, .12), .30, .50, "leaf"), "shade": ((.090, .150, .095), (.190, .280, .175), (.30, .38, .25), .7, 0, (.20, .24, .12), .15, .42, "ribbed"),
    "succulent": ((.205, .265, .190), (.360, .425, .315), (.44, .47, .37), .1, 0, (.50, .29, .22), .45, .40, "plain"), "ivy": ((.075, .115, .060), (.165, .225, .110), (.42, .46, .30), .75, 5, (.20, .20, .09), .15, .40, "leaf"),
    "creeper": ((.135, .195, .085), (.270, .345, .150), (.38, .43, .23), .4, 6, (.30, .28, .12), .20, .55, "leaf"), "fern": ((.130, .190, .060), (.275, .350, .115), (.36, .39, .17), .5, 14, (.40, .33, .12), .25, .60, "leaf"),
    "needle_spruce": ((.070, .115, .070), (.155, .215, .125), (.22, .28, .17), .2, 0, (.17, .17, .08), .15, .55, "plain"), "needle_pine": ((.130, .170, .075), (.265, .310, .140), (.32, .35, .18), .2, 0, (.36, .28, .13), .20, .55, "plain"),
    "needle_dwarf": ((.110, .155, .105), (.220, .285, .190), (.28, .34, .23), .2, 0, (.24, .23, .12), .15, .55, "plain"), "grass_coast": ((.205, .235, .105), (.395, .415, .200), (.45, .45, .25), .3, -9, (.52, .45, .25), .45, .60, "blade"),
    "grass_river": ((.145, .200, .070), (.300, .375, .135), (.38, .43, .20), .3, -9, (.46, .43, .20), .30, .55, "blade"), "grass_dry": ((.365, .300, .170), (.610, .525, .330), (.50, .42, .26), .3, -9, (.33, .32, .15), .25, .75, "blade"),
    "reed": ((.165, .200, .080), (.365, .385, .180), (.44, .43, .23), .3, -11, (.50, .41, .24), .45, .60, "blade"), "seedhead": ((.215, .135, .080), (.430, .300, .190), (.50, .38, .25), .3, -14, (.14, .09, .06), .40, .90, "fuzz"),
    "petal_red": ((.330, .105, .075), (.545, .215, .150), (.28, .06, .05), .3, -7, (.23, .05, .05), .30, .60, "petal"), "petal_cream": ((.640, .575, .440), (.830, .785, .660), (.62, .56, .38), .3, -7, (.70, .60, .37), .30, .65, "petal"),
    "petal_purple": ((.235, .175, .285), (.420, .345, .465), (.20, .12, .27), .3, -7, (.33, .22, .34), .30, .65, "petal"), "flower_eye": ((.330, .230, .075), (.590, .450, .170), (.40, .28, .10), .2, 0, (.20, .13, .06), .40, .85, "fuzz"),
    "fruit_red": ((.300, .095, .055), (.520, .220, .110), (.52, .38, .16), .1, 0, (.52, .42, .18), .55, .35, "plain"), "fruit_gold": ((.430, .335, .120), (.640, .530, .235), (.52, .30, .13), .1, 0, (.55, .27, .13), .45, .38, "plain"),
    "fungus_top": ((.250, .165, .095), (.560, .425, .275), (.68, .59, .44), .2, 0, (.16, .11, .07), .30, .75, "bands"), "fungus_under": ((.520, .455, .350), (.720, .660, .540), (.45, .38, .28), .2, 0, (.42, .34, .24), .25, .85, "fuzz"),
    "lichen_grey": ((.335, .355, .295), (.585, .605, .520), (.26, .27, .21), .3, 0, (.24, .25, .19), .40, .92, "crust"), "lichen_ochre": ((.420, .300, .110), (.650, .490, .205), (.30, .22, .10), .3, 0, (.34, .25, .11), .40, .92, "crust"),
    "twig": ((.150, .115, .085), (.325, .270, .210), (.20, .16, .12), .2, -5, (.10, .08, .06), .40, .85, "blade"), "stalk_green": ((.155, .195, .085), (.310, .355, .170), (.40, .42, .23), .2, -6, (.36, .26, .14), .30, .60, "blade"),
    "stalk_red": ((.235, .115, .080), (.430, .245, .165), (.48, .32, .22), .2, -6, (.21, .20, .09), .30, .65, "blade"), "moss_stalk": ((.260, .165, .070), (.430, .300, .125), (.38, .26, .10), .2, -6, (.22, .24, .08), .35, .75, "blade"),
    "dark_core": ((.030, .040, .022), (.065, .080, .042), (.06, .07, .04), .1, 0, (.05, .045, .03), .30, .95, "fuzz"), "bramble": ((.130, .165, .085), (.260, .300, .150), (.40, .39, .24), .55, 6, (.36, .19, .11), .40, .60, "leaf")}
CELL = {k: i for i, k in enumerate(CELLS)}; RINGS = (6, 0)            # end-grain picture: 2 x 2 cells, top row 6, column 0
PAD = .06
def cell_uv(cell, t, s):
    """t 0 (base) .. 1 (tip), s -.5 .. .5 -> atlas UV. cell broadcasts against t and s."""
    cell, t, s = np.broadcast_arrays(np.asarray(cell), np.asarray(t, float), np.asarray(s, float)); return np.stack([(cell % 8 + .5 + s * (1 - 2 * PAD)) / 8, 1 - (cell // 8 + PAD + (1 - 2 * PAD) * (1 - t)) / 8], -1)

def tex_atlas(out, n=2048):
    m = n // 8; rgb = np.zeros((n, n, 3), np.float32) + col(.2, .22, .12); H = np.zeros((n, n), np.float32); Ro = np.full((n, n), .7, np.float32); L1, L2, L3 = fbm(n, 24, 24, 4, 731), fbm(n, 90, 90, 3, 732), fbm(n, 330, 330, 2, 733); LV, LH = fbm(n, 200, 24, 3, 734), fbm(n, 24, 200, 3, 735)
    yy, xx = np.meshgrid((np.arange(m) + .5) / m, (np.arange(m) + .5) / m, indexing="ij"); s = (xx - .5) / (1 - 2 * PAD); t = 1 - (yy - PAD) / (1 - 2 * PAD); a = np.abs(s) * 2
    for k, (dark, light, vc, vs, nv, bc, ba, ro, style) in enumerate(CELLS.values()):
        cy, cx = divmod(k, 8); q = np.s_[cy * m:(cy + 1) * m, cx * m:(cx + 1) * m]; l1, l2, l3, lv = L1[q], L2[q], L3[q], LV[q]; h = np.zeros((m, m), np.float32); v = 0 * h; g = .5 + .35 * l1 + .22 * l2 + .10 * l3
        if style == "leaf":
            mid = sstep(.075 - .045 * t, .02 - .012 * t, a); ph = (t - .42 * a + .02 * l1) * nv; side = sstep(.10, .03, np.abs(ph % 1 - .5)) * sstep(1.0, .55, a) * (t > .02); tiny = 1 - np.abs(L3[q]) * 2.2; v = np.clip(mid + side * .55 + tiny * .10, 0, 1); h = -v * .9 + .35 * np.cos((ph % 1 - .5) * 6.283) * (1 - mid) + l2 * .25; g = g + .10 * (1 - a) - .12 * sstep(.8, 1.05, a)
        elif style == "ribbed": ph = (s / np.maximum(np.sin(np.clip(t, .06, .97) * np.pi) ** .6, .15)) * 9; rib = np.cos((ph % 1 - .5) * 6.283); v = sstep(.55, 1., -rib); h = rib * .9 + l2 * .2; g = g + .14 * rib
        elif style in ("blade", "petal"): c = np.cos(s * 6.283 * abs(nv)); v = sstep(.4, 1, c) * .8; h = c * .45 + lv * .5; g = g + .16 * lv + .16 * (t - .5)
        elif style == "fuzz": h = l3 * 1.6 + l2 * .8; g = g + .30 * l3
        elif style == "bands": b_ = np.sin((t + .03 * l1) * 44) * .5 + .5; h = b_ * .8 + l2 * .4; v = sstep(.80, 1.02, t) * 3; g = .15 + .55 * b_ + .3 * l1 + .25 * t
        elif style == "crust": F = np.abs(l2 + .5 * l3); h = F * 2.4 + l1; v = sstep(.05, .0, F); g = g + .3 * F
        else: h = l2 * .3
        lift = 1.24 if style in ("leaf", "ribbed") and light[1] > light[0] or list(CELLS)[k].startswith(("needle", "succulent", "stalk_green")) else 1.          # living leaves reflect about 5 to 10 %
        c = lift * ramp(np.clip(g, 0, 1), [(0, dark), (1, light)]); c = mix(c, col(*vc), np.clip(v * vs, 0, 1)); bl = sstep(.05, .55, L1[q] + .5 * L2[q] + (.25 * sstep(.6, 1.1, np.maximum(a, t)) if style in ("leaf", "blade", "plain") else 0)); c = mix(c, col(*bc), bl * ba); rgb[q] = c; H[q] = h; Ro[q] = ro + .08 * l2 - .05 * v
    # end grain, 2 x 2 cells: rings, heart cracks, dark bark rim
    cy, cx = RINGS; q = np.s_[cy * m:(cy + 2) * m, cx * m:(cx + 2) * m]; y, x = np.meshgrid((np.arange(2 * m) + .5) / m - 1, (np.arange(2 * m) + .5) / m - 1, indexing="ij"); R = np.hypot(x, y) / .94; T = np.arctan2(y, x); R_ = R * (1 + .035 * np.sin(2 * T + 1) + .02 * np.sin(5 * T)) + .012 * L1[q]
    ring = .5 + .5 * np.sin(R_ * 118 + 3 * np.sin(R_ * 9)); ck = np.max([sstep(.035, .0, np.abs(((T - a0 + .06 * L1[q] * 6 + np.pi) % (2 * np.pi)) - np.pi) * R) * sstep(e, e - .2, R) for a0, e in ((.4, .85), (2.3, .62), (3.9, .95), (5.3, .5))], 0); c = ramp(np.clip(.25 + .5 * ring + .25 * L2[q] - .30 * sstep(.75, .2, R), 0, 1), [(0, (.235, .175, .115)), (1, (.475, .390, .285))]); c = mix(c, col(.10, .075, .055), np.clip(ck * .9 + sstep(.965, .99, R) * .8, 0, 1)); c = mix(c, col(.30, .32, .20), sstep(.1, .5, L1[q]) * .3); rgb[q] = c; H[q] = ring * .8 - ck * 3; Ro[q] = .88
    finish(out, "FoliageAtlas", .8, rgb, H, Ro, ao_k=.6, ao_px=(2, 5))

register_material(BARK_OAK, 1., tex_bark_oak); register_material(BARK_PALE, 1., tex_bark_pale); register_material(BARK_PINE, 1., tex_bark_pine); register_material(ATLAS, 1., tex_atlas, kind="foliage")

_core_material = C.get_material
def flora_material(name, texdir):
    """Previews only: leaves let some of the low sun through, like Unreal's Two Sided Foliage shading model."""
    old = bpy.data.materials.get(name); m = _core_material(name, texdir)
    if old is None and C.MAT_KIND.get(name) == "foliage":
        nt = m.node_tree; P = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"); O = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"); src = P.inputs["Base Color"].links[0].from_socket; g = nt.nodes.new("ShaderNodeMix"); g.data_type = "RGBA"; g.blend_type = "MULTIPLY"; g.inputs[0].default_value = 1.; nt.links.new(src, g.inputs[6]); g.inputs[7].default_value = (2.3, 2.1, .9, 1)
        T = nt.nodes.new("ShaderNodeBsdfTranslucent"); nt.links.new(g.outputs[2], T.inputs[0]); M = nt.nodes.new("ShaderNodeMixShader"); M.inputs[0].default_value = .38; nt.links.new(P.outputs[0], M.inputs[1]); nt.links.new(T.outputs[0], M.inputs[2]); nt.links.new(M.outputs[0], O.inputs[0])
    return m
C.get_material = flora_material

# =====================================================================================
# 2. BUFFER WITH NORMALS AND WIND DATA
# =====================================================================================
class FBuf(Buf):
    def __init__(s): super().__init__(); s.N, s.W = [], []
    def add(s, v, f, uv, c, mat, n=None, w=None):
        super().add(v, f, uv, c, mat); k = len(s.V[-1]); s.N.append(np.full((k, 3), np.nan) if n is None else np.broadcast_to(np.asarray(n, float), (k, 3)).copy()); s.W.append(np.broadcast_to(np.asarray((0., 0.) if w is None else w, float), (k, 2)).copy()); return s
    def xform(s, R=np.eye(3), t=(0, 0, 0)): s.N = [n @ np.asarray(R, float).T for n in s.N]; return super().xform(R, t)
    def merge(s, b):
        super().merge(b)
        if b.V: s.N.append(np.concatenate(b.N)); s.W.append(np.concatenate(b.W))
        return s

from mathutils.geometry import tessellate_polygon
_core_mesh = C.to_mesh
def cut_soup(V, F, U, K, N, W, M, co, no, cap=False, tile=None):
    """Cut faces with vertex data on a plane; what lies on the outward side goes. New points on a shared edge are shared, so the shading stays smooth.
    Leaves (faces with their own normals) stay whole and may lean over the end. cap closes the cut of solid parts; tile = metres per texture repeat for every material index."""
    co, no = np.asarray(co, float), nrm(np.asarray(no, float)); d = (V - co) @ no; d[np.abs(d) < 2e-6] = 0.; D = np.where(F < 0, np.nan, d[F]); hi, lo = np.nanmax(D, 1), np.nanmin(D, 1); leaf = np.isfinite(N[F[:, :3]]).all((1, 2)); keep = ((hi <= 0) & (lo < 0)) | leaf; cross = np.nonzero((hi > 0) & (lo < 0) & ~leaf)[0]; new, nF, nU, nM, X = {}, [], [], [], [[], [], [], []]; n0 = len(V)
    def pt(i, j):
        k = (min(i, j), max(i, j))
        if k not in new:
            i, j = k; t = d[i] / (d[i] - d[j]); new[k] = n0 + len(new)
            for x, a in zip(X, (V, K, N, W)): x.append(a[i] + (a[j] - a[i]) * t)
        return new[k]
    seg = []
    for f in cross:
        c = [q for q in range(4) if F[f, q] >= 0]; P, Q = [], []
        for a, b in zip(c, c[1:] + c[:1]):
            i, j = F[f, a], F[f, b]
            if d[i] <= 0: P.append(i); Q.append(U[f, a])
            if d[i] * d[j] < 0: P.append(pt(i, j)); Q.append(U[f, a] + (U[f, b] - U[f, a]) * d[i] / (d[i] - d[j]))
        if cap:                                                          # the cut edge runs from where the outline leaves the kept side to where it comes back
            on = [q >= n0 or d[q] == 0 for q in P]; seg += [(P[(q + 1) % len(P)], P[q], M[f]) for q in range(len(P)) if on[q] and on[(q + 1) % len(P)] and (P[q] >= n0 or P[(q + 1) % len(P)] >= n0)]
        if len(P) == 4: nF.append(P); nU.append(Q); nM.append(M[f])
        else: [(nF.append([P[0], P[q], P[q + 1], -1]), nU.append([Q[0], Q[q], Q[q + 1], Q[0]]), nM.append(M[f])) for q in range(1, len(P) - 1)]
    if new: V, K, N, W = (np.concatenate([a, np.asarray(x)]) for a, x in zip((V, K, N, W), X))
    nxt = {a: (b, m) for a, b, m in seg}; ax = np.cross(no, (0., 0., 1.) if abs(no[2]) < .9 else (1., 0., 0.)); ax /= np.linalg.norm(ax); ay = np.cross(no, ax)
    while nxt:
        a0 = next(iter(nxt)); a, L_ = a0, []
        while a in nxt: b, m = nxt.pop(a); L_.append(a); a = b
        if a != a0 or len(L_) < 3: continue
        q = np.stack([V[L_] @ ax, V[L_] @ ay], 1); t = tile[m] if tile else 1.
        for f in tessellate_polygon([[(*x, 0.) for x in q]]):
            f = list(f); e1, e2 = q[f[1]] - q[f[0]], q[f[2]] - q[f[0]]; f = f if e1[0] * e2[1] - e1[1] * e2[0] > 0 else f[::-1]; nF.append([L_[f[0]], L_[f[1]], L_[f[2]], -1]); nU.append([q[f[0]] / t, q[f[1]] / t, q[f[2]] / t, q[f[0]] / t]); nM.append(m)
    if nF: F, U, M = np.concatenate([F[keep], np.asarray(nF)]), np.concatenate([U[keep], np.asarray(nU)]), np.concatenate([M[keep], np.asarray(nM)])
    else: F, U, M = F[keep], U[keep], M[keep]
    return V, F, U, K, N, W, M
def pole_faces(V, F, U):
    """Quads with two corners in the same place (first ring of a shell, tip of a fin) become triangles."""
    F, U = F.copy(), U.copy(); P = V[F]; d = np.linalg.norm(P - np.roll(P, -1, axis=1), axis=2) < 2e-6; q = np.flatnonzero((F[:, 3] >= 0) & (d.sum(1) == 1)); k = d[q].argmax(1)          # corner k + 1 repeats corner k
    o = (k[:, None] + np.array([2, 3, 4])) % 4; F[q] = np.c_[np.take_along_axis(F[q], o, 1), np.full(len(q), -1)]; u = np.take_along_axis(U[q], o[..., None], 1); U[q] = np.concatenate([u, u[:, :1]], 1); return F, U
def rim_uvs(V, F, U):
    """Narrow rims whose corners share one line of the texture get a strip as wide as the rim, so that they have a tangent."""
    U = U.copy(); T = np.where(F < 0, F[:, :1], F); P, u = V[T], U; ar = lambda X: np.linalg.norm(np.cross(X[:, 2] - X[:, 0], X[:, 3] - X[:, 1]), axis=1) / 2 + np.linalg.norm(np.cross(X[:, 1] - X[:, 0], X[:, 2] - X[:, 0]), axis=1) / 2; z = lambda X: np.concatenate([X, 0 * X[..., :1]], 2)
    s = lambda X, i, j, k: np.linalg.norm(np.cross(X[:, j] - X[:, i], X[:, k] - X[:, i]), axis=1) / 2; tri = F[:, 3] < 0; uz, ga = z(u), s(P, 0, 1, 2); b = (s(uz, 0, 1, 2) < 1e-4 * ga) | (~tri & (s(uz, 0, 2, 3) < 1e-4 * s(P, 0, 2, 3))); i = np.flatnonzero(b & (ga > 1e-12))
    if not len(i): return U
    e3, eu = np.linalg.norm(P[i, 1] - P[i, 0], axis=1), U[i, 1] - U[i, 0]; lu = np.linalg.norm(eu, axis=1); own = lu > 1e-6; k = np.where(own, lu / np.maximum(e3, 1e-9), 4.); t = np.where(own[:, None], eu / np.maximum(lu, 1e-9)[:, None], [1., 0]); n = np.stack([-t[:, 1], t[:, 0]], 1); X = nrm(P[i, 1] - P[i, 0]); O = P[i, 0]
    Y = nrm(np.cross(np.cross(X, P[i, 2] - O), X)); R = P[i] - O[:, None]; U[i] = U[i, :1] + (np.einsum("ncd,nd->nc", R, X) * k[:, None])[..., None] * t[:, None] + (np.einsum("ncd,nd->nc", R, Y) * k[:, None])[..., None] * n[:, None]; U[i] = np.where(tri[i][:, None, None] & (np.arange(4) == 3)[None, :, None], U[i, :1], U[i]); return U
def flora_mesh(name, buf, texdir, clips=(), sharp=52.):
    if not isinstance(buf, FBuf): return _core_mesh(name, buf, texdir, clips, sharp)
    V, F, U, K, M = buf.arrays(); N, W = np.concatenate(buf.N), np.concatenate(buf.W); me = bpy.data.meshes.new(name)
    for co, no, cap in clips: V, F, U, K, N, W, M = cut_soup(V, F, U, K, N, W, M, co, no, cap, [C.TILE_M.get(m, 1.) for m in buf.mats])
    F, U = pole_faces(V, F, U); U = rim_uvs(V, F, U); tri = F[:, 3] < 0
    a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; ok = (np.linalg.norm(np.cross(b - a, c - a), axis=1) > 2e-9) | ~tri; F, U, M, tri = F[ok], U[ok], M[ok], tri[ok]; used, inv = np.unique(F[F >= 0], return_inverse=True); F2 = np.full(F.shape, -1, np.int64); F2[F >= 0] = inv.ravel(); F = F2; V, K, N, W = V[used], K[used], N[used], W[used]
    fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); own = np.isfinite(N[F[:, :3]]).all((1, 2)); lab = np.arange(len(V)); G = np.where(F < 0, F[:, :1], F)[own]          # leaves: front side = shading side, one decision per leaf
    while len(G):
        old = lab.copy(); np.minimum.at(lab, G.ravel(), np.repeat(lab[G].min(1), 4))
        if (lab == old).all(): break
    vote = np.zeros(len(V)); np.add.at(vote, lab[F[own, 0]], np.einsum("ij,ij->i", fn[own], N[F[own, :3]].sum(1))); fl = own & (vote[lab[F[:, 0]]] < 0)
    t_, q_ = fl & tri, fl & ~tri; F[t_] = F[t_][:, [0, 2, 1, 3]]; U[t_] = U[t_][:, [0, 2, 1, 3]]; F[q_] = F[q_][:, ::-1]; U[q_] = U[q_][:, ::-1]
    me.from_pydata(V.tolist(), [], [f[:3] if t else f for f, t in zip(F.tolist(), tri)]); keep = np.ones(F.shape, bool); keep[tri, 3] = False; lv = F[keep]
    me.uv_layers.new(name="UVMap").data.foreach_set("uv", U[keep].astype(np.float32).ravel()); me.uv_layers.new(name="Wind").data.foreach_set("uv", np.clip(W[lv], 0, 1).astype(np.float32).ravel()); me.uv_layers.active_index = 0
    me.color_attributes.new("Col", "FLOAT_COLOR", "CORNER").data.foreach_set("color", np.clip(K[lv], 0, 1).astype(np.float32).ravel())
    for m in buf.mats: me.materials.append(C.get_material(m, texdir))
    me.polygons.foreach_set("material_index", M.astype(np.int32)); me.polygons.foreach_set("use_smooth", np.ones(len(M), bool)); me.set_sharp_from_angle(angle=math.radians(sharp)); me.update()
    cn = np.empty(len(lv) * 3, np.float32); me.corner_normals.foreach_get("vector", cn); cn = cn.reshape(-1, 3); q = N[lv]; g = np.isfinite(q).all(1) & (np.linalg.norm(np.nan_to_num(q), axis=1) > .05); cn[g] = q[g]; me.normals_split_custom_set(cn.tolist()); me.update(); return me
C.to_mesh = flora_mesh

FUR = ("Leveret", "FoxCub", "GoatKid", "PackAnimal_Foal", "Hare_", "Fox_", "Goat_", "PackAnimal_Large")
class FBatch(C.Batch):
    def write(s, entries, partial):
        for e in entries: e["uv_sets"] = ["UVMap", "Wind"]
        for e in entries:
            if any(k in e["name"] for k in FUR) and "Saddle" not in e["name"]: e["custom_normals"] = "undersides of the hair locks use the normal of the coat"
        super().write(entries, partial)

# =====================================================================================
# 3. GROWTH
# =====================================================================================
def cloud(seed, n, fn, lo, hi, gap=0., gf=1.6):
    """n random points inside fn(p) > 0; gap > 0 leaves open pockets of about 1/gf metres."""
    r = np.random.default_rng(seed); lo, hi = np.asarray(lo, float), np.asarray(hi, float); out = []; k = 0
    while k < n:
        p = lo + (hi - lo) * r.random((n * 3, 3)); m = fn(p) > 0
        if gap: m &= noise3(p * gf, seed % 9973) > gap - 1
        out.append(p[m]); k += m.sum()
    return np.concatenate(out)[:n]

def ellipsoid(c, r, zmin=-9., shell=0.):
    c, r = np.asarray(c, float), np.asarray(r, float)
    def f(p): q = np.linalg.norm((p - c) / r, axis=1); return np.where((q > shell) & (p[:, 2] > zmin), 1 - q, -1.)
    return f

def grow(seed, att, root, D, di, dk, bias=(0, 0, 0), inertia=.35, jitter=.12, maxit=500, cap=12000, project=None):
    """Space colonisation: buds grow towards free space (attraction points) and use it up. Returns node positions and parent index."""
    r = np.random.default_rng(seed); P = np.zeros((cap, 3)); n = len(root); P[:n] = root; par = np.full(cap, -1); par[1:n] = np.arange(n - 1); T = np.zeros((cap, 3)); T[1:n] = nrm(np.diff(np.asarray(root, float), axis=0)); T[0] = T[1] if n > 1 else UP; last = np.zeros((cap, 3)); last[:n - 1] = T[1:n]; bias = np.asarray(bias, float)
    A = np.asarray(att, float).copy(); near, ni = np.full(len(A), 1e9), np.zeros(len(A), int)
    def upd(i0, i1):
        nonlocal near, ni
        for a in range(i0, i1, 256):
            d = np.linalg.norm(A[:, None] - P[None, a:min(a + 256, i1)], axis=2); j = d.argmin(1); d = d[np.arange(len(A)), j]; m = d < near; near = np.where(m, d, near); ni = np.where(m, j + a, ni)
    upd(0, n)
    for _ in range(maxit):
        k = near > dk; A, near, ni = A[k], near[k], ni[k]; m = near < di
        if not m.any() or n > cap - 600: break
        idx = ni[m]; v = nrm(A[m] - P[idx]); S = np.zeros((n, 3)); np.add.at(S, idx, v); g = np.unique(idx); d = nrm(nrm(S[g]) + inertia * T[g] + bias + jitter * r.normal(size=(len(g), 3))); same = (d * last[g]).sum(1) > .94
        if same.any(): near = np.where(np.isin(ni, g[same]) & (near < di) & (r.random(len(A)) < .5), 0., near)                 # this bud already went there
        g, d = g[~same], d[~same]; q = P[g] + d * D
        if project is not None: q = project(q)
        m2 = len(g)
        if m2: P[n:n + m2] = q; par[n:n + m2] = g; T[n:n + m2] = nrm(q - P[g]); last[g] = T[n:n + m2]; upd(n, n + m2); n += m2
    return P[:n].copy(), par[:n].copy()

def radii(par, tip, R0, e=2.3, hold=0):
    """Pipe model: a limb carries the sum of its twigs. Scaled so that the base has radius R0; hold = number of first nodes with trunk taper."""
    n = len(par); w = np.zeros(n); kids = np.bincount(par[par >= 0], minlength=n); w[kids == 0] = 1.
    for i in range(n - 1, 0, -1): w[par[i]] += w[i]
    w = np.maximum(w, 1); r = w ** (1 / e); return tip + (r - 1) * (R0 - tip) / max(r[0] - 1, 1e-6)

def relax(P, par, it=2, keep=2):
    P = P.copy(); n = len(P); i = np.arange(n); has = par >= 0
    for _ in range(it):
        S = np.zeros((n, 3)); c = np.zeros(n); np.add.at(S, par[has], P[has]); np.add.at(c, par[has], 1); m = has & (c > 0) & (i >= keep); P[m] = .5 * P[m] + .25 * P[par[m]] + .25 * (S[m] / c[m][:, None])
    return P

def strands(par, r):
    ch = [[] for _ in par]; [ch[p].append(i) for i, p in enumerate(par) if p >= 0]; [c.sort(key=lambda i: -r[i]) for c in ch]; st = [(0, -1)]; out = []
    while st:
        n, p = st.pop(); path = [] if p < 0 else [p]
        while True:
            path.append(n); k = ch[n]
            if not k: break
            st += [(q, n) for q in k[1:]]; n = k[0]
        out.append(np.array(path))
    return out

# =====================================================================================
# 4. LIMBS
# =====================================================================================
def crom(P, k=4):
    """Catmull-Rom upsampling, k steps per segment."""
    if len(P) < 3: return P
    Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); t = (np.arange(k) / k)[None, :, None]; a, b, c, d = (Q[i:len(Q) - 3 + i][:, None] for i in range(4)); S = .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3); return np.vstack([S.reshape(-1, P.shape[1]), P[-1:]])

SEGS = [(.010, 3), (.018, 4), (.035, 5), (.07, 7), (.13, 10), (.24, 14), (.42, 20), (9., 26)]
def limb(b, path, rad, mat=BARK_OAK, seed=0, shape=None, moss=0., grime=.35, wet=0., sway=None, phase=0., seg=None, k_sp=2.6, sp=(.05, .55), rough=0., tip="point", cell=None, mask=None, base_cap=False):
    """Swept, tapered branch. shape(s, th) multiplies the radius; tip = point | open | (cap colour cell); mask(s, th, p) < 0 drops faces."""
    P = np.asarray(path, float); R = np.broadcast_to(np.asarray(rad, float), (len(P),)); Q = crom(np.c_[P, R]); P, R = Q[:, :3], np.maximum(Q[:, 3], 5e-4); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    if L[-1] < 1e-4: return b
    st = 1 / np.clip(k_sp * R, *sp); q = np.r_[0, np.cumsum(.5 * (st[1:] + st[:-1]) * np.diff(L))]; n = max(2, int(math.ceil(q[-1])) + 1); s = np.interp(np.linspace(0, q[-1], n), q, L); P = np.stack([np.interp(s, L, P[:, k]) for k in range(3)], 1); R = np.interp(s, L, R); m = seg or next(v for a, v in SEGS if R.max() < a)
    T = nrm(np.gradient(P, axis=0)); a = np.array([1., 0, 0]) if abs(T[0, 2]) > .9 else UP; X = np.empty((n, 3)); x = nrm(np.cross(a, T[0])); X[0] = x
    for i in range(1, n): x = x - T[i] * (x @ T[i]); x = x / math.sqrt(x @ x); X[i] = x
    Y = np.cross(T, X); th = np.arange(m) * 2 * np.pi / m; N = X[:, None] * np.cos(th)[None, :, None] + Y[:, None] * np.sin(th)[None, :, None]; RR = np.repeat(R[:, None], m, 1); S, TH = np.meshgrid(s, th, indexing="ij"); rg = np.random.default_rng(seed); off = rg.uniform(-50, 50, 3)
    if shape is not None: RR = RR * shape(S, TH)
    if rough: RR = RR * (1 + rough * noise3((P[:, None] * 1. + N * .35 * R[:, None, None]).reshape(-1, 3) * (.9 / max(R.max(), .03)) ** .8 + off, 1).reshape(n, m))
    V = P[:, None] + N * RR[..., None]; Tm = TILE_M[mat]; circ = 2 * np.pi * R[:max(1, n // 2)].mean() / Tm; vr = max(1, round(circ)) if circ > .7 else circ; o = rg.random(2); i, j = np.meshgrid(np.arange(n - 1), np.arange(m), indexing="ij"); i, j = i.ravel(), j.ravel(); j1 = (j + 1) % m; F = np.stack([i * m + j, i * m + j1, (i + 1) * m + j1, (i + 1) * m + j], 1); u = s / Tm
    if cell is None: U = np.stack([np.stack([u[i], j / m * vr], 1), np.stack([u[i], (j + 1) / m * vr], 1), np.stack([u[i + 1], (j + 1) / m * vr], 1), np.stack([u[i + 1], j / m * vr], 1)], 1) + o
    else: tt = s / s[-1]; w_ = np.abs(2 * ((np.arange(m + 1) / m + (.25 / m if m % 2 else 0)) % 1) - 1) - .5; U = cell_uv(cell, np.stack([tt[i], tt[i], tt[i + 1], tt[i + 1]], 1), np.stack([w_[j], w_[j + 1], w_[j + 1], w_[j]], 1))
    if mask is not None: k = (mask(S, TH, V) > 0).ravel()[F].any(1); F, U = F[k], U[k]
    Vf = V.reshape(-1, 3); Nf = N.reshape(-1, 3); mo = np.clip(moss * (.35 - .75 * (Nf @ np.array([.9, -.3, -.25])) + .5 * noise3(Vf * 1.7 + off, 7)), 0, 1) if moss else np.zeros(len(Vf)); sw = np.interp(s, [0, s[-1]], sway) if sway is not None else 0 * s; K = np.stack([np.full(len(Vf), wet), mo, np.clip(grime * (.6 + .7 * noise3(Vf * 3 + off, 8)), 0, 1), np.full(len(Vf), rg.random())], 1); W = np.stack([np.repeat(sw, m), np.full(len(Vf), phase)], 1)
    if tip == "point":
        e = (n - 1) * m; ap = P[-1] + T[-1] * R[-1] * 1.5; Vf = np.vstack([Vf, ap]); jj = np.arange(m); f = np.stack([e + jj, e + (jj + 1) % m, np.full(m, len(Vf) - 1), np.full(m, -1)], 1); K = np.vstack([K, K[-1]]); W = np.vstack([W, W[-1]]); uu = U[-m:].copy(); uu[:, 0], uu[:, 1] = U[-m:, 3], U[-m:, 2]; uu[:, 2] = (uu[:, 0] + uu[:, 1]) / 2 + (cell_uv(cell, 1.04, 0.) - cell_uv(cell, 1., 0.) if cell is not None else np.array([R[-1] * 1.5 / Tm, 0])); F, U = np.vstack([F, f]), np.concatenate([U, uu])
    b.add(Vf, F, U, K, mat, w=W)
    for on, e, sg in ((base_cap, 0, -1), (tip not in ("point", "open"), n - 1, 1)):
        if on: end_cap(b, V[e], T[e] * sg, tip if sg > 0 else "dead", seed + e, moss * .6)
    return b

def end_cap(b, ring, out, cell, seed=0, moss=0., lift=.0):
    """Cut end. 'rings' uses the end-grain picture, any other cell name a plain cell."""
    ring = np.asarray(ring); m = len(ring); c = ring.mean(0) + out * lift; th = np.arange(m) * 2 * np.pi / m
    if cell == "rings":
        cy, cx = RINGS; mid = np.array([(cx + 1) / 8, 1 - (cy + 1) / 8]); rad = .94 / 8; uv = mid + np.stack([np.cos(th), np.sin(th)], 1) * rad; g = [.0, .5, 1.]
    else: mid = cell_uv(CELL.get(cell, CELL["dead_brown"]), .5, 0.); uv = mid + np.stack([np.cos(th), np.sin(th)], 1) * .045
    V = np.vstack([ring, c[None]]); j = np.arange(m); f = np.stack([j, (j + 1) % m, np.full(m, m)], 1); u = np.vstack([uv, mid[None]])[f]; a = np.cross(ring[1] - ring[0], c - ring[0]) @ out
    if a < 0: f, u = f[:, ::-1], u[:, ::-1]
    return b.add(V, f, u, [0, moss, .35, np.random.default_rng(seed).random()], ATLAS)

def wood(b, P, par, r, mat, seed, moss=0., flare=None, k_sp=2.6, sway_r=.09, rough=.05, min_r=0., wet=0., grime=.35):
    """All limbs of a grown tree. Returns the strands (node paths) and per-node sway and phase."""
    st = strands(par, r); n = len(P); ph = np.zeros(n); rg = np.random.default_rng(seed); sw = np.clip(1 - (np.maximum(r, 1e-4) / sway_r) ** .45, 0, .85); top = r.max()
    for k, q in enumerate(st):
        ph[q[1 if k else 0:]] = rg.random() if r[q[-1 if len(q) < 2 else 1]] < top * .45 else ph[q[0]]
        rr = r[q].copy()
        if rr.max() < min_r: continue
        if k: rr[0] = min(rr[1] * 1.25, r[q[0]] * .92)                 # collar at the fork, starts inside the parent limb
        rr[-1] *= .45; limb(b, P[q], rr, mat, key_seed(seed, k), shape=flare if k == 0 else None, moss=moss * float(np.clip(rr.max() / .06, 0, 1)), sway=(sw[q[0]], sw[q[-1]]), phase=float(ph[q[-1]]), k_sp=k_sp, sp=(.15, .55), rough=rough if rr.max() > .05 else 0., grime=grime, wet=wet)
    return st, sw, ph

def root_flare(k=.7, h=.32, lobes=5, ph=0., z0=.3):
    """Radius factor near the ground; z0 = depth of the limb start below grade."""
    def f(s, th): e = np.exp(-np.clip(s - z0, 0, None) / h); return 1 + k * e * (1 + .45 * np.cos(lobes * th + ph + 1.2 * np.sin(th * 2 + ph)))
    return f

def surface_roots(b, R, seed, n=6, reach=1.3, mat=BARK_OAK, moss=.4, z=.0):
    r = np.random.default_rng(seed); a0 = r.uniform(0, 6.28)
    for i in range(n):
        a = a0 + i * 6.283 / n + r.uniform(-.25, .25); L = reach * r.uniform(.65, 1.2); t = np.linspace(0, 1, 8); w = np.cumsum(r.normal(0, .16, 8)); x = R * .55 + t * L; zz = z + R * .62 * np.exp(-t * 4.2) - .02 - .16 * t ** 1.7; p = np.stack([np.cos(a + w * t) * x, np.sin(a + w * t) * x, zz], 1); limb(b, p, np.linspace(R * r.uniform(.30, .42), .02, 8) * (1 + .1 * r.normal(size=8)), mat, key_seed(seed, i), moss=moss, rough=.10, k_sp=1.9)

def hulls(P, R, q, rmin=.07, step=1.1, k=.95, zmin=-.05):
    """Convex pieces along one limb while it is thicker than rmin."""
    p, r = P[q], R[q] * k; m = np.nonzero(r > rmin)[0]; out = []
    if len(m) < 2: return out
    p, r = p[:m[-1] + 1], r[:m[-1] + 1]; s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]; n = max(1, int(round(s[-1] / step))); c = np.linspace(0, s[-1], n + 1); pp = np.stack([np.interp(c, s, p[:, k_]) for k_ in range(3)], 1); rr = np.interp(c, s, r); th = np.arange(8) * np.pi / 4
    for i in range(n):
        t = nrm(pp[i + 1] - pp[i]); x = nrm(np.cross(t, [0, 1., 0] if abs(t[1]) < .9 else [1., 0, 0])); y = np.cross(t, x); ring = np.cos(th)[:, None] * x + np.sin(th)[:, None] * y; pts = np.vstack([pp[i] + ring * rr[i], pp[i + 1] + ring * rr[i + 1]]); pts[:, 2] = np.maximum(pts[:, 2], zmin); out.append([tuple(map(float, v)) for v in pts])
    return out

# =====================================================================================
# 5. LEAVES, NEEDLES, BLADES
# =====================================================================================
def leaf_shape(ts, hw, fold=.10, tip=1.):
    """Half outline (stations ts, half widths hw) -> vertices (t, s, h) and triangles, folded along the midrib. 4 triangles per station."""
    k = len(ts); V = [(0, 0, 0), (tip, 0, 0)]; mid, L, R = [], [], []
    for t, w in zip(ts, hw): mid.append(len(V)); V.append((t, 0, -fold * w)); L.append(len(V)); V.append((t, -w, fold * w * .6)); R.append(len(V)); V.append((t, w, fold * w * .6))
    F = [(0, mid[0], R[0]), (0, L[0], mid[0])]
    for i in range(k - 1): F += [(mid[i], mid[i + 1], R[i]), (R[i], mid[i + 1], R[i + 1]), (mid[i], L[i], mid[i + 1]), (L[i], L[i + 1], mid[i + 1])]
    F += [(mid[-1], 1, R[-1]), (mid[-1], L[-1], 1)]; return np.array(V, float), np.array(F)
LEAF2 = np.array([(0, 0, 0), (.47, -.5, .09), (1, 0, 0), (.47, .5, .09)], float), np.array([(0, 2, 3), (0, 1, 2)])        # two triangles, for whole crowns
LEAF4 = leaf_shape([.46], [.5]); LEAF8 = leaf_shape([.28, .66], [.40, .48]); LEAF_HEART = leaf_shape([.06, .30, .66], [.34, .50, .30], .14); LEAF_OAK = leaf_shape([.16, .30, .40, .55, .64, .80], [.20, .38, .22, .50, .27, .36], .10); LEAF_LONG = leaf_shape([.12, .42, .76], [.30, .50, .34], .12); LEAF_IVY = leaf_shape([.10, .30, .48, .62], [.34, .50, .24, .26], .06); PINNA = leaf_shape([.10, .30, .42, .66], [.40, .50, .30, .32], .06)

def leaves(b, pos, d, up, L, W, cell, tpl=LEAF4, droop=0., out=None, mix_=.6, shade=.2, sway=.7, phase=0., rnd=None, curl=0.):
    """One leaf per row of pos. d = direction, up = side the leaf shows. out = crown direction: normals lean that way, so the crown shades as one volume."""
    pos = np.asarray(pos, float); n = len(pos)
    if n == 0: return b
    B = lambda a: np.broadcast_to(np.asarray(a, float), (n,))[:, None]; d = nrm(np.broadcast_to(d, (n, 3))); up = np.broadcast_to(up, (n, 3)); u = nrm(up - d * (up * d).sum(1, keepdims=True)); side = np.cross(u, d); T, F = tpl; t, s, h = T.T; m = len(T); L_, W_ = B(L), B(W); z = h[None] * W_ * 1.6 - B(droop) * t[None] ** 2 * L_ + B(curl) * (2 * s[None]) ** 2 * W_
    V = pos[:, None] + d[:, None] * (t[None] * L_)[..., None] + side[:, None] * (s[None] * W_)[..., None] + u[:, None] * z[..., None]; ln = nrm(u[:, None] + side[:, None] * (-np.sign(s) * .25)[None, :, None] + d[:, None] * (2 * B(droop) * t[None])[..., None])
    N = ln if out is None else nrm(ln * (1 - mix_) + nrm(np.broadcast_to(np.asarray(out, float), (n, 3)))[:, None] * mix_); f = (F[None] + (np.arange(n) * m)[:, None, None]).reshape(-1, 3); uv = cell_uv(np.broadcast_to(cell, (n,))[:, None], t[None], s[None]).reshape(-1, 2); rnd = np.random.default_rng(n).random(n) if rnd is None else rnd
    K = np.stack([np.zeros(n * m), np.zeros(n * m), np.repeat(np.broadcast_to(shade, (n,)), m), np.repeat(rnd, m)], 1); Wd = np.stack([(B(sway) + .22 * t[None]).ravel(), np.repeat(np.broadcast_to(phase, (n,)), m)], 1); return b.add(V.reshape(-1, 3), f, uv[f], K, ATLAS, n=N.reshape(-1, 3), w=Wd)

def spikes(b, p0, p1, w, cell, shade=.3, sway=0., phase=0., seed=0, k=3):
    """Thin tapered stems, one per row: k-sided pyramids."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); n = len(p0); d = nrm(p1 - p0); x = nrm(np.cross(d, np.where(np.abs(d[:, 2:3]) > .9, [[1., 0, 0]], [[0, 0, 1.]]))); y = np.cross(d, x); th = np.arange(k) * 2 * np.pi / k; ring = x[:, None] * np.cos(th)[None, :, None] + y[:, None] * np.sin(th)[None, :, None]; V = np.concatenate([p0[:, None] + ring * np.broadcast_to(np.asarray(w, float), (n,))[:, None, None], p1[:, None]], 1); j = np.arange(k); F = np.stack([j, (j + 1) % k, np.full(k, k)], 1); F = (F[None] + (np.arange(n) * (k + 1))[:, None, None]).reshape(-1, 3)
    uv = cell_uv(np.broadcast_to(cell, (n,))[:, None, None], np.array([[[0., 0., 1.]]]), np.array([[[-.3, .3, 0.]]])); uv = np.broadcast_to(uv, (n, 1, 3, 2)); uv = np.broadcast_to(uv, (n, k, 3, 2)).reshape(-1, 3, 2); r = np.random.default_rng(seed).random(n); K = np.stack([np.zeros(n * (k + 1)), np.zeros(n * (k + 1)), np.repeat(np.broadcast_to(shade, (n,)), k + 1), np.repeat(r, k + 1)], 1); sw = np.broadcast_to(sway, (n,)); W = np.stack([np.repeat(sw, k + 1), np.repeat(np.broadcast_to(phase, (n,)), k + 1)], 1); return b.add(V.reshape(-1, 3), F, uv, K, ATLAS, n=np.concatenate([ring, d[:, None]], 1).reshape(-1, 3), w=W)

GOLD = 2.399963
def sprigs(b, pos, d, n, Ls, L, W, cells, seed, crown=None, tpl=LEAF4, shade=.2, sway=.6, phase=0., spread=.85, light=.25, droop=.12, stem=.0045, mix_=.62, hang=0., upk=.55, probs=None):
    """Short twigs with n leaves each. crown = (centre, radii) gives the outward direction."""
    pos = np.asarray(pos, float); m = len(pos)
    if m == 0: return b
    r = np.random.default_rng(seed); d = nrm(d); Ls = np.broadcast_to(Ls, (m,)) * r.uniform(.7, 1.25, m); out = nrm((pos - crown[0]) / np.asarray(crown[1]) ** 2) if crown is not None else np.broadcast_to(UP, (m, 3)); x = nrm(np.cross(d, r.normal(size=(m, 3)))); y = np.cross(d, x); k = (np.arange(n) + .6) / n; a = r.uniform(0, 6.283, (m, 1)) + np.arange(n)[None] * GOLD + r.normal(0, .25, (m, n)); rad = x[:, None] * np.cos(a)[..., None] + y[:, None] * np.sin(a)[..., None]
    p = pos[:, None] + d[:, None] * (k[None] * Ls[:, None])[..., None] - UP * (hang * (k[None] * Ls[:, None]) ** 2)[..., None]; tipb = (1 - k)[None, :, None]; ld = nrm(d[:, None] * (.45 + .5 * (1 - tipb)) + rad * spread * (.45 + .55 * tipb) + out[:, None] * .22 + SUN * light * .5 - UP * hang * .5); up = nrm(out[:, None] * .55 + UP * upk + SUN * light + r.normal(0, .38, (m, n, 3))); sz = r.uniform(.72, 1.18, (m, n)) * (1 - .18 * (1 - tipb[..., 0]))
    if stem: spikes(b, pos - d * .01, p[:, -1] + d * .01, stem, CELL["twig"], .3, sway, phase, seed + 1)
    ph = np.broadcast_to(phase, (m,)); cl = r.choice(np.array([CELL[c] for c in cells]), (m, n), p=probs); return leaves(b, p.reshape(-1, 3), ld.reshape(-1, 3), up.reshape(-1, 3), (L * sz).ravel(), (W * sz).ravel(), cl.ravel(), tpl, droop * r.uniform(.3, 1.6, m * n), np.repeat(out, n, 0) if crown is not None else None, mix_, np.repeat(np.broadcast_to(shade, (m,)), n) * r.uniform(.7, 1.3, m * n), np.repeat(np.broadcast_to(sway, (m,)), n), np.repeat(ph, n), r.random(m * n))

def needles(b, pos, d, n, L, W, cell, seed, along=0., spread=.8, crown=None, shade=.2, sway=.6, phase=0., mix_=.55, lift=0.):
    """n thin triangles per row, spread around the direction d; along = length of twig they are set on."""
    pos = np.asarray(pos, float); m = len(pos)
    if m == 0: return b
    r = np.random.default_rng(seed); d = nrm(d); x = nrm(np.cross(d, r.normal(size=(m, 3)))); y = np.cross(d, x); a = r.uniform(0, 6.283, (m, 1)) + np.arange(n)[None] * GOLD; rad = x[:, None] * np.cos(a)[..., None] + y[:, None] * np.sin(a)[..., None]; k = (np.arange(n) + .5) / n; al = np.broadcast_to(along, (m,)); p = pos[:, None] + d[:, None] * (k[None] * al[:, None])[..., None]; e = np.sqrt(k)[None, :, None] if not np.any(al) else np.ones((1, n, 1)); nd = nrm(d[:, None] * (1.05 - .55 * e * spread) + rad * spread * e + UP * lift + r.normal(0, .10, (m, n, 3))); ln = L * r.uniform(.75, 1.15, (m, n)); sd = nrm(np.cross(nd, r.normal(size=(m, n, 3)))); w = W / 2
    V = np.stack([p - sd * w, p + sd * w, p + nd * ln[..., None]], 2).reshape(-1, 3); q = m * n; F = np.arange(3 * q).reshape(-1, 3); uv = cell_uv(np.full((q, 1), CELL[cell]), np.array([[0., 0., 1.]]), np.array([[-.35, .35, 0.]])); out = nrm((pos - crown[0]) / np.asarray(crown[1]) ** 2) if crown is not None else d; N = nrm(nrm(rad + d[:, None] * .3) * (1 - mix_) + out[:, None] * mix_); rep = lambda v: np.repeat(np.broadcast_to(v, (m,)), 3 * n)
    K = np.stack([np.zeros(3 * q), np.zeros(3 * q), rep(shade), np.repeat(r.random(q), 3)], 1); return b.add(V, F, uv, K, ATLAS, n=np.repeat(N.reshape(-1, 3), 3, 0), w=np.stack([rep(sway) + np.tile([0, 0, .15], q), rep(phase)], 1))

def blades(b, root, az, tilt, bend, L, W, cell, seed, seg=4, twist=.3, shade=.35, upmix=.6, wprof=None, sway=1., zfall=1.3):
    """Grass blades: flat ribbons that lean by `tilt` at the root and bend over by `bend` radians to the tip. 2 seg - 1 triangles each."""
    root = np.asarray(root, float); n = len(root); r = np.random.default_rng(seed); B = lambda a: np.broadcast_to(np.asarray(a, float), (n,))[:, None]; t = np.linspace(0, 1, seg + 1); tm = np.linspace(0, 1, seg * 4 + 1); th = B(tilt) + B(bend) * tm[None] ** zfall; dt = 1 / (seg * 4); f = lambda g: np.c_[np.zeros(n), np.cumsum((g[:, 1:] + g[:, :-1]) / 2 * dt, 1)][:, ::4]; rho, z = f(np.sin(th)), f(np.cos(th)); az = np.broadcast_to(np.asarray(az, float), (n,)); h = np.stack([np.cos(az), np.sin(az), 0 * az], 1); s0 = np.stack([-np.sin(az), np.cos(az), 0 * az], 1); tw = r.normal(0, twist, n)[:, None] * (1 + t[None]); ang = th[:, ::4]; bn = h[:, None] * (-np.cos(ang))[..., None] + UP * np.sin(ang)[..., None]; bn = -bn * -1.; sd = s0[:, None] * np.cos(tw)[..., None] + bn * np.sin(tw)[..., None]
    w = (np.clip(1 - t ** 2.4, 0, 1) * (.55 + .45 * np.clip(t * 4, 0, 1)) if wprof is None else wprof(t))[None] * B(W) / 2; P = root[:, None] + h[:, None] * (rho * B(L))[..., None] + UP * (z * B(L))[..., None]; V = np.stack([P - sd * w[..., None], P + sd * w[..., None]], 2)[:, :-1].reshape(n, -1, 3); V = np.concatenate([V, P[:, -1:]], 1); m = 2 * seg + 1; F = [(2 * i, 2 * i + 1, 2 * i + 3) for i in range(seg - 1)] + [(2 * i, 2 * i + 3, 2 * i + 2) for i in range(seg - 1)] + [(2 * seg - 2, 2 * seg - 1, 2 * seg)]; F = np.array(F); tv = np.r_[np.repeat(t[:-1], 2), 1.]; sv = np.r_[np.tile([-.45, .45], seg), 0.]
    uv = cell_uv(np.broadcast_to(cell, (n,))[:, None], tv[None], sv[None]).reshape(-1, 2); f_ = (F[None] + (np.arange(n) * m)[:, None, None]).reshape(-1, 3); fn = nrm(np.concatenate([np.repeat(bn[:, :-1], 2, 1), bn[:, -1:]], 1)); N = nrm(fn * (1 - upmix) + UP * upmix); sh = np.broadcast_to(shade, (n,))[:, None] * (1.5 - 1.5 * tv[None]) + .02; K = np.stack([np.zeros(n * m), np.zeros(n * m), np.clip(sh, 0, 1).ravel(), np.repeat(r.random(n), m)], 1); W2 = np.stack([(tv[None] ** 1.5 * B(sway)).ravel(), np.repeat(r.random(n), m)], 1); return b.add(V.reshape(-1, 3), f_, uv[f_], K, ATLAS, n=N.reshape(-1, 3), w=W2)

def arc(root, az, tilt, bend, L, n, fall=1.3):
    """Centre line with the same bending as blades()."""
    tm = np.linspace(0, 1, 4 * (n - 1) + 1); th = tilt + bend * tm ** fall; c = lambda g: np.r_[0, np.cumsum((g[1:] + g[:-1]) / 2 / (4 * (n - 1)))][::4]; rho, z = c(np.sin(th)) * L, c(np.cos(th)) * L; return np.asarray(root, float) + np.stack([np.cos(az) * rho, np.sin(az) * rho, z], 1)

def disc(seed, n, R, power=.5):
    r = np.random.default_rng(seed); a, q = r.uniform(0, 6.283, n), R * r.random(n) ** power; return np.stack([np.cos(a) * q, np.sin(a) * q, 0 * a], 1), a

def bracket(b, pos, out, R, thick, seed, tilt=.12):
    """Shelf fungus: flat half dome with a pale underside, sunk 25 % into the wood."""
    r = np.random.default_rng(seed); o = nrm(np.asarray(out, float) * [1, 1, 0]); sd = np.array([-o[1], o[0], 0]); na, nr = 11, 4; a = np.linspace(-1.9, 1.9, na); q = np.linspace(0, 1, nr + 1)[1:]; wob = 1 + .10 * np.sin(a * 3 + r.uniform(0, 6)) + .06 * r.normal(size=na); A, Q = np.meshgrid(a, q, indexing="ij"); rr = R * Q * wob[:, None]; top = thick * (1 - Q ** 2.2) + thick * .10 * np.cos(Q * 18) * Q; X = np.cos(A) * rr - R * .25; Y = np.sin(A) * rr * 1.15; c = np.asarray(pos, float); P = lambda x, y, z: c + x[..., None] * o + y[..., None] * sd + (z + tilt * x)[..., None] * UP; V1 = np.vstack([P(np.array([-R * .25]), np.array([0.]), np.array([thick])), P(X, Y, top).reshape(-1, 3)]); V2 = np.vstack([P(np.array([-R * .25]), np.array([0.]), np.array([-thick * .9])), P(X, Y, -thick * .9 * (1 - Q)).reshape(-1, 3)])
    I = 1 + np.arange(na * nr).reshape(na, nr); T = [(0, I[i, 0], I[i + 1, 0]) for i in range(na - 1)] + [t for i in range(na - 1) for j in range(nr - 1) for t in ((I[i, j], I[i, j + 1], I[i + 1, j + 1]), (I[i, j], I[i + 1, j + 1], I[i + 1, j]))]; T = np.array(T); tq = np.r_[0, Q.ravel()]; sa = np.r_[0, (A / 3.8).ravel()]; rd = r.random(); [b.add(v, f, cell_uv(CELL[cl], tq, sa)[f], [0, 0, g, rd], ATLAS) for v, f, cl, g in ((V1, T, "fungus_top", .15), (V2, T[:, ::-1], "fungus_under", .45))]; return b

def ball(b, pos, rad, cell, seed, sub=2, squash=1., dent=.0, phase=0., sway=.6):
    """Fruit, bud or knuckle in one atlas cell."""
    V, F = C._ico(sub); r = np.random.default_rng(seed); N = V.copy(); V = V * (1 - dent * np.exp(-((1 - np.abs(V[:, 2:])) / .12) ** 2)); V = V * [rad, rad, rad * squash]; t, s = np.clip(.5 + .5 * N[:, 2], .02, .98), np.arctan2(N[:, 1], N[:, 0]) / 6.283; T = F; ss = s[T]; ss = np.where((ss.max(1, keepdims=True) - ss.min(1, keepdims=True) > .5) & (ss < 0), ss + 1, ss); ss = np.abs(((ss + .5) % 2) - 1) - .5; uv = cell_uv(CELL[cell], t[T], ss * .9); return b.add(V @ rot("z", r.uniform(0, 6)).T + np.asarray(pos, float), T, uv, [0, 0, .15, r.random()], ATLAS, w=(sway, phase))
