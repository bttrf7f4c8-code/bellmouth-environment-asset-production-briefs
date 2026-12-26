"""Cloth, glaze, bread, fish and ice for the shop fronts of this batch. The recipes that already existed are the same as in Batch_009 to Batch_018, so every texture of the same name is
the same file. New here: yellow and white awning cloth (ClothStripedYellow) and crushed ice (CrushedIce)."""
import math
from orra_look_materials import *
from orra_look_materials import canvas
from orra_core import finish, fbm, sstep, mix, ramp, col, worley, warp, blur, register_material
import orra_core as core

def tex_stripe(out, n=1024):
    """Slate-blue and natural striped cloth, stripes along U, 1 m."""
    w, lo, mid, fine = canvas(n, 941); v = (np.arange(n)[:, None] / n * 8 + mid * .012) % 1; s = sstep(.46, .50, v) * sstep(1., .96, v) + .0; thin = sstep(.20, .23, v) * sstep(.29, .26, v); k = np.clip(s + thin, 0, 1); a = ramp(np.clip(.5 + .3 * lo + .2 * mid, 0, 1), [(0, (.50, .465, .39)), (1, (.72, .69, .61))]); b_ = ramp(np.clip(.5 + .35 * lo + .25 * mid, 0, 1), [(0, (.150, .200, .235)), (1, (.300, .365, .395))])
    finish(out, "ClothStriped", 1., mix(a, b_, k) * (.90 + .12 * w)[..., None], w * .22 + mid * .2, .90 + .04 * fine, ao_px=(2, 4))
def tex_glaze(out, n=1024):
    """Slate-blue to grey-green running glaze with fine crackle; V runs up the pot, 0.5 m."""
    lo, mid, fine = fbm(n, 3, 3, 5, 961), fbm(n, 20, 6, 4, 962), fbm(n, 160, 160, 2, 963); F1, F2, I = worley(n, 30, 964); cr = sstep(.045, .0, warp(F2 - F1, lo * .02, mid * .01)); run = fbm(n, 44, 3, 4, 965); t = np.clip(.50 + .30 * lo + .28 * run + .10 * fine, 0, 1)
    rgb = ramp(t, [(0, (.120, .195, .215)), (.45, (.215, .315, .325)), (.8, (.355, .445, .415)), (1, (.520, .560, .480))]); sp = (fbm(n, 90, 90, 2, 966) > .52).astype(np.float32); rgb = mix(rgb, col(.23, .15, .10), blur(sp, .7) * .7); finish(out, "GlazedCeramic", .5, mix(rgb, col(.10, .12, .12), cr * .45), lo * .4 + run * .3 - cr * .15, .20 + .07 * fine + .16 * cr, ao_px=(2, 5))
def tex_cream(out, n=1024):
    """Cream tin-style glaze with fine crackle and iron specks, 0.5 m."""
    lo, mid, fine = fbm(n, 3, 3, 5, 1031), fbm(n, 16, 16, 4, 1032), fbm(n, 160, 160, 2, 1033); F1, F2, I = worley(n, 26, 1034); cr = sstep(.040, .0, warp(F2 - F1, lo * .02, mid * .01)); sp = blur((fbm(n, 80, 80, 2, 1036) > .50).astype(np.float32), .7); t = np.clip(.55 + .30 * lo + .18 * mid, 0, 1); rgb = ramp(t, [(0, (.565, .510, .400)), (.6, (.725, .680, .570)), (1, (.800, .770, .680))]); rgb = mix(rgb, col(.33, .23, .15), sp * .55); finish(out, "GlazedCream", .5, mix(rgb, col(.47, .39, .29), cr * .35), lo * .4 - cr * .15, .22 + .06 * fine + .12 * cr, ao_px=(2, 5))
def _weave(n, seed): return canvas(n, seed)
def tex_linen(out, n=1024):
    """Plain linen dyed a faded clay red, slubs along U, 1 m."""
    w, lo, mid, fine = _weave(n, 1211); slub = fbm(n, 3, 200, 3, 1214); t = np.clip(.5 + .24 * lo + .2 * mid + .2 * slub, 0, 1); rgb = ramp(t, [(0, (.275, .125, .092)), (.5, (.400, .205, .155)), (1, (.520, .300, .235))]); finish(out, "LinenClay", 1., rgb * (.88 + .14 * w)[..., None], w * .20 + slub * .25 + mid * .15, .90 + .04 * fine, ao_px=(2, 4))
