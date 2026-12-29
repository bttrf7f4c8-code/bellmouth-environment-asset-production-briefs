"""Cloth, glaze, clay and brass for the shopfronts. Same recipes as in Batch_009 to Batch_013, so every texture of the same name is the same file."""
import numpy as np
from orra_core import *
import orra_core as core

def canvas(n, seed):
    x = np.arange(n); wx, wy = .5 + .5 * np.cos(2 * np.pi * x * 128 / n), .5 + .5 * np.cos(2 * np.pi * x * 128 / n); chk = ((x // (n // 256))[:, None] + (x // (n // 256))[None]) % 2; w = np.where(chk == 0, wx[None], wy[:, None]).astype(np.float32); return w, fbm(n, 4, 4, 5, seed), fbm(n, 14, 14, 5, seed + 1), fbm(n, 120, 160, 2, seed + 2)
def tex_canvas(out, n=1024):
    """Unbleached sailcloth, weathered, 1 m."""
    w, lo, mid, fine = canvas(n, 931); t = np.clip(.55 + .28 * lo + .22 * mid + .12 * fine, 0, 1); rgb = ramp(t, [(0, (.440, .400, .325)), (.5, (.610, .575, .490)), (1, (.735, .705, .620))]) * (.90 + .12 * w)[..., None]; stain = sstep(.18, .5, fbm(n, 5, 5, 5, 935)); finish(out, "SailCanvas", 1., mix(rgb, col(.41, .345, .25), stain * .40), w * .22 + mid * .2, .90 + .04 * fine, ao_px=(2, 4))
def tex_stripe(out, n=1024):
    """Slate-blue and natural striped cloth, stripes along U, 1 m."""
    w, lo, mid, fine = canvas(n, 941); v = (np.arange(n)[:, None] / n * 8 + mid * .012) % 1; s = sstep(.46, .50, v) * sstep(1., .96, v) + .0; thin = sstep(.20, .23, v) * sstep(.29, .26, v); k = np.clip(s + thin, 0, 1); a = ramp(np.clip(.5 + .3 * lo + .2 * mid, 0, 1), [(0, (.50, .465, .39)), (1, (.72, .69, .61))]); b_ = ramp(np.clip(.5 + .35 * lo + .25 * mid, 0, 1), [(0, (.150, .200, .235)), (1, (.300, .365, .395))])
    finish(out, "ClothStriped", 1., mix(a, b_, k) * (.90 + .12 * w)[..., None], w * .22 + mid * .2, .90 + .04 * fine, ao_px=(2, 4))
def tex_glaze(out, n=1024):
    """Slate-blue to grey-green running glaze with fine crackle; V runs up the pot, 0.5 m."""
    lo, mid, fine = fbm(n, 3, 3, 5, 961), fbm(n, 20, 6, 4, 962), fbm(n, 160, 160, 2, 963); F1, F2, I = worley(n, 30, 964); cr = sstep(.045, .0, warp(F2 - F1, lo * .02, mid * .01)); run = fbm(n, 44, 3, 4, 965); t = np.clip(.50 + .30 * lo + .28 * run + .10 * fine, 0, 1)
    rgb = ramp(t, [(0, (.120, .195, .215)), (.45, (.215, .315, .325)), (.8, (.355, .445, .415)), (1, (.520, .560, .480))]); sp = (fbm(n, 90, 90, 2, 966) > .52).astype(np.float32); rgb = mix(rgb, col(.23, .15, .10), blur(sp, .7) * .7); finish(out, "GlazedCeramic", .5, mix(rgb, col(.10, .12, .12), cr * .45), lo * .4 + run * .3 - cr * .15, .20 + .07 * fine + .16 * cr, ao_px=(2, 5))
def tex_terracotta(out, n=1024):
    """Fired red clay with throwing marks along U and pale lime bloom, 0.5 m."""
    lo, mid, fine = fbm(n, 4, 4, 5, 971), fbm(n, 6, 70, 3, 972), fbm(n, 180, 180, 2, 973); bl = sstep(.05, .55, lo + fbm(n, 12, 12, 5, 974) * .7); t = np.clip(.5 + .25 * mid + .2 * fine + .25 * lo, 0, 1); rgb = ramp(t, [(0, (.330, .170, .115)), (.5, (.480, .270, .190)), (1, (.605, .385, .285))]); finish(out, "Terracotta", .5, mix(rgb, col(.66, .56, .46), bl * .38), mid * .7 + fine * .2, .84 + .05 * fine, ao_px=(2, 6))
def tex_brass(out, n=512):
    """Old brass, brown in the hollows, 0.5 m."""
    lo, mid, fine = fbm(n, 4, 4, 5, 981), fbm(n, 16, 16, 5, 982), fbm(n, 90, 140, 2, 983); tar = sstep(-.05, .45, lo * .7 + mid * .6); a = ramp(np.clip(.5 + .3 * mid + .2 * fine, 0, 1), [(0, (.455, .330, .150)), (1, (.680, .535, .290))]); finish(out, "BrassAged", .5, mix(a, col(.215, .155, .090), tar * .75), mid * .15 + fine * .08, .32 + .28 * tar + .05 * fine, .95 - .35 * tar, ao_px=(2, 4))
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

CANVAS = register_material("M_BM_SailCanvas", 1., tex_canvas); STRIPE = register_material("M_BM_ClothStriped", 1., tex_stripe); LINEN = register_material("M_BM_LinenClay", 1., tex_linen)
GLAZE = register_material("M_BM_GlazedCeramic", .5, tex_glaze); CREAM = register_material("M_BM_GlazedCream", .5, tex_cream); TERRA = register_material("M_BM_Terracotta", .5, tex_terracotta); BRASS = register_material("M_BM_BrassAged", .5, tex_brass); CRUST = register_material("M_BM_BreadCrust", .25, tex_crust)
GLOW = register_material("M_BM_LampGlow", 1., kind="emissive", color=(1., .56, .22))
PANE = register_material("M_BM_PaneGlass", 1., kind="glass", color=(.74, .82, .78))       # clear shop glass: goods behind it stay visible
_get = core.get_material
def _get_clear(name, texdir):
    """Clear glass that lets light through to the goods (a pane is no solid block of glass) and a lamp glass that keeps its amber colour. Only the look in Blender; names are unchanged."""
    new = name not in core.bpy.data.materials; m = _get(name, texdir)
    if new and name == PANE:
        t = m.node_tree; p = next(n for n in t.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Transmission Weight"].default_value = .97; o = next(n for n in t.nodes if n.type == "OUTPUT_MATERIAL")
        ray, clear, mix = (t.nodes.new(k) for k in ("ShaderNodeLightPath", "ShaderNodeBsdfTransparent", "ShaderNodeMixShader")); clear.inputs["Color"].default_value = (.90, .94, .92, 1); t.links.new(ray.outputs["Is Shadow Ray"], mix.inputs[0]); t.links.new(p.outputs[0], mix.inputs[1]); t.links.new(clear.outputs[0], mix.inputs[2]); t.links.new(mix.outputs[0], o.inputs["Surface"])
    if new and name == GLOW: p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (.55, .22, .05, 1); p.inputs["Emission Color"].default_value = (1., .42, .09, 1); p.inputs["Emission Strength"].default_value = .55; p.inputs["Roughness"].default_value = .25
    return m
core.get_material = _get_clear
def tex_bark_oak(out, n=1024):
    """Deep fissures along U (= along the limb)."""
    lo, mid, fine = fbm(n, 4, 5, 5, 701), fbm(n, 10, 40, 4, 702), fbm(n, 60, 160, 2, 703); wy = (fbm(n, 5, 4, 4, 704) * .045 + mid * .006).astype(np.float32); wx = mid * .01
    a = 1 - np.abs(warp(fbm(n, 4, 15, 2, 705, .35), wx, wy)) * 2.4; b_ = 1 - np.abs(warp(fbm(n, 9, 26, 2, 706, .3), wx, wy)) * 2.6; crack = np.clip(np.maximum(sstep(.45, .98, a), .75 * sstep(.55, .99, b_)), 0, 1); cross = sstep(.90, .995, 1 - np.abs(warp(fbm(n, 16, 9, 2, 707), mid * .02, wx))) * (1 - crack)
    H = (1 - crack) * 7 + mid * 1.6 + fine * .7 - cross * 2.2 + lo * 1.5; t = np.clip(.50 + .30 * mid + .20 * fine + .22 * lo, 0, 1); rgb = ramp(t, [(0, (.225, .195, .160)), (.5, (.345, .310, .262)), (1, (.480, .445, .385))])
    rgb = mix(rgb, col(.105, .085, .066), np.clip(crack * .88 + cross * .45, 0, 1)); rgb = mix(rgb, col(.40, .42, .33), sstep(.10, .5, fbm(n, 7, 7, 5, 708)) * (1 - crack) * .42); finish(out, "BarkFissured", 1., rgb, H, .90 + .05 * fine, ao_px=(3, 10, 24))
BARK = "M_BM_BarkFissured"; register_material(BARK, 1., tex_bark_oak)
