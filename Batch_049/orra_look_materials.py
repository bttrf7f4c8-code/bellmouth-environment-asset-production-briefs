"""Clear glass, clay, brass and green iron paint for the doors and windows of this batch. Same recipes as in Batch_018 and Batch_021, so every texture of the same name is the same file."""
import numpy as np
from orra_core import *
import orra_core as core
from orra_arch_materials import tint_instance, PAINT

def canvas(n, seed):
    x = np.arange(n); wx, wy = .5 + .5 * np.cos(2 * np.pi * x * 128 / n), .5 + .5 * np.cos(2 * np.pi * x * 128 / n); chk = ((x // (n // 256))[:, None] + (x // (n // 256))[None]) % 2; w = np.where(chk == 0, wx[None], wy[:, None]).astype(np.float32); return w, fbm(n, 4, 4, 5, seed), fbm(n, 14, 14, 5, seed + 1), fbm(n, 120, 160, 2, seed + 2)
def tex_canvas(out, n=1024):
    """Unbleached sailcloth, weathered, 1 m."""
    w, lo, mid, fine = canvas(n, 931); t = np.clip(.55 + .28 * lo + .22 * mid + .12 * fine, 0, 1); rgb = ramp(t, [(0, (.440, .400, .325)), (.5, (.610, .575, .490)), (1, (.735, .705, .620))]) * (.90 + .12 * w)[..., None]; stain = sstep(.18, .5, fbm(n, 5, 5, 5, 935)); finish(out, "SailCanvas", 1., mix(rgb, col(.41, .345, .25), stain * .40), w * .22 + mid * .2, .90 + .04 * fine, ao_px=(2, 4))
def tex_terracotta(out, n=1024):
    """Fired red clay with throwing marks along U and pale lime bloom, 0.5 m."""
    lo, mid, fine = fbm(n, 4, 4, 5, 971), fbm(n, 6, 70, 3, 972), fbm(n, 180, 180, 2, 973); bl = sstep(.05, .55, lo + fbm(n, 12, 12, 5, 974) * .7); t = np.clip(.5 + .25 * mid + .2 * fine + .25 * lo, 0, 1); rgb = ramp(t, [(0, (.330, .170, .115)), (.5, (.480, .270, .190)), (1, (.605, .385, .285))]); finish(out, "Terracotta", .5, mix(rgb, col(.66, .56, .46), bl * .38), mid * .7 + fine * .2, .84 + .05 * fine, ao_px=(2, 6))
def tex_iron_green(out, n=1024):
    """Many coats of dark green oil paint on rolled iron: soft brush relief, chalked patches, chips down to rust with brown run-off."""
    lo, mid, fine = fbm(n, 3, 3, 5, 611), fbm(n, 14, 14, 5, 612, .6), fbm(n, 160, 160, 2, 613); br = fbm(n, 6, 90, 3, 614); zone = sstep(.02, .55, fbm(n, 4, 5, 4, 617) + .35 * mid)      # chips gather in a few worn zones
    flake = fbm(n, 26, 26, 5, 618, .72); small = fbm(n, 74, 74, 3, 619, .7); chip = np.clip(sstep(.0, .035, flake - .62 + .50 * zone) + .9 * sstep(.0, .05, small - .74 + .34 * zone), 0, 1)
    halo = np.clip(core.blur(chip.astype(np.float32), 7) * 1.4, 0, 1) * (1 - chip); run = np.clip(core.blur(np.roll(chip, 26, 0).astype(np.float32), 20) * 1.5, 0, 1) * (1 - chip)
    green = ramp(np.clip(.5 + .42 * lo + .22 * mid + .10 * br, 0, 1), [(0, (.150, .215, .190)), (.45, (.196, .280, .246)), (.8, (.252, .345, .302)), (1, (.330, .420, .368))])
    green = mix(green, col(.440, .505, .450), sstep(.25, .85, fbm(n, 5, 6, 5, 616) + .25 * fine) * .38); green = mix(green, col(.27, .205, .145), np.clip(halo * .55 + run * .35, 0, .60))
    rust = ramp(np.clip(.5 + .6 * mid + .5 * fine + .3 * small, 0, 1), [(0, (.150, .100, .075)), (.5, (.262, .168, .115)), (1, (.385, .260, .170))])
    finish(out, "IronPaintGreen", 1.0, mix(green, rust, chip), (1 - chip) * .42 + br * .07 + mid * .12 + fine * (.05 + .30 * chip), .40 + .10 * lo + .42 * chip + .16 * halo + .04 * fine, 0. * lo, ao_px=(2, 5))
def tex_brass(out, n=512):
    """Old brass, brown in the hollows, 0.5 m."""
    lo, mid, fine = fbm(n, 4, 4, 5, 981), fbm(n, 16, 16, 5, 982), fbm(n, 90, 140, 2, 983); tar = sstep(-.05, .45, lo * .7 + mid * .6); a = ramp(np.clip(.5 + .3 * mid + .2 * fine, 0, 1), [(0, (.455, .330, .150)), (1, (.680, .535, .290))]); finish(out, "BrassAged", .5, mix(a, col(.215, .155, .090), tar * .75), mid * .15 + fine * .08, .32 + .28 * tar + .05 * fine, .95 - .35 * tar, ao_px=(2, 4))
CANVAS = register_material("M_BM_SailCanvas", 1., tex_canvas); TERRA = register_material("M_BM_Terracotta", .5, tex_terracotta); BRASS = register_material("M_BM_BrassAged", .5, tex_brass); GIRON = register_material("M_BM_IronPaintGreen", 1., tex_iron_green)
P_DEEP = tint_instance(PAINT, "DeepGreen", (.095, .150, .118), True)                       # joinery in the same family of green as the iron
PANE = register_material("M_BM_PaneGlass", 1., kind="glass", color=(.74, .82, .78))       # clear shop glass: goods behind it stay visible
_get = core.get_material
def _get_clear(name, texdir):
    """Clear glass that lets light through to the goods (a pane is no solid block of glass). Only the look in Blender; names are unchanged."""
    new = name not in core.bpy.data.materials; m = _get(name, texdir)
    if new and name == PANE:
        t = m.node_tree; p = next(n for n in t.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Transmission Weight"].default_value = .97; o = next(n for n in t.nodes if n.type == "OUTPUT_MATERIAL")
        ray, clear, mix = (t.nodes.new(k) for k in ("ShaderNodeLightPath", "ShaderNodeBsdfTransparent", "ShaderNodeMixShader")); clear.inputs["Color"].default_value = (.90, .94, .92, 1); t.links.new(ray.outputs["Is Shadow Ray"], mix.inputs[0]); t.links.new(p.outputs[0], mix.inputs[1]); t.links.new(clear.outputs[0], mix.inputs[2]); t.links.new(mix.outputs[0], o.inputs["Surface"])
    return m
core.get_material = _get_clear
G_SEA = register_material("M_BM_GlassSeaGreen", 1., kind="glass", color=(.13, .30, .27)); G_AMBER = register_material("M_BM_GlassAmber", 1., kind="glass", color=(.55, .34, .12))       # coloured panes in the borders of leaded windows
