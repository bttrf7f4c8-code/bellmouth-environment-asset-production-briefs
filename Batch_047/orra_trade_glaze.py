"""Glazed tiles in slate blue and cream; same recipes as in Batch_029, so the textures of the same name are the same files."""
from orra_look_materials import *
from orra_core import finish, fbm, sstep, mix, ramp, col, worley, warp, blur, register_material
def tex_glaze(out, n=1024):
    """Slate-blue to grey-green running glaze with fine crackle; V runs up the pot, 0.5 m."""
    lo, mid, fine = fbm(n, 3, 3, 5, 961), fbm(n, 20, 6, 4, 962), fbm(n, 160, 160, 2, 963); F1, F2, I = worley(n, 30, 964); cr = sstep(.045, .0, warp(F2 - F1, lo * .02, mid * .01)); run = fbm(n, 44, 3, 4, 965); t = np.clip(.50 + .30 * lo + .28 * run + .10 * fine, 0, 1)
    rgb = ramp(t, [(0, (.120, .195, .215)), (.45, (.215, .315, .325)), (.8, (.355, .445, .415)), (1, (.520, .560, .480))]); sp = (fbm(n, 90, 90, 2, 966) > .52).astype(np.float32); rgb = mix(rgb, col(.23, .15, .10), blur(sp, .7) * .7); finish(out, "GlazedCeramic", .5, mix(rgb, col(.10, .12, .12), cr * .45), lo * .4 + run * .3 - cr * .15, .20 + .07 * fine + .16 * cr, ao_px=(2, 5))
def tex_cream(out, n=1024):
    """Cream tin-style glaze with fine crackle and iron specks, 0.5 m."""
    lo, mid, fine = fbm(n, 3, 3, 5, 1031), fbm(n, 16, 16, 4, 1032), fbm(n, 160, 160, 2, 1033); F1, F2, I = worley(n, 26, 1034); cr = sstep(.040, .0, warp(F2 - F1, lo * .02, mid * .01)); sp = blur((fbm(n, 80, 80, 2, 1036) > .50).astype(np.float32), .7); t = np.clip(.55 + .30 * lo + .18 * mid, 0, 1); rgb = ramp(t, [(0, (.565, .510, .400)), (.6, (.725, .680, .570)), (1, (.800, .770, .680))]); rgb = mix(rgb, col(.33, .23, .15), sp * .55); finish(out, "GlazedCream", .5, mix(rgb, col(.47, .39, .29), cr * .35), lo * .4 - cr * .15, .22 + .06 * fine + .12 * cr, ao_px=(2, 5))
GLAZE = register_material("M_BM_GlazedCeramic", .5, tex_glaze); CREAMG = register_material("M_BM_GlazedCream", .5, tex_cream)
