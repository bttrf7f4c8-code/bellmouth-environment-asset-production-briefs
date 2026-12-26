"""Salt-bleached timber (texture recipe as in Batch_021 and Batch_046) and fresh repair timber."""
from kit_more import *
import orra_core as _c
globals().update({k: v for k, v in vars(_c).items() if not k.startswith("__") and k not in globals()})
def tex_bleached(out, n=2048):
    """Salt-bleached softwood: silver face, raised latewood, dark open checks. Grain along U."""
    dv = (fbm(n, 2, 4, 4, 401) * .014).astype(np.float32); g1, g2 = warp(fbm(n, 2, 110, 4, 402, .6), 0, dv), warp(fbm(n, 4, 460, 2, 403, .6), 0, dv); lo = fbm(n, 3, 9, 5, 404)
    ck = 1 - np.abs(warp(fbm(n, 2, 52, 3, 405, .5), 0, dv)); checks = sstep(.950, .994, ck) * sstep(-.08, .28, warp(fbm(n, 4, 20, 3, 406), 0, dv)); salt = sstep(.05, .55, fbm(n, 6, 16, 5, 407) + .35 * g2)
    H = g1 * 1.5 + g2 * .8 + lo * .5 - checks * 3.4; t = np.clip(.5 + .40 * g1 + .30 * g2 + .25 * lo, 0, 1)
    rgb = ramp(t, [(0, (.36, .335, .30)), (.35, (.51, .485, .445)), (.65, (.635, .61, .57)), (1, (.755, .735, .69))]); rgb = mix(rgb, col(.55, .43, .30), sstep(.05, .6, fbm(n, 3, 12, 4, 408)) * .30); rgb = mix(rgb, col(.80, .79, .755), salt * .30); rgb = mix(rgb, col(.115, .10, .085), checks * .85)
    finish(out, "HarborTimberBleached", 2.0, rgb, H, .86 + .07 * g1 + .06 * checks, ao_px=(2, 6, 14))
BLEACH = register_material("M_BM_HarborTimberBleached", 2., tex_bleached)
def tex_sheetcopper(out, n=1024):
    """Hand-laid copper sheet after years of sea air: green bloom that gathers in clouds and runs, brown metal left between, shallow hammer dents. Water runs along U."""
    lo, mid, fine = fbm(n, 3, 4, 4, 1371), fbm(n, 9, 11, 4, 1372, .55), fbm(n, 150, 150, 2, 1373); wv = (lo * .010).astype(np.float32); run = warp(fbm(n, 2, 26, 4, 1374, .6), 0 * wv, wv); thin = warp(fbm(n, 3, 84, 3, 1375, .6), 0 * wv, wv)
    d = worley(n, 15, 1376); d = np.asarray(d[0] if isinstance(d, tuple) else d, np.float32); dent = (d - d.mean()) / (d.std() + 1e-6)
    w = lo * .62 + mid * .55 + run * .62 + thin * .18; a, c = np.quantile(w, (.02, .40)); g = sstep(a, c, w)                      # share of green bloom
    cu = ramp(np.clip(.5 + .55 * mid + .25 * thin, 0, 1), [(0, (.270, .215, .165)), (.5, (.350, .275, .205)), (1, (.430, .335, .245))]); pa = ramp(np.clip(.5 + .40 * run + .35 * mid + .12 * thin, 0, 1), [(0, (.225, .325, .295)), (.5, (.335, .450, .405)), (1, (.480, .590, .535))])
    rgb = mix(cu, pa, g * .94); edge = np.clip(1 - np.abs(g - .5) * 2.4, 0, 1); rgb = mix(rgb, col(.215, .235, .200), edge * .45); salt = sstep(1.0, 2.1, thin / (thin.std() + 1e-6)) * g; rgb = mix(rgb, col(.66, .72, .67), salt * .22)
    finish(out, "CopperSheetSea", 1.0, rgb * (1 + fine * .035)[..., None], dent * .10 + mid * .10 + g * .05 + fine * .05, .50 + .30 * g + .04 * mid + .03 * fine, (1 - g) * .45, ao_px=(2, 6))
SHEETCU = register_material("M_BM_CopperSheetSea", 1., tex_sheetcopper)
FRESH = tint_instance(TIMBER, "Fresh", (1.30, 1.14, .92), False)           # new sawn repair timber, still pale