def tex_crust(out, n=512):
    """Baked crust, golden to dark, floury, 0.25 m."""
    lo, mid, fine = fbm(n, 3, 3, 5, 1001), fbm(n, 14, 14, 5, 1002), fbm(n, 110, 110, 2, 1003); fl = sstep(.12, .5, fbm(n, 6, 6, 5, 1004) + fine * .15); t = np.clip(.45 + .30 * lo + .25 * mid + .08 * fine, 0, 1); rgb = ramp(t, [(0, (.215, .105, .045)), (.45, (.450, .250, .105)), (.8, (.640, .420, .200)), (1, (.760, .570, .330))]); finish(out, "BreadCrust", .25, mix(rgb, col(.80, .74, .62), fl * .5), mid * 1.2 + fine * .3, .70 + .14 * fl, ao_px=(2, 5))
FOOD = ["apple", "greenapple", "pear", "plum", "quince", "onion", "potato", "beet", "carrot", "turnip", "squash", "fig", "garlic", "pepper", "tomato", "dried"]
def tex_food(out, n=1024):
    """Skins of 16 kinds of fruit and roots, 8 x 2 cells: stem end at the top of a cell, bottom end at its foot."""
    y, x = np.mgrid[0:n, 0:n] / n; c = np.minimum((x * 8).astype(int), 7) + 8 * (y >= .5); v = 1 - (y * 2) % 1; u = (x * 8) % 1; lo, mid, fine = fbm(n, 9, 9, 5, 1301), fbm(n, 48, 28, 4, 1302), fbm(n, 230, 230, 2, 1303); strk = fbm(n, 150, 6, 3, 1304); dots = sstep(.16, .08, worley(n, 120, 1305)[0]); rgb = np.zeros((n, n, 3), np.float32); H = np.zeros((n, n), np.float32); rough = np.full((n, n), .5, np.float32)
    def cell(k, stops, t, h=0., r=.45, speck=0., sc=(.62, .54, .36)):
        nonlocal rgb, H, rough
        m = c == k; q = ramp(np.clip(t, 0, 1), stops); q = mix(q, col(*sc) * np.ones((n, n, 3)), dots * speck); rgb = np.where(m[..., None], q, rgb); H = np.where(m, h, H); rough = np.where(m, r + .06 * mid, rough)
    top, bot = sstep(.80, 1., v), sstep(.18, .0, v); base = .5 + .30 * lo + .16 * mid
    cell(0, [(0, (.62, .52, .24)), (.35, (.56, .27, .14)), (.7, (.42, .105, .075)), (1, (.27, .055, .05))], base + .25 * strk + .15 - .55 * top - .3 * bot, .1 * mid, .36, .35)
    cell(1, [(0, (.30, .33, .13)), (.5, (.44, .48, .20)), (1, (.60, .60, .29))], base + .12 * strk - .2 * top, .1 * mid, .38, .30)
    cell(2, [(0, (.35, .26, .12)), (.5, (.53, .48, .21)), (1, (.66, .58, .29))], base + .2 * mid - .25 * bot, .1 * mid, .48, .50, (.33, .24, .13))
    cell(3, [(0, (.075, .055, .10)), (.5, (.165, .095, .17)), (1, (.32, .27, .36))], base + .35 * lo, .05 * mid, .46)
    cell(4, [(0, (.42, .32, .10)), (.5, (.66, .50, .17)), (1, (.74, .62, .33))], base + .25 * lo - .3 * top, .2 * mid, .62, .15)
    cell(5, [(0, (.34, .16, .07)), (.5, (.56, .32, .15)), (1, (.72, .52, .30))], .5 + .6 * strk + .2 * lo, .35 * strk, .40)
    cell(6, [(0, (.25, .18, .11)), (.5, (.44, .34, .21)), (1, (.57, .47, .32))], base + .22 * mid, .5 * mid - .6 * dots, .85, .55, (.22, .16, .10))
    cell(7, [(0, (.13, .045, .055)), (.5, (.24, .07, .09)), (1, (.38, .17, .17))], base + .3 * strk * (v < .4), .3 * mid, .72)
    ring = np.maximum.reduce([sstep(.010, .003, np.abs(v - a - .01 * lo)) * (np.sin(u * 9 + a * 40) > -.2) for a in (.15, .27, .36, .48, .55, .66, .74, .85, .92)])
    cell(8, [(0, (.40, .17, .05)), (.5, (.66, .30, .09)), (1, (.76, .42, .17))], base + .2 * mid - .5 * ring, -1.0 * ring, .58)
    cell(9, [(0, (.36, .14, .22)), (.30, (.52, .25, .32)), (.42, (.74, .68, .58)), (1, (.80, .76, .66))], .95 - 1.1 * sstep(.45, .85, v) + .15 * lo, .1 * mid, .50)
    rib = .5 + .5 * np.cos(u * 2 * np.pi * 3); cell(10, [(0, (.20, .20, .09)), (.45, (.58, .32, .10)), (1, (.72, .47, .18))], base + .22 * (rib - .5) - .35 * top, 1.2 * rib, .55)
    cell(11, [(0, (.14, .085, .055)), (.5, (.27, .17, .11)), (1, (.40, .29, .20))], base + .4 * strk, .8 * strk, .78)
    cell(12, [(0, (.50, .40, .36)), (.4, (.68, .61, .52)), (1, (.80, .76, .68))], .6 + .5 * strk + .15 * lo - .3 * bot, .4 * strk, .70)
    cell(13, [(0, (.21, .035, .025)), (.6, (.46, .085, .045)), (1, (.60, .22, .09))], base + .15 * strk, .25 * strk, .30)
    cell(14, [(0, (.42, .27, .08)), (.4, (.58, .15, .07)), (1, (.48, .09, .05))], base + .15 - .4 * top, .05 * mid, .28)
    cell(15, [(0, (.36, .20, .09)), (.5, (.60, .41, .20)), (1, (.74, .59, .36))], base + .25 * mid - .35 * sstep(.35, .5, np.abs(v - .5)), .6 * mid, .80)
    finish(out, "FoodSkins", 1., np.clip(rgb * (1 + .05 * fine)[..., None], .01, .95), H, rough, ao_px=(2, 4))
