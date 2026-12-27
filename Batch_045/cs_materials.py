"""Green iron paint, sailcloth, striped awning cloth, red clay and garden leaves. The first four use the recipes of Batch_029, so every texture of the same name is the same file."""
import numpy as np
from orra_core import *
import orra_core as core
from orra_arch_materials import tint_instance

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
def tex_leaf(out, n=512):
    """Broad garden leaves, 0.25 m: calm green with a net of paler veins, a few yellowed and bitten spots."""
    lo, mid, fine = fbm(n, 4, 4, 5, 2451), fbm(n, 14, 14, 5, 2452), fbm(n, 120, 120, 2, 2453); d1, d2, cid = worley(n, 26, 2454); vein = sstep(.10, .0, d2 - d1); t = np.clip(.5 + .34 * lo + .26 * mid + .16 * (cid - .5), 0, 1); rgb = ramp(t, [(0, (.150, .225, .085)), (.5, (.235, .325, .125)), (1, (.350, .430, .180))])
    rgb = mix(rgb, col(.46, .52, .28), vein * .35); rgb = mix(rgb, col(.50, .43, .16), sstep(.28, .60, fbm(n, 7, 7, 5, 2455)) * .55); finish(out, "GardenLeaf", .25, rgb * (1 + fine * .05)[..., None], mid * .25 - vein * .15, .62 + .08 * mid, ao_px=(2, 4))
CANVAS = register_material("M_BM_SailCanvas", 1., tex_canvas); TERRA = register_material("M_BM_Terracotta", .5, tex_terracotta); GIRON = register_material("M_BM_IronPaintGreen", 1., tex_iron_green)
TARCLOTH = tint_instance(CANVAS, "Tarred", (.17, .16, .155), False)
LEAF = register_material("M_BM_GardenLeaf", .25, tex_leaf); BLOOM = tint_instance(LEAF, "Bloom", (1.75, .82, 4.2), False)          # lavender heads
