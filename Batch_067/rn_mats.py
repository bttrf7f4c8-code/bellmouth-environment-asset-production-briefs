"""Materials that Batch_067 adds to the ruin sets of Batches 017 and 041: green iron paint, copper pipe, lead, harbour weed, dry sand (all drawn for earlier batches) and tinted instances for new repair parts."""
import math
import numpy as np
import orra_core as core
from orra_core import *
from orra_ruins import OLD
from orra_animals import CANVAS
from kit_tint import tint_instance
def tex_lead(out, n=1024):
    """Old sheet lead: dull blue-grey with pale carbonate bloom, dressing marks and dark run lines."""
    lo, mid, fine = fbm(n, 3, 3, 5, 821), fbm(n, 14, 14, 5, 822, .58), fbm(n, 160, 160, 2, 823); run = warp(fbm(n, 40, 4, 4, 824), mid * .02, lo * .02); d = worley(n, 34, 825)[0]; bl = sstep(-.05, .45, lo * .6 + mid * .5 + run * .4)
    rgb = ramp(np.clip(.5 + .4 * mid + .3 * run, 0, 1), [(0, (.20, .205, .215)), (.5, (.285, .295, .305)), (1, (.37, .38, .385))]); rgb = mix(rgb, col(.50, .51, .505), bl * .24) * (1 + fine * .05)[..., None]
    finish(out, "LeadSheet", 1.0, rgb, lo * 1.2 + mid * .5 + fine * .08 - sstep(.5, .1, d) * .7, .56 + .20 * bl + .05 * fine, np.clip(.30 - bl * .3, 0, 1), ao_px=(3, 9))
def tex_copper_pipe(out, n=512):
    """Copper tube in daily use: brown, brighter where hands and cloths pass, a little green in the dirt. 0.5 m."""
    lo, mid, fine = fbm(n, 4, 4, 5, 991), fbm(n, 16, 18, 5, 992), fbm(n, 120, 120, 2, 993); dark = sstep(-.10, .40, lo * .6 + mid * .7); vg = sstep(.22, .50, fbm(n, 9, 9, 5, 994, .65)) * .75; a = ramp(np.clip(.5 + .35 * mid + .2 * fine, 0, 1), [(0, (.420, .235, .150)), (1, (.640, .385, .260))])
    a = mix(a, col(.205, .125, .090), dark * .70); a = mix(a, col(.330, .470, .400), vg); finish(out, "CopperPipe", .5, a, mid * .12 + fine * .07 + vg * .10, .34 + .22 * dark + .30 * vg + .05 * fine, np.clip(.96 - .30 * dark - .85 * vg, 0, 1), ao_px=(2, 4))
def tex_iron_green(out, n=1024):
    """Many coats of dark green oil paint on rolled iron: soft brush relief, chalked patches, chips down to rust with brown run-off."""
    lo, mid, fine = fbm(n, 3, 3, 5, 611), fbm(n, 14, 14, 5, 612, .6), fbm(n, 160, 160, 2, 613); br = fbm(n, 6, 90, 3, 614); zone = sstep(.02, .55, fbm(n, 4, 5, 4, 617) + .35 * mid)      # chips gather in a few worn zones
    flake = fbm(n, 26, 26, 5, 618, .72); small = fbm(n, 74, 74, 3, 619, .7); chip = np.clip(sstep(.0, .035, flake - .62 + .50 * zone) + .9 * sstep(.0, .05, small - .74 + .34 * zone), 0, 1)
    halo = np.clip(core.blur(chip.astype(np.float32), 7) * 1.4, 0, 1) * (1 - chip); run = np.clip(core.blur(np.roll(chip, 26, 0).astype(np.float32), 20) * 1.5, 0, 1) * (1 - chip)
    green = ramp(np.clip(.5 + .42 * lo + .22 * mid + .10 * br, 0, 1), [(0, (.150, .215, .190)), (.45, (.196, .280, .246)), (.8, (.252, .345, .302)), (1, (.330, .420, .368))])
    green = mix(green, col(.440, .505, .450), sstep(.25, .85, fbm(n, 5, 6, 5, 616) + .25 * fine) * .38); green = mix(green, col(.27, .205, .145), np.clip(halo * .55 + run * .35, 0, .60))
    rust = ramp(np.clip(.5 + .6 * mid + .5 * fine + .3 * small, 0, 1), [(0, (.150, .100, .075)), (.5, (.262, .168, .115)), (1, (.385, .260, .170))])
    finish(out, "IronPaintGreen", 1.0, mix(green, rust, chip), (1 - chip) * .42 + br * .07 + mid * .12 + fine * (.05 + .30 * chip), .40 + .10 * lo + .42 * chip + .16 * halo + .04 * fine, 0. * lo, ao_px=(2, 5))