def tex_fish(out, n=1024):
    """Four fish skins, one per quarter of the height: u = nose to tail, v = belly (bottom) to back (top)."""
    y, x = np.mgrid[0:n, 0:n] / n; k = np.minimum((y * 4).astype(int), 3); v = 1 - (y * 4) % 1; lo, mid, fine = fbm(n, 7, 9, 5, 1311), fbm(n, 40, 40, 4, 1312), fbm(n, 220, 220, 2, 1313); sc = np.abs(np.sin(2 * np.pi * (x * 60 + .25 * np.floor(v * 24) % 1)) * np.sin(np.pi * ((v * 24) % 1))); back = sstep(.42, .72, v + .10 * lo)
    S = [((.60, .60, .56), (.115, .155, .165)), ((.56, .50, .40), (.185, .165, .125)), ((.62, .55, .47), (.30, .165, .115)), ((.60, .47, .29), (.36, .24, .13))]; rgb = np.zeros((n, n, 3), np.float32); met = np.zeros((n, n), np.float32)
    for i, (b_, t_) in enumerate(S): q = mix(col(*b_) * np.ones((n, n, 3)), col(*t_) * np.ones((n, n, 3)), back); rgb = np.where((k == i)[..., None], q, rgb)
    bars = sstep(.1, .5, np.sin(x * 2 * np.pi * 13 + 6 * lo) * (v > .60)); rgb = np.where((k == 0)[..., None], mix(rgb, col(.045, .065, .075) * np.ones((n, n, 3)), bars * .75), rgb); sp = sstep(.22, .10, worley(n, 34, 1314)[0]) * (v > .45); rgb = np.where((k == 1)[..., None], mix(rgb, col(.33, .20, .09) * np.ones((n, n, 3)), sp * .8), rgb); rgb = rgb * (1 + .12 * (sc - .4) * (k < 3) + .16 * lo + .10 * mid + .05 * fine)[..., None]
    gill = sstep(.006, .001, np.abs(x - .20 - .05 * np.sin(np.pi * v))) * (v > .15) * (v < .8); eye = sstep(.012, .009, np.hypot(x - .085, (v - .62) * .25)); ew = sstep(.019, .015, np.hypot(x - .085, (v - .62) * .25)); rgb = mix(rgb, col(.10, .08, .07) * np.ones((n, n, 3)), gill * .7); rgb = mix(rgb, col(.52, .46, .30) * np.ones((n, n, 3)), ew); rgb = mix(rgb, col(.015, .015, .018) * np.ones((n, n, 3)), eye)
    finish(out, "FishSkins", 1., np.clip(rgb, .01, .9), sc * .35 * (k < 3) - gill * .8 + mid * .25, np.where(k < 3, .30, .72) + .08 * mid, met, ao_px=(2, 4))