def tex_weed(out, n=512):
    """Bladder-weed fronds: ribs along U, olive to brown."""
    a, m, f = fbm(n, 3, 26, 3, 431), fbm(n, 6, 6, 5, 432), fbm(n, 90, 90, 2, 433); F1, _, I = worley(n, 26, 434); bl = sstep(.34, .20, F1) * (I > .6)
    rgb = ramp(np.clip(.45 + .4 * a + .4 * m + .15 * f + .15 * bl, 0, 1), [(0, (.095, .085, .04)), (.5, (.215, .195, .075)), (1, (.40, .365, .15))]); finish(out, "HarborWeed", .5, rgb, a * .6 + m * .5 + bl * 1.4 + f * .1, .38 + .14 * m, ao_px=(2, 6))
def fronds(b, P, N, L, W, seed, spread=.28):
    """Hanging weed ribbons rooted at P on surfaces with normals N. Front and back faces are both modelled."""
    P, N = np.asarray(P, float), np.asarray(N, float); n = len(P); rg = np.random.default_rng(seed); m = 5; L = np.broadcast_to(L, (n,)) * rg.uniform(.6, 1.25, n); W = np.broadcast_to(W, (n,)) * rg.uniform(.7, 1.3, n); t = np.linspace(0, 1, m); S = np.cross(N, [0, 0, 1.]); S /= np.maximum(np.linalg.norm(S, axis=1), 1e-6)[:, None]
    drift = rg.uniform(-spread, spread, n)[:, None] * t ** 1.6 + .07 * np.sin(t * 6 + rg.uniform(0, 6, n)[:, None]) * t; out = .012 + .030 * np.sin(np.pi * np.minimum(t * 1.2, 1)) * rg.uniform(.4, 1.5, n)[:, None]; ctr = P[:, None] + N[:, None] * out[..., None] + S[:, None] * (drift * L[:, None])[..., None] - np.array([0, 0, 1.]) * (t * L[:, None])[..., None]
    w = W[:, None] * np.array([.55, 1., .9, .7, .15]) / 2; tw = rg.uniform(-.5, .5, n)[:, None] * t; side = S[:, None] * np.cos(tw)[..., None] + N[:, None] * np.sin(tw)[..., None]; V = np.stack([ctr - side * w[..., None], ctr + side * w[..., None]], 2).reshape(-1, 3)
    i, k = [q.ravel() for q in np.meshgrid(np.arange(n), np.arange(m - 1), indexing="ij")]; a = i * m * 2 + k * 2; F = np.stack([a, a + 2, a + 3, a + 1], 1); tl = np.outer(L, t); u = lambda kk, s: np.stack([tl[i, kk], s * W[i]], 1) / TILE_M[WEED] + np.c_[i * .37, i * .61] % 1
    U = np.stack([u(k, 0), u(k + 1, 0), u(k + 1, 1), u(k, 1)], 1); C = np.zeros((len(V), 4)); C[:, 0] = .75; C[:, 2] = .25; C[:, 3] = np.repeat(rg.random(n), m * 2); b.add(V, F, U, C, WEED); b.add(V, F[:, ::-1], U[:, ::-1], C, WEED); return b
def barnacles(b, P, N, seed, r=.010):
    if not len(P): return b
    P, N = np.asarray(P, float), np.asarray(N, float); n = len(P); rg = np.random.default_rng(seed); R = r * rg.uniform(.5, 1.3, n); a = np.arange(6) * np.pi / 3; A = np.cross(N, np.where(np.abs(N[:, 2:]) > .95, [[1., 0, 0]], [[0, 0, 1.]])); A /= np.maximum(np.linalg.norm(A, axis=1), 1e-6)[:, None]; B = np.cross(N, A)
    ring = lambda k, h: (P[:, None] + (A[:, None] * np.cos(a)[None, :, None] + B[:, None] * np.sin(a)[None, :, None]) * (R * k)[:, None, None] + N[:, None] * (R * h)[:, None, None]); V = np.concatenate([ring(1.25, -1.0), ring(.5, .85), ring(.28, .55)], 1).reshape(-1, 3); i, j = [q.ravel() for q in np.meshgrid(np.arange(n), np.arange(6), indexing="ij")]; k = (j + 1) % 6; Fs = [np.stack([i * 18 + o + j, i * 18 + o + k, i * 18 + o + 6 + k, i * 18 + o + 6 + j], 1) for o in (0, 6)]; F = np.vstack(Fs)
    U = V[F][..., [0, 2]] / 2 + V[F][..., [1]] / 2; C = np.tile([.2, 0, .1, 0], (len(V), 1)).astype(float); C[:, 3] = np.repeat(rg.uniform(.7, 1, n), 18); C[np.arange(len(V)) % 18 >= 12, 2] = 1.; return b.add(V, F, U, C, LIME)
def tex_sand(out, n=1024):
    """Dry coarse sand, raked flat: grains, a few dark ones, soft hollows. One tile covers 1 m."""
    lo, mid, fine, grit = fbm(n, 4, 4, 4, 811), fbm(n, 22, 22, 4, 812), fbm(n, 240, 240, 2, 813), fbm(n, 420, 420, 1, 814); rgb = ramp(np.clip(.50 + .22 * lo + .16 * mid + .34 * fine, 0, 1), [(0, (.330, .285, .220)), (.4, (.470, .410, .320)), (.75, (.590, .525, .420)), (1, (.690, .625, .520))]); rgb = np.where((grit > .52)[..., None], rgb * .52, rgb); rgb = np.where((grit < -.55)[..., None], np.minimum(rgb * 1.35, .82), rgb)
    finish(out, "SandDry", 1., rgb, lo * 4 + mid * 1.6 + fine * .9 + grit * .35, .86 + .05 * lo, ao_k=.3)
def capture(fn, n):
    """Run a core texture builder but keep its arrays instead of writing PNGs."""
    box = {}; old = core.finish
    core.finish = lambda out, name, size, rgb, H, rough, metal=0., **k: box.update(rgb=np.asarray(rgb, np.float32), H=np.asarray(H, np.float32), rough=np.asarray(rough, np.float32))
    try: fn(None, n)
    finally: core.finish = old
    return box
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
def tex_iron_rust(out, n=1024):
    """Green paint that rain and salt have lifted: islands of chalky paint on brown iron, rust run-off along V."""
    lo, mid, fine = fbm(n, 3, 3, 5, 2611), fbm(n, 14, 14, 5, 2612, .6), fbm(n, 160, 160, 2, 2613); k = lo * .55 + mid * .55 + fbm(n, 40, 40, 4, 2614, .65) * .45; paint = sstep(-.02, .05, k); edge = np.clip(blur(paint.astype(np.float32), 4) * 2, 0, 1) * (1 - paint)
    green = ramp(np.clip(.5 + .4 * lo + .3 * mid, 0, 1), [(0, (.170, .225, .196)), (.6, (.265, .345, .300)), (1, (.375, .450, .395))]); run = sstep(.05, .5, fbm(n, 60, 4, 4, 2616) + .4 * lo); green = mix(green, col(.30, .205, .135), run * .55)
    rust = ramp(np.clip(.5 + .55 * mid + .5 * fine, 0, 1), [(0, (.130, .080, .056)), (.5, (.275, .158, .098)), (1, (.430, .268, .158))]); finish(out, "IronPaintRusted", 1.0, mix(rust, green, paint), paint * .45 + mid * .20 + fine * (.30 - .22 * paint) + edge * .1, .86 - .30 * paint + .10 * run * paint + .04 * fine, 0. * lo, ao_px=(2, 5))
PAINT = register_material("M_BM_PaintedTimber", 1., tex_paint); RIRON = register_material("M_BM_IronPaintRusted", 1., tex_iron_rust); SLATER = register_material("M_BM_RoofSlate", 1., tex_slate)
GIRON = register_material("M_BM_IronPaintGreen", 1., tex_iron_green); LEAD = register_material("M_BM_LeadSheet", 1., tex_lead); CUP = register_material("M_BM_CopperPipe", .5, tex_copper_pipe); SAND = register_material("M_BM_SandDry", 1., tex_sand)
WEED = register_material("M_BM_HarborWeed", .5, tex_weed)
P_GREEN = tint_instance("M_BM_PaintedTimber", "DeepGreen", (.095, .150, .118), True); P_CREAM = tint_instance("M_BM_PaintedTimber", "Cream", (.80, .72, .55), True)                # dark green and cream oil paint, coming off
SHEETCU = tint_instance(CUP, "SheetBrown", (.80, .68, .62)); TNEW = tint_instance(TIMBER, "Replaced", (1.62, 1.34, .98)); SILVER = tint_instance(TIMBER, "Silver", (1.55, 1.62, 1.72)); TARP = tint_instance(CANVAS, "Tarred", (.17, .16, .155)); ROPETAR = tint_instance(ROPE, "Tarred", (.26, .24, .23))
Y_RED = tint_instance(ROPE, "DyedRed", (1.05, .30, .22)); LNEW = tint_instance(LIME, "Replaced", (1.20, 1.14, 1.04)); NEWS = tint_instance(OLD, "Renewed", (1.36, 1.27, 1.13)); INFILL = tint_instance("M_BM_LimePlaster", "OldRepair", (.86, .80, .70)); WETOLD = tint_instance(OLD, "SeaWorn", (.80, .84, .86))