def tex_stripe_yellow(out, n=1024):
    """Broad ochre-yellow and natural stripes, sun-bleached, stripes along U, two pairs on 1 m."""
    w, lo, mid, fine = canvas(n, 1941); v = (np.arange(n)[:, None] / n * 4 + mid * .008) % 1; k = sstep(.245, .262, v) * sstep(.755, .738, v); a = ramp(np.clip(.55 + .3 * lo + .2 * mid, 0, 1), [(0, (.56, .52, .43)), (1, (.78, .75, .67))]); y = ramp(np.clip(.5 + .38 * lo + .25 * mid, 0, 1), [(0, (.520, .335, .085)), (.5, (.660, .455, .145)), (1, (.770, .600, .290))])
    st = sstep(.20, .55, fbm(n, 5, 5, 5, 1945)); rgb = mix(mix(a, y, np.broadcast_to(k, (n, n))), col(.40, .32, .21), st * .28); finish(out, "ClothStripedYellow", 1., rgb * (.90 + .12 * w)[..., None], w * .22 + mid * .2, .90 + .04 * fine, ao_px=(2, 4))
def tex_ice(out, n=1024):
    """Bed of crushed ice, wet, 0.5 m: splinters with sharp edges, pale all through, no dark joints."""
    d1, d2, cid = worley(n, 30, 1951); e1, e2, cid2 = worley(n, 74, 1952); lo, fine = fbm(n, 4, 4, 4, 1953), fbm(n, 160, 160, 2, 1954); g = sstep(.0, .09, d2 - d1); h = sstep(.0, .12, e2 - e1); t = np.clip(.34 + .40 * cid + .20 * cid2 + .10 * lo + .05 * fine, 0, 1)
    rgb = mix(col(.60, .69, .72) * np.ones((n, n, 3), np.float32), ramp(t, [(0, (.64, .73, .76)), (.5, (.78, .84, .85)), (1, (.92, .94, .94))]), g * .7 + .3 * h); finish(out, "CrushedIce", .5, rgb, g * (.5 + 1.3 * cid) * (1 - .5 * d1) + h * (.25 + .4 * cid2), .10 + .16 * cid2 + .06 * (1 - g), ao_px=(1, 3))

STRIPE = register_material("M_BM_ClothStriped", 1., tex_stripe); YELLOW = register_material("M_BM_ClothStripedYellow", 1., tex_stripe_yellow); LINEN = register_material("M_BM_LinenClay", 1., tex_linen)
GLAZE = register_material("M_BM_GlazedCeramic", .5, tex_glaze); CREAM = register_material("M_BM_GlazedCream", .5, tex_cream); CRUST = register_material("M_BM_BreadCrust", .25, tex_crust)
FOODM = register_material("M_BM_FoodSkins", 1., tex_food); FISHM = register_material("M_BM_FishSkins", 1., tex_fish); ICE = register_material("M_BM_CrushedIce", .5, tex_ice)
GLOW = register_material("M_BM_LampGlow", 1., kind="emissive", color=(1., .56, .22))
_get0 = core.get_material
def _get_glow(name, texdir):
    """Lamp glass that keeps its amber colour. Only the look in Blender; names are unchanged."""
    new = name not in core.bpy.data.materials; m = _get0(name, texdir)
    if new and name == GLOW: p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (.55, .22, .05, 1); p.inputs["Emission Color"].default_value = (1., .42, .09, 1); p.inputs["Emission Strength"].default_value = .55; p.inputs["Roughness"].default_value = .25
    return m
core.get_material = _get_glow
P_TEAL, P_MUST, P_PLUM = (tint_instance(PAINT, s, c, True) for s, c in (("BlueGreen", (.070, .145, .150)), ("Mustard", (.42, .285, .105)), ("DarkPlum", (.150, .078, .098))))       # three more joinery paints for the shops
