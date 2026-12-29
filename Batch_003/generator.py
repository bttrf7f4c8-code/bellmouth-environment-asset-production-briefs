#!/usr/bin/env python3
"""ORRA Batch_003 - Water, shore and wet ground, ORRA-0141 to ORRA-0160 (variant V1, primary shoreline or water feature).

    python generator.py --previews                                   # bpy as a module
    blender -b --factory-startup -P generator.py -- --previews       # or inside Blender 5.2 LTS
Options: --only 141,157  --skip-textures  --detail 0.5  --samples 40  --threads 2  --closeups  --out DIR
--only takes catalog numbers or description names. Solid structures and water sheets are separate FBX files (role "companion").
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from orra_core import *

RPEB, RSTONE, SAND, SILT, SHORE, REED = "M_BM_RiverPebbles", "M_BM_RiverStone", "M_BM_WetSand", "M_BM_SiltDark", "M_BM_ShoreRock", "M_BM_ReedBlade"
WSURF, FOAM = "M_BM_WaterSurface", "M_BM_FoamEdge"

def write_png_any(path, a):
    """8-bit PNG with 1, 3 or 4 channels (the core writer is RGB only)."""
    a = np.ascontiguousarray(a, np.uint8); a = a[..., None] if a.ndim == 2 else a; h, w, c = a.shape; b = a.reshape(h, w * c); raw = np.empty((h, w * c + 1), np.uint8); raw[:, 0] = 2; raw[0, 1:] = b[0]; raw[1:, 1:] = b[1:] - b[:-1]
    ch = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    with open(path, "wb") as f: f.write(b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, {1: 0, 3: 2, 4: 6}[c], 0, 0, 0)) + ch(b"IDAT", zlib.compress(raw.tobytes(), 9)) + ch(b"IEND", b""))

q8 = lambda a: (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)
def dx_normal(H_mm, px_mm):
    dx = (np.roll(H_mm, -1, 1) - np.roll(H_mm, 1, 1)) / (2 * px_mm); dy = (np.roll(H_mm, -1, 0) - np.roll(H_mm, 1, 0)) / (2 * px_mm); nz = 1 / np.sqrt(dx * dx + dy * dy + 1); return np.stack([-dx * nz, -dy * nz, nz], -1)

def tex_riverpebbles(out, n=2048):
    lo, mid, fine = fbm(n, 3, 3, 5, 141), fbm(n, 20, 20, 5, 142), fbm(n, 256, 256, 2, 143)
    H = lo * 8 + mid * 4; ID = np.zeros((n, n), np.float32) - 1
    H, ID = pebble_layer(n, 16000, 4, 10, 144, H, ID, .22, .62); H, ID = pebble_layer(n, 5200, 9, 24, 145, H, ID, .30, .60); H, ID = pebble_layer(n, 700, 22, 48, 146, H, ID, .40, .60)
    s = ID >= 0; t = np.clip(ID, 0, 1); sand = sstep(.10, .50, fbm(n, 5, 5, 5, 147))
    peb = ramp(t, [(0, (.21, .225, .22)), (.18, (.33, .34, .325)), (.36, (.42, .39, .33)), (.52, (.30, .27, .225)), (.68, (.50, .47, .405)), (.82, (.37, .285, .215)), (.92, (.245, .265, .235)), (1, (.60, .575, .52))])
    band = warp(fbm(n, 6, 90, 3, 148), mid * .02, lo * .04); peb = peb * (1 + fine * .10 + band * .16 + mid * .10)[..., None]
    grit = ramp(np.clip(.5 + .5 * mid + .35 * fine, 0, 1), [(0, (.17, .15, .115)), (.6, (.275, .245, .19)), (1, (.37, .335, .265))])
    rgb = np.where(s[..., None], mix(peb, grit, sand * .55), grit); rgb = mix(rgb, col(.155, .18, .085), sstep(.05, .5, fbm(n, 7, 7, 5, 149)) * np.where(s, .42, .25))
    finish(out, "RiverPebbles", 2.0, rgb, blur(H, .7) * 2000 / n * .8, np.where(s, .42, .70) + .06 * mid + sand * .12, ao_k=.8)

def tex_riverstone(out, n=1024):
    lo, mid, hi, fine = fbm(n, 2, 2, 5, 151), fbm(n, 9, 9, 6, 152, .55), fbm(n, 44, 44, 4, 153, .6), fbm(n, 180, 180, 2, 154)
    vein = 1 - np.abs(warp(fbm(n, 3, 5, 4, 155), mid * .05, lo * .06)); v = sstep(.965, .995, vein) * sstep(0, .3, fbm(n, 4, 4, 3, 156)); band = warp(fbm(n, 2, 26, 4, 157), mid * .03, lo * .08)
    H = lo * .8 + mid * .9 + hi * .35 + fine * .10 + v * .25; t = np.clip(.5 + .40 * lo + .30 * mid + .28 * band + .12 * hi, 0, 1)
    rgb = ramp(t, [(0, (.225, .235, .225)), (.35, (.335, .335, .310)), (.65, (.44, .42, .375)), (1, (.56, .54, .49))]) * (1 + fine * .13 + hi * .08)[..., None]
    rgb = mix(rgb, col(.60, .59, .55), v * .6); alg = sstep(.05, .5, fbm(n, 5, 5, 6, 158, .6)); rgb = mix(rgb, col(.205, .215, .105), alg * .42)
    finish(out, "RiverStone", 1.0, rgb, H, .52 + .10 * mid + .10 * alg)

def tex_wetsand(out, n=2048):
    """Ripple crests run along U (parallel to the shore), about 7 cm apart, with forks and faded patches."""
    lo, mid, fine = fbm(n, 3, 3, 5, 161), fbm(n, 24, 24, 4, 162), fbm(n, 330, 330, 2, 163); v = np.arange(n, dtype=np.float32)[:, None] / n
    ph = (v * 28 + fbm(n, 5, 3, 4, 164) * 1.7 + fbm(n, 11, 9, 3, 165) * .80); f = ph % 1; rip = np.where(f < .66, f / .66, (1 - f) / .34); rip = blur(sstep(0, 1, rip).astype(np.float32), 5); rip2 = rip * (.12 + .88 * sstep(-.30, .22, fbm(n, 7, 5, 4, 166)))
    H = rip2 * 5.0 + lo * 5 + mid * 1.1 + fine * .45; ID = np.zeros((n, n), np.float32) - 1; Hp, ID = pebble_layer(n, 520, 2.5, 7, 167, H * n / 2000, ID, .4, .5); s = ID >= 0; H = np.where(s, Hp * 2000 / n, H)
    rgb = ramp(np.clip(.52 + .07 * rip2 + .30 * lo + .20 * mid + .26 * fine, 0, 1), [(0, (.300, .270, .225)), (.4, (.420, .380, .320)), (.75, (.530, .485, .412)), (1, (.625, .580, .500))])
    trough = sstep(.35, .0, rip2) * sstep(-.1, .4, fbm(n, 6, 6, 4, 168)); rgb = mix(rgb, col(.24, .215, .180), trough * .14)                      # dark organic fines settle in the troughs
    rgb = np.where(s[..., None], ramp(np.clip(ID, 0, 1), [(0, (.30, .30, .29)), (.5, (.52, .47, .40)), (.8, (.70, .66, .60)), (1, (.78, .74, .68))]), rgb)
    finish(out, "WetSand", 2.0, rgb, H, .60 + .10 * lo + .10 * rip2 - .12 * trough, ao_k=.35)

def tex_silt(out, n=1024):
    lo, mid, hi, fine = fbm(n, 3, 3, 6, 171), fbm(n, 12, 12, 6, 172, .58), fbm(n, 50, 50, 4, 173), fbm(n, 200, 200, 2, 174); F1, _, I = worley(n, 26, 175); hole = sstep(.16, .05, warp(F1, mid * .01, lo * .01)) * (I > .72)
    H = lo * 6 + mid * 4 + hi * 1.2 + fine * .2 - hole * 5; rgb = ramp(np.clip(.5 + .45 * lo + .35 * mid + .18 * hi, 0, 1), [(0, (.115, .105, .085)), (.5, (.195, .175, .14)), (1, (.30, .27, .215))]); rgb = mix(rgb, col(.17, .18, .085), sstep(.08, .45, fbm(n, 6, 6, 5, 176)) * .5); rgb = mix(rgb, col(.06, .055, .05), hole * .8)
    r = np.random.default_rng(177)
    for _ in range(260):                                       # rotting stem fragments pressed into the mud
        L, th = r.uniform(12, 60), r.uniform(0, 6.283); x, y = r.random(2) * n; k = r.uniform(-.01, .01); t = np.arange(0, L, .5); a = th + k * t; xs = (x + np.cumsum(np.cos(a)) * .5).astype(int) % n; ys = (y + np.cumsum(np.sin(a)) * .5).astype(int) % n; c = col(.36, .30, .19) * r.uniform(.5, 1.1)
        for o in (0, 1): rgb[(ys + o) % n, xs] = c; H[(ys + o) % n, xs] += 1.1
    finish(out, "SiltDark", 1.0, rgb, blur(H, .6), .50 + .16 * mid + .10 * lo, ao_k=.7)

def tex_shorerock(out, n=2048):
    """Layered coastal rock: strata along U, dark wet algae film, barnacle colonies."""
    lo, mid, hi, fine = fbm(n, 3, 3, 5, 181), fbm(n, 12, 12, 6, 182, .58), fbm(n, 46, 46, 5, 183, .6), fbm(n, 230, 230, 2, 184); wx, wy = mid * .012, lo * .045 + mid * .012
    st = warp(fbm(n, 2, 22, 5, 185, .62), wx, wy); st2 = warp(fbm(n, 3, 70, 3, 186), wx, wy); seam = sstep(.955, .998, 1 - np.abs(warp(fbm(n, 2, 14, 3, 187), wx, wy))); cr = sstep(.978, .998, 1 - np.abs(warp(fbm(n, 5, 4, 6, 188, .55), mid * .03, hi * .01))) * sstep(-.1, .3, fbm(n, 4, 4, 3, 189))
    H = lo * 3 + st * 4 + st2 * 1.2 + mid * 4 + hi * 2.4 + fine * .4 - seam * 1.6 - cr * 3.; t = np.clip(.5 + .42 * st + .22 * st2 + .28 * lo + .22 * mid + .14 * hi, 0, 1)
    rgb = ramp(t, [(0, (.225, .205, .175)), (.35, (.355, .325, .275)), (.65, (.475, .435, .365)), (1, (.60, .555, .47))]) * (1 + fine * .12)[..., None]; rgb = mix(rgb, col(.46, .33, .21), sstep(.1, .55, warp(fbm(n, 3, 9, 4, 190), wx, wy)) * .35); rgb = mix(rgb, col(.10, .09, .075), np.clip(seam * .30 + cr * .5 + sstep(0, -.6, hi + mid * .5) * .4, 0, 1)); g_ = rgb @ np.array([.30, .59, .11]); rgb = mix(rgb, np.stack([g_ * .99, g_ * 1.0, g_ * .99], -1), np.full(g_.shape, .55))
    alg = sstep(.02, .45, fbm(n, 5, 5, 6, 191, .6)); rgb = mix(rgb, col(.155, .165, .085), alg * .5)
    F1, _, I = worley(n, 130, 192); col_m = sstep(.16, .34, fbm(n, 5, 5, 5, 193)); bar = sstep(.46, .22, F1) * (I > .35) * col_m; hole = sstep(.16, .06, F1) * (I > .35) * col_m; H += bar * 2.2 - hole * 1.8; rgb = mix(rgb, col(.62, .60, .55) * 1., bar * .72); rgb = mix(rgb, col(.14, .125, .11), hole * .9)
    finish(out, "ShoreRock", 2.0, rgb, H, .66 + .12 * mid - .14 * alg + .1 * bar)

def tex_reed(out, n=512):
    """U = along the blade (0.5 m), V = across. Parallel veins, dry streaks."""
    g, g2, lo = fbm(n, 2, 60, 3, 201, .6), fbm(n, 3, 200, 2, 202), fbm(n, 3, 5, 4, 203); rgb = ramp(np.clip(.5 + .40 * g + .22 * g2 + .30 * lo, 0, 1), [(0, (.155, .19, .075)), (.45, (.27, .32, .13)), (.8, (.42, .44, .20)), (1, (.55, .51, .28))]); rgb = mix(rgb, col(.52, .43, .26), sstep(.12, .5, fbm(n, 4, 9, 4, 204)) * .55)
    finish(out, "ReedBlade", .5, rgb, g * .35 + g2 * .2, .58 + .1 * lo, ao_px=(2, 5))

def ripple_height(n, seed=211):
    """Tileable wind/flow ripple height, unitless about -1..1: sum of directional periodic waves, warped by noise."""
    r = np.random.default_rng(seed); y, x = np.meshgrid(np.arange(n) / n, np.arange(n) / n, indexing="ij"); wx, wy = fbm(n, 3, 3, 3, seed + 1) * .035, fbm(n, 3, 3, 3, seed + 2) * .035; H = 0
    for k in range(26):
        f = r.uniform(4, 34); th = r.normal(0, .75); kx, ky = int(round(f * math.cos(th))), int(round(f * math.sin(th)));
        if kx == ky == 0: continue
        p = 2 * np.pi * (kx * (x + wx) + ky * (y + wy)) + r.uniform(0, 6.28); H = H + (np.exp(np.sin(p) - 1) - .45) * 7. / math.hypot(kx, ky) ** 1.05
    H = H + fbm(n, 30, 30, 3, seed + 3) * .25; return (H / np.abs(H).max()).astype(np.float32)

def tex_waterripple(out, n=1024):
    """Normal only (DirectX), 1 m tile. ORM/BC do not exist for water: colour, roughness and opacity are shader parameters."""
    write_png(f"{out}/T_BM_WaterRipple_N.png", q8(dx_normal(ripple_height(n) * 9., 1000 / n) * .5 + .5))
    write_png(f"{out}/T_BM_WaterFoam_M.png", q8(np.repeat(foam_field(n, 13, 221)[..., None], 3, -1)))

def equalise(h): q = np.linspace(0, 1, 513); return np.interp(h, np.quantile(h[::3, ::3], q) + q * 1e-6, q).astype(np.float32)
def cover(M, c, soft=.22): return sstep(1 - c, 1 - c + soft, M) * (c > .004)
def foam_field(n, f, sd):
    """Foam 'height' 0..1 with a flat histogram: thresholding at 1 - coverage gives torn strands of uneven width first, then clots with bubbles, then full cover."""
    lo, md, m2, m3, hi = fbm(n, 3, 3, 3, sd), fbm(n, 9, 9, 4, sd + 1), fbm(n, 8, 8, 4, sd + 2), fbm(n, 11, 11, 3, sd + 3), fbm(n, 44, 44, 4, sd + 4); wx, wy = md * .055 + hi * .010, m2 * .055 + lo * .04 + warp(hi, 0 * hi + .31, 0 * hi + .17) * .010; h = 0
    for k, (g, wt, wd) in enumerate(((f, .75, .30), (int(f * 2.4), .42, .34))):
        F1, F2, I = worley(n, g, sd + 5 + k); e = warp(F2 - F1, wx, wy); w = .035 + wd * np.clip(.35 + 1.5 * (m3 if k else m2), 0, 1) ** 1.6; h = h + wt * np.exp(-(e / w) ** 1.3) * sstep(-.22, .30, (md if k else m3) + .5 * hi) + .20 * wt * warp(I, wx, wy)
    F1, _, I = worley(n, f * 7, sd + 9); G1, _, J = worley(n, f * 15, sd + 10); bub = np.maximum(sstep(.60, .30, F1) * (I > .45), .8 * sstep(.62, .3, G1) * (J > .3)); return equalise(h + .42 * bub * sstep(-.05, .40, m2 + .5 * h - .15) + .62 * warp(lo, m2 * .22 + md * .06, m3 * .22 + hi * .02) + .16 * hi)

def tex_foamedge(out, w=2048, h=512):
    """Swash edge decal, 4.0 x 1.2 m, tileable in U only. V=0 is the seaward side, V=1 the landward lace. RGBA base colour."""
    n = 2048; lo, mid, fine = fbm(n, 3, 3, 4, 231), fbm(n, 12, 12, 5, 232), fbm(n, 200, 200, 2, 233); acc = foam_field(n, 24, 234)
    a4 = lambda a: a[: n // 2].reshape(h, 2, n).mean(1)                    # half of a square tile squeezed to 4:1: stays tileable in U
    acc, m, f, l = a4(acc), a4(mid), a4(fine), a4(lo); v = 1 - (np.arange(h) + .5)[:, None] / h; u = np.arange(w)[None] / w
    edge = .80 + .075 * np.sin(2 * np.pi * (2 * u + .1)) + .05 * np.sin(2 * np.pi * (5 * u + .4)) + .03 * np.sin(2 * np.pi * (11 * u + .7)) + fbm(n, 6, 6, 3, 237)[7][None] * .05
    d = edge - v; dd = np.maximum(d, 0); big = np.clip(.5 + 1.5 * fbm(n, 5, 5, 3, 238)[11][None] + .9 * l, 0, 1); e2 = d - .36 - .05 * np.sin(2 * np.pi * (3 * u + .2)); c = np.clip(sstep(-.035, .0, d) * (1.05 * np.exp(-dd / (.035 + .05 * big)) + .62 * big * np.exp(-dd / .22) + .45 * (1 - big) * np.exp(-(e2 / .07) ** 2)), 0, 1)
    a = cover(acc, c, .30) * (.60 + .40 * acc) * sstep(0, .08, v) * sstep(1., .97, v)
    rgb = ramp(np.clip(.55 + .5 * a + .2 * f + .1 * l, 0, 1), [(0, (.60, .60, .565)), (1, (.875, .87, .84))]); H = (a * 5 + acc * a * 3 + f * .4 * a).astype(np.float32); px = 4000 / w
    dxn = dx_normal(H, px); write_png_any(f"{out}/T_BM_FoamEdge_BC.png", np.concatenate([q8(rgb), q8(a)[..., None]], -1)); write_png(f"{out}/T_BM_FoamEdge_N.png", q8(dxn * .5 + .5)); write_png(f"{out}/T_BM_FoamEdge_ORM.png", q8(np.stack([np.ones_like(a), .55 - .25 * a, 0 * a], -1)))

def tex_edgemask(out, n=1024):
    """Harbour edge mask for the 8 x 8 m edge tile: R = depth (1 deep), G = foam along the wall, B = flow/chop strength. Tiles in U; V=1 is the wall side."""
    v = 1 - (np.arange(n) + .5)[:, None] / n; m, l = fbm(n, 8, 8, 5, 241), fbm(n, 3, 3, 4, 242); lace = foam_field(n, 60, 243); d = (1 - v) * 8 + m * .35 + l * .3
    g = cover(lace, np.clip(np.exp(-np.maximum(d, 0) / .20) * .95 + np.exp(-((d - .75) / .30) ** 2) * (.18 + .5 * l) + np.exp(-np.maximum(d, 0) / 1.3) * .16, 0, 1)); write_png(f"{out}/T_BM_HarborEdgeMask_M.png", q8(np.stack([sstep(0, 3.2, d), g, np.clip(.55 + .3 * m + .25 * sstep(0, 3, d), 0, 1)], -1)))

register_material(RPEB, 2., tex_riverpebbles); register_material(RSTONE, 1., tex_riverstone); register_material(SAND, 2., tex_wetsand); register_material(SILT, 1., tex_silt); register_material(SHORE, 2., tex_shorerock); register_material(REED, .5, tex_reed)
WFALL, WPUD = "M_BM_WaterfallSheet", "M_BM_PuddleFilm"; register_material(WFALL, 2., None, kind="water", color=(.3, .33, .33)); register_material(WPUD, 1., None, kind="water", color=(.02, .03, .03)); WATERS = (WSURF, WFALL, WPUD)
register_material(FOAM, 4., tex_foamedge, kind="masked"); register_material(WSURF, 1., None, kind="water", color=(.02, .035, .035))

def tex_streaks(out, n=1024):
    """Falling-water mask, linear, tileable, 2 m tile. U runs down the fall: long torn threads, denser clots, clear gaps."""
    wx = fbm(n, 2, 5, 3, 231) * .02; w = lambda a: warp(a, 0 * wx, wx); m = equalise(.62 * w(fbm(n, 2, 13, 4, 236, .6)) + .50 * w(fbm(n, 2, 46, 4, 232, .55)) + .16 * w(fbm(n, 5, 120, 3, 233, .6)) + .26 * fbm(n, 7, 20, 4, 234, .6)); write_png_any(f"{out}/T_BM_WaterfallStreaks_M.png", np.repeat(q8(m)[..., None], 3, -1))

def ensure_water_maps(out, force=False):
    for f, fn in (("T_BM_WaterRipple_N.png", tex_waterripple), ("T_BM_HarborEdgeMask_M.png", tex_edgemask), ("T_BM_WaterfallStreaks_M.png", tex_streaks)):
        if force or not os.path.exists(f"{out}/{f}"): fn(out)

# =====================================================================================
# HELPERS
# =====================================================================================
CAT = "Water, shore and wet ground"
WLOD = "Not Nanite (translucent / Single Layer Water). Leave as is or let Unreal build LOD1 at 50 %; cull with the bed."

def addm(b, v, f, u, c, mats, mi):
    """Like Buf.add but with one material index per face over a shared (welded) vertex set."""
    for m in mats:
        if m not in b.mats: b.mats.append(m)
    v = np.asarray(v, float); rm = np.array([b.mats.index(m) for m in mats]); f = np.asarray(f, np.int64)
    if f.shape[1] == 3: f = np.c_[f, np.full(len(f), -1)]; u = np.concatenate([u, u[:, :1] * 0], 1)
    b.V.append(v); b.F.append(np.where(f >= 0, f + b.n, -1)); b.U.append(np.asarray(u, float)); b.C.append(np.clip(np.broadcast_to(np.asarray(c, float), (len(v), 4)).copy(), 0, 1)); b.M.append(rm[mi]); b.n += len(v); return b

def box_uv(V, F):
    """Per-face box projection in metres (quads)."""
    q = V[F]; n = np.cross(q[:, 2] - q[:, 0], q[:, 3] - q[:, 1]); k = np.abs(n * (1, 1, .8)).argmax(1); sg = np.sign(n[np.arange(len(F)), k]); sg[sg == 0] = 1; a = np.array([1, 0, 0])[k]; c = np.array([2, 2, 1])[k]; i = np.arange(len(F))[:, None]; j = np.arange(4)[None]
    s = np.where(k == 1, -sg, sg); return np.stack([q[i, j, a[:, None]] * s[:, None], q[i, j, c[:, None]]], -1) + (k * .37)[:, None, None]

def pfield(b, X, Y, Z, C, mats, mi=None, uv="plan", UV=None, keep=None, wrap=False):
    """Parametric grid (first axis along flow, second axis to its left => outward/up normals). mi = per-face material index array (nx-1, ny-1)."""
    nx, ny = X.shape; V = np.stack([X, Y, Z], -1).reshape(-1, 3); I = np.arange(nx * ny).reshape(nx, ny); I = np.concatenate([I, I[:1]]) if wrap else I
    F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); m = np.zeros(len(F), int) if mi is None else np.asarray(mi, int).reshape(-1)
    if keep is not None: k = keep.reshape(-1)[F].any(1); F, m = F[k], m[k]
    T = np.array([TILE_M[k] for k in mats])[m]; U = (box_uv(V, F) if uv == "box" else (V[:, :2] if UV is None else np.asarray(UV, float).reshape(-1, 2))[F]) / T[:, None, None]
    used, inv = np.unique(F, return_inverse=True); return addm(b, V[used], inv.reshape(F.shape), U, np.asarray(C, float).reshape(-1, 4)[used], mats, m)

fmid = lambda A: (A[:-1, :-1] + A[1:, :-1] + A[1:, 1:] + A[:-1, 1:]) / 4
def n2(x, y, f, seed, octs=3): x, y = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float)); return fbm3(np.stack([x.ravel() * f, y.ravel() * f, np.full(x.size, .41)], 1), seed, octs).reshape(x.shape)
def pn(x, y, L, f, seed, octs=3, z=.41):
    """Noise periodic over L in x (cells rounded to an integer) and free in y. Its value at x = 0 does not depend on L, so different modules agree at a shared seam."""
    x, y, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float), np.asarray(z, float)); k = max(1, int(round(f * L))); return fbm3(np.stack([x.ravel() * k / L, y.ravel() * f, z.ravel()], 1), seed, octs, wrap=(k, None, None)).reshape(x.shape)
def win(x, L, e=.6): return sstep(0, e, x) * sstep(0, e, L - x)
def vcol(X, wet=0., moss=0., grime=.4, a=.5): return np.stack([np.broadcast_to(np.asarray(k, float), X.shape) for k in (wet, moss, grime, a)], -1)

def rock(b, x, y, gz, r, seed, mat=None, heading=0., flat=(.45, .72), sink=.30, sub=None, facet=0., amp=.11, moss=0., wet=0., elong=(.62, .95), whole=False):
    """River stone resting in the bed: gz = bed height under it; `sink` = buried share of its height. Piece-local noise only.
    whole=True keeps the buried underside, so a stone cut by a module border has a closed outline that can be capped."""
    g = np.random.default_rng(key_seed(seed, "rk")); mat = mat or (RSTONE, RSTONE, RSTONE, RSTONE, BASALT, LIME)[int(g.integers(6))]; rz = r * g.uniform(*flat); fb = -(1 - 2 * sink) - .45
    blob(b, (x, y, gz + rz * (1 - 2 * sink)), (r, r * g.uniform(*elong), rz), mat, seed, (3 if r > .055 else 2) if sub is None else sub, amp=amp, freq=1.1, R=rot("z", heading), flat_bottom=fb if fb > -.95 and not whole else None, facet=facet, moss=moss, wet=wet, grime=.55)
    return x, y, gz + 2 * rz * (1 - sink), r

def scatter(b, n, seed, area, zfn, rmin, rmax, accept=None, power=2., mp=None, periodic=None, cut_closed=False, **k):
    """Seeded stone scatter on zfn. area=(x0,x1,y0,y1); mp maps (s,y)->(x,y,heading); periodic=(Lx,Ly|None) adds wrapped copies across the seams.
    cut_closed keeps the undersides of stones near a border (use with capped clips).
    Returns rows (x, y, top, r, s, lateral)."""
    g = np.random.default_rng(key_seed(seed, "sc")); out = []; tries = 0; i = 0
    while i < n and tries < n * 12:
        tries += 1; x, y, a = g.uniform(area[0], area[1]), g.uniform(area[2], area[3]), g.random(); r = rmin + (rmax - rmin) * g.random() ** power
        if accept is not None and a > float(accept(x, y)): continue
        i += 1; sd = key_seed(seed, i); gz = float(np.ravel(zfn(np.array([x]), np.array([y])))[0]); cp = [(0, 0)]
        if periodic:
            Lx, Ly = periodic; ox = [0] + ([Lx] if x - area[0] < r * 1.3 else []) + ([-Lx] if area[1] - x < r * 1.3 else []); oy = [0] + (([Ly] if y - area[2] < r * 1.3 else []) + ([-Ly] if area[3] - y < r * 1.3 else []) if Ly else []); cp = [(p, q) for p in ox for q in oy]
        for ox, oy in cp:
            px, py, h = (x + ox, y + oy, 0.) if mp is None else mp(x + ox, y + oy); out.append((*rock(b, px, py, gz, r, sd, heading=h, whole=cut_closed and len(cp) > 1, **k), x + ox, y + oy))
    return out

def wetline(b, wl, up=.12, moss=0., L=4., x0=0., smap=None, seed=5, mask=None):
    """Damp and algae band around a waterline: everything below wl is wet, fading out `up` metres above it. Noise is periodic along the module."""
    def fn(V, C):
        s, lat = (V[:, 0] - x0, V[:, 1]) if smap is None else smap(V); nz = pn(s, lat, L, 5, seed, 1, V[:, 2] * 5) * .04 if L else noise3(V * 5, seed) * .04; w = sstep(wl + up, wl + .01, V[:, 2] + nz); C0, C = C, C.copy(); C[:, 0] = np.maximum(C[:, 0], w)
        C[:, 1] = np.clip(C[:, 1] + moss * np.exp(-((V[:, 2] + nz - wl - .02) / .07) ** 2), 0, 1); return C if mask is None else C0 + (C - C0) * mask(V)[:, None]
    return b.paint(fn)

def water(b, X, Y, Z, bed, UV, speed=.3, foam=0., full=.45, keep_all=False, wrap=False, over=.035):
    """Water sheet. Vertex colour: R = depth / `full` m (0..1), G = foam or edge mask, B = flow speed (0..1), A = constant .5.
    Quads more than `over` metres of bank past the shoreline are dropped, so the sheet ends just inside the bank."""
    d = Z - bed; edge = sstep(.045, .0, d); C = np.stack([np.clip(d / full, 0, 1), np.clip(edge * .42 + foam, 0, 1), np.clip(np.broadcast_to(np.asarray(speed, float), X.shape), 0, 1), np.full(X.shape, .5)], -1)
    return pfield(b, X, Y, Z, C, [WSURF], UV=UV, keep=None if keep_all else d > -over, wrap=wrap)

def rings(X, Y, obs, wl, flow=(1., 0.)):
    """Broken foam at stones that pierce the surface: a short upstream pillow and a ragged trailing wake. obs rows start with (x, y, top, r)."""
    f = np.zeros(X.shape); nz = n2(X, Y, 7., 1409, 2)
    for x, y, top, r, *_ in obs:
        if top < wl + .01: continue
        r = r * np.clip((top - wl) / .10, .45, 1.); dx, dy = X - x, Y - y; a, c = dx * flow[0] + dy * flow[1], -dx * flow[1] + dy * flow[0]; e = np.hypot(np.where(a > 0, a / 3.2, a), c) / r
        f = np.maximum(f, np.clip(np.exp(-((e - 1.) / np.where(a > 0, .34, .20)) ** 2) * (.55 + 1.5 * nz) * np.where(a > 0, .8 * np.exp(-a / (4.5 * r)), .6), 0, 1))
    return f

def yz_hulls(polys, stations):
    """Convex (y,z) profiles swept between stations [(x, y, heading)] -> one hull per profile and span."""
    return [[(x - math.sin(a) * y, yy + math.cos(a) * y, z) for x, yy, a in (p0, p1) for y, z in p] for p0, p1 in zip(stations[:-1], stations[1:]) for p in polys]

def stone_box(b, x0, x1, y0, y1, z0, z1, seed, mat=LIME, gap=.008, **k):
    k = dict(dict(r=.018, step=.06, amp=.006, chips=.014, grime=.6), **k); return block(b, (x1 - x0 - gap, y1 - y0 - gap, z1 - z0), ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), np.eye(3), mat, seed, **k)

def moss_tufts(b, n, seed, area, zfn, rmin=.035, rmax=.10, accept=None, mp=None):
    g = np.random.default_rng(key_seed(seed, "mt"))
    for i in range(n):
        x, y = g.uniform(area[0], area[1]), g.uniform(area[2], area[3]); r = g.uniform(rmin, rmax); a = g.random()
        if accept is not None and a > accept(x, y): continue
        z = float(np.ravel(zfn(np.array([x]), np.array([y])))[0]); px, py = (x, y) if mp is None else mp(x, y)[:2]
        blob(b, (px, py, z - r * .06), (r, r * g.uniform(.6, 1), r * g.uniform(.22, .4)), MOSS, key_seed(seed, "m", i), 3, amp=.32, freq=2.2, flat_bottom=-.15, moss=.3, grime=.3)

# =====================================================================================
# STREAM FAMILY: 0141, 0142, 0154 and the 0158 inlet share this cross-section and these seam stones
# =====================================================================================
S_WL, S_YS = -.18, np.linspace(-1.5, 1.5, 61)
def stream_end(y):
    """Bed height on the seam: 3.0 m wide, 0.44 m deep, banks reach z = 0 at y = +-1.46."""
    y = np.asarray(y, float); bank = sstep(.50, 1.46, np.abs(y)); return -.44 * (1 - bank) + .022 * n2(0 * y, y, 2.6, 1410, 2) * (1 - bank)
_SEAM = [(.01, -.93, .115), (-.03, -.42, .085), (.02, .12, .10), (-.01, .55, .07), (.03, 1.02, .125), (0., -1.22, .06), (-.02, .80, .05), (.01, -.12, .045), (-.02, -.68, .05), (.015, .33, .04)]
def seam_stones(b, ends=(0., 4.), mp=None):
    """The same stones straddle the ends of every family member; each is cut on the seam plane, so halves meet exactly."""
    for e in ends:
        for i, (dx, y, r) in enumerate(_SEAM):
            x, yy, h = (e, y, 0.) if mp is None else mp(e, y); rock(b, x + math.cos(h) * dx, yy + math.sin(h) * dx, float(stream_end(y)), r, key_seed("seam", i), heading=h)
STREAM_PROFILE = [[(-1.5, -.6), (-1.5, 0), (-1.42, 0), (-.6, -.43), (-.6, -.6)], [(-.62, -.6), (-.62, -.43), (.62, -.43), (.62, -.6)], [(1.5, -.6), (1.5, 0), (1.42, 0), (.6, -.43), (.6, -.6)]]
def bank_mi(S, Y, Z, L, lo=-.13): return np.where(fmid(Z) > lo + .07 * fmid(pn(S, Y, L, 3.2, 1414, 2)), 1, 0)
def bank_col(S, Y, Z, L): return vcol(S, 0., np.clip(.38 + 1.0 * pn(S, Y, L, 1.75, 1413), 0, 1) * sstep(-.24, -.06, Z), np.clip(.35 + .4 * pn(S, Y, L, 4., 1417), 0, 1), .5 + .4 * pn(S, Y, L, .75, 1418, 1))
def stream_conns(p1, d1, wl=S_WL): return [("upstream", (0, 0, 0), (-1, 0, 0)), ("downstream", p1, d1), ("water_level", (0, 0, wl), (1, 0, 0))]

def straight_z(X, Y): return stream_end(Y) + win(X, 4.) * (1 - sstep(1.0, 1.5, np.abs(Y))) * (.075 * n2(X, Y, .9, 1411) + .035 * n2(X, Y, 2.6, 1412, 2) - .05 * np.exp(-((Y - .35 * np.sin(X * 1.5)) / .32) ** 2))
def stream_bed(seed):
    b = Buf(); X, Y = np.meshgrid(np.linspace(0, 4, 81), S_YS, indexing="ij"); Z = straight_z(X, Y); pfield(b, X, Y, Z, bank_col(X, Y, Z, 4.), [RPEB, EARTH], bank_mi(X, Y, Z, 4.)); seam_stones(b)
    a = (.25, 3.75, -1.25, 1.25); ob = scatter(b, 13, 14101, a, straight_z, .13, .24, power=1.2, accept=lambda x, y: .9 if abs(y) < 1.05 else .3, sink=.26, flat=(.55, .85), moss=.35); ob += scatter(b, 85, 14102, a, straight_z, .05, .125, accept=lambda x, y: 1. if abs(y) < 1.1 else .25)
    scatter(b, 460, 14103, (.06, 3.94, -1.35, 1.35), straight_z, .016, .045, accept=lambda x, y: .95 if abs(y) < 1.1 else .3, sub=2); moss_tufts(b, 34, 14104, (.2, 3.8, -1.45, 1.45), straight_z, accept=lambda x, y: abs(y) > 1.08)
    wetline(b, S_WL, moss=.35); stream_bed.obs = ob
    return dict(buf=b, clips=tile_clips(0, 4), hulls=yz_hulls(STREAM_PROFILE, [(0, 0, 0), (4, 0, 0)]), module=(4, 0, 0), tiles=("x",), pivot="upstream end on the channel centre line, z = 0 at bank grade; flow is +X", connections=stream_conns((4, 0, 0), (1, 0, 0)),
        water_level=S_WL, notes="Stream family section: 3.0 m wide, 0.44 m deep. Water level z = -0.18. Ends are identical on 0141, 0142, 0154 and the 0158 inlet, stones included.", view=dict(az=-150, eye=1.75), close=dict(at=(2, 0, -.3), dist=2.2, pitch=30))
def stream_water(seed):
    b = Buf(); X, Y = np.meshgrid(np.linspace(0, 4, 65), np.linspace(-1.5, 1.5, 49), indexing="ij"); w = win(X, 4.); Z = S_WL + w * (.007 * n2(X, Y, 2.2, 1415) + .004 * n2(X, Y, 6, 1416, 1)); f = rings(X, Y, stream_bed.obs, S_WL) * w
    water(b, X, Y, Z, straight_z(X, Y), np.stack([X, Y], -1), .35 + .25 * f, f); return dict(buf=b, module=(4, 0, 0), pivot="same origin as ORRA-0141_StreamBedStraight", connections=stream_conns((4, 0, 0), (1, 0, 0)), notes="Water sheet at z = -0.18. U = metres downstream.", lod=WLOD, water_level=S_WL)

# bend: centre line radius 6 m, 45 degrees, turning left (+Y)
B_R, B_A = 6., math.pi / 4; B_L = B_R * B_A
def bend_map(s, y): a = s / B_R; return (B_R - y) * math.sin(a), B_R - (B_R - y) * math.cos(a), a
def bend_xy(S, Y): a = S / B_R; return (B_R - Y) * np.sin(a), B_R - (B_R - Y) * np.cos(a)
def bend_inv(V): r = np.hypot(V[:, 0], B_R - V[:, 1]); return np.arctan2(V[:, 0], B_R - V[:, 1]) * B_R, B_R - r
def bend_z(S, Y):
    mid = np.interp(Y, [-1.5, -1.42, -1.33, -1.22, -1.0, -.6, 0, .5, .95, 1.3, 1.5], [0, -.01, -.16, -.50, -.66, -.60, -.40, -.21, -.10, -.02, 0]); w = win(S, B_L, 1.3); chan = 1 - sstep(1.1, 1.5, np.abs(Y))
    return stream_end(Y) * (1 - w) + mid * w + win(S, B_L) * chan * (.05 * n2(S, Y, 1.1, 1421) + .025 * n2(S, Y, 3., 1422, 2))
def river_bend(seed):
    b = Buf(); S, Y = np.meshgrid(np.linspace(0, B_L, 95), S_YS, indexing="ij"); Z = bend_z(S, Y); X, YY = bend_xy(S, Y); cut = win(S, B_L, 1.2) * sstep(-1.0, -1.25, Y); C = bank_col(S, Y, Z, B_L); C[..., 1] *= 1 - cut * .8
    m = np.where(fmid(cut) > .5, np.where(fmid(Z) > -.52, 1, 0), bank_mi(S, Y, Z, B_L, -.13 + .05 * fmid(win(S, B_L)))); pfield(b, X, YY, Z, C, [RPEB, EARTH], m, UV=np.stack([S * 4 / B_L, Y], -1)); seam_stones(b, (0., B_L), bend_map)
    a = (.25, B_L - .25, -1.2, 1.2); bar = lambda x, y: .95 if y > -.1 else .25
    ob = scatter(b, 9, 14201, a, bend_z, .12, .21, accept=lambda x, y: .9 if y < .5 else .25, mp=bend_map, sink=.28, moss=.3); ob += scatter(b, 105, 14202, a, bend_z, .045, .11, accept=bar, mp=bend_map); scatter(b, 720, 14203, (.06, B_L - .06, -1.1, 1.38), bend_z, .014, .042, accept=bar, mp=bend_map, sub=2)
    moss_tufts(b, 60, 14204, (.2, B_L - .2, -1.5, 1.5), bend_z, accept=lambda x, y: abs(y) > 1.32, mp=bend_map); g = np.random.default_rng(14205)
    for i in range(11):                                                  # roots left hanging out of the undercut outer bank
        s = g.uniform(1.1, B_L - 1.1); n = 14; t = np.linspace(0, 1, n); y0, dr = g.uniform(-1.44, -1.38), g.uniform(.10, .26); sy = y0 + dr * np.sin(t * 1.9) + .025 * np.sin(t * 9 + i); sz = -.035 - g.uniform(.22, .48) * t ** 1.3; so = s + g.uniform(-.22, .22) * t + .03 * np.sin(t * 7 + i); x, y = bend_xy(so, sy)
        tube(b, np.stack([x, y, sz], 1), np.linspace(g.uniform(.011, .021), .003, n), TIMBER, 6, key_seed(14206, i), amp=.004, freq=20, grime=.7)
    wetline(b, S_WL, moss=.35, L=B_L, smap=bend_inv); river_bend.obs = [(*o[4:6], *o[2:4]) for o in ob]; e = bend_map(B_L, 0)
    P = [[(-1.5, -.8), (-1.5, 0), (-1.42, 0), (-1.0, -.56), (-1.0, -.8)], [(-1.02, -.8), (-1.02, -.56), (0., -.42), (0., -.8)], [(0., -.8), (0., -.42), (1.42, 0), (1.5, 0), (1.5, -.8)]]
    return dict(buf=b, clips=[((0, 0, 0), (-1, 0, 0), False), ((e[0], e[1], 0), (math.cos(B_A), math.sin(B_A), 0), False)], hulls=yz_hulls(P, [bend_map(s, 0) for s in np.linspace(0, B_L, 6)]), pivot="upstream end on the centre line, z = 0 at bank grade; flow enters along +X and leaves turned 45 degrees left (+Y)",
        connections=stream_conns((round(e[0], 4), round(e[1], 4), 0), (.7071, .7071, 0)), water_level=S_WL, notes="Centre-line radius 6.0 m, 45 degrees: exit at (4.2426, 1.7574), two bends turn 90 degrees on a 6 x 6 m footprint. Cut bank with roots outside, gravel point bar inside. For a right-hand turn rotate 180 degrees and reverse the flow direction in the water material.",
        outline=np.array([bend_map(s, -1.5)[:2] for s in np.linspace(0, B_L, 16)] + [bend_map(s, 1.5)[:2] for s in np.linspace(B_L, 0, 16)]), view=dict(az=75, eye=1.75, fig=(3.9, -.9), cube=(.3, -2.3)), close=dict(at=(2.6, -.3, -.3), dist=2.4, pitch=30, az=60))
def bend_water(seed):
    b = Buf(); S, Y = np.meshgrid(np.linspace(0, B_L, 77), np.linspace(-1.5, 1.5, 49), indexing="ij"); w = win(S, B_L); X, YY = bend_xy(S, Y); Z = S_WL + w * (.007 * n2(S, Y, 2.2, 1425) + .004 * n2(S, Y, 6, 1426, 1)); f = rings(S, Y, river_bend.obs, S_WL) * w; f = np.maximum(f, .35 * w * np.exp(-((Y + 1.05) / .10) ** 2) * sstep(-.1, .3, n2(S, Y, 3, 1427)))
    water(b, X, YY, Z, bend_z(S, Y), np.stack([S * 5 / B_L, Y], -1), .35 + .30 * sstep(0, -1.1, Y) * w - .2 * sstep(.2, .9, Y) * w, f); return dict(buf=b, pivot="same origin as ORRA-0142_RiverBend45", connections=stream_conns((4.2426, 1.7574, 0), (.7071, .7071, 0)), notes="Water sheet at z = -0.18, faster on the outside of the bend (B channel). U is stretched 6 % so it ends on a whole metre.", lod=WLOD, water_level=S_WL)

# ford: stepping stones across the same section
def ford_z(X, Y): return stream_end(Y) + win(X, 4.) * (1 - sstep(1.0, 1.5, np.abs(Y))) * (.05 * n2(X, Y, .9, 1541) + .03 * n2(X, Y, 2.6, 1542, 2) + .10 * np.exp(-((X - 2.) / .75) ** 2) - .06 * np.exp(-((X - 3.1) / .4) ** 2))
FORD = [(1.93, -1.10, .285, -.045), (2.09, -.42, .315, -.095), (1.90, .27, .29, -.075), (2.07, .98, .33, -.04)]       # x, y, radius, top z
def ford(seed):
    b = Buf(); X, Y = np.meshgrid(np.linspace(0, 4, 81), S_YS, indexing="ij"); Z = ford_z(X, Y); pfield(b, X, Y, Z, bank_col(X, Y, Z, 4.), [RPEB, EARTH], bank_mi(X, Y, Z, 4.)); seam_stones(b); ob = []; hull = yz_hulls(STREAM_PROFILE, [(0, 0, 0), (4, 0, 0)])
    for i, (x, y, r, top) in enumerate(FORD):
        g = np.random.default_rng(key_seed(1545, i)); a = np.linspace(0, 2 * np.pi, 8, endpoint=False) + g.uniform(-.26, .26, 8); rr = r * g.uniform(.92, 1.06, 8); p = np.stack([x + rr * np.cos(a) * 1.18, y + rr * np.sin(a)], 1)
        stone(b, p, GROUND, top, .46, (LIME, RSTONE, LIME, BASALT)[i], key_seed(1546, i), .028, rr=.045, dome=.010, amp=.009, freq=7, corner=.05, chips=.018, tilt=.02, wob=.08, moss=.25); ob.append((x, y, top, r * 1.1)); hull.append([(x + (px - x) * .96, y + (py - y) * .96, z) for px, py in p for z in (-.5, top)])
    a = (.3, 3.7, -1.2, 1.2); free = lambda x, y: 0. if any(math.hypot(x - q[0], y - q[1]) < q[2] * 1.22 for q in FORD) else 1.
    ob += scatter(b, 11, 15401, (1.0, 3.2, -1.1, 1.1), ford_z, .13, .22, accept=lambda x, y: free(x, y) * (1. if x > 2.45 or x < 1.5 else .0), sink=.3, moss=.35, power=1.2); ob += scatter(b, 90, 15402, a, ford_z, .05, .12, accept=lambda x, y: free(x, y) * (1. if abs(y) < 1.1 else .3)); scatter(b, 430, 15403, (.06, 3.94, -1.35, 1.35), ford_z, .016, .045, accept=lambda x, y: free(x, y) * (.95 if abs(y) < 1.1 else .3), sub=2)
    moss_tufts(b, 40, 15404, (.2, 3.8, -1.45, 1.45), ford_z, accept=lambda x, y: abs(y) > 1.12 and abs(x - 2) > .5); wetline(b, S_WL, moss=.35); ford.obs = ob
    return dict(buf=b, clips=tile_clips(0, 4), hulls=hull, module=(4, 0, 0), tiles=("x",), pivot="upstream end on the channel centre line, z = 0 at bank grade; flow is +X, walk along Y at x = 2", connections=stream_conns((4, 0, 0), (1, 0, 0)) + [("walk_south", (2, -1.5, 0), (0, -1, 0)), ("walk_north", (2, 1.5, 0), (0, 1, 0))], water_level=S_WL,
        notes="Four stepping stones, tops 0.04-0.10 m below bank grade and 0.08-0.14 m above the water. Same end section as 0141/0142.", view=dict(az=-160, eye=1.75), close=dict(at=(2, 0, -.15), dist=2.1, pitch=28, az=-150))
def ford_water(seed):
    b = Buf(); X, Y = np.meshgrid(np.linspace(0, 4, 81), np.linspace(-1.5, 1.5, 61), indexing="ij"); w = win(X, 4.); rif = np.exp(-((X - 2.55) / .45) ** 2); Z = S_WL + w * (.007 * n2(X, Y, 2.2, 1547) + (.004 + .010 * rif) * n2(X, Y, 6, 1548, 1)); f = np.maximum(rings(X, Y, ford.obs, S_WL), .5 * rif * sstep(-.05, .35, n2(X, Y, 5, 1549))) * w
    water(b, X, Y, Z, ford_z(X, Y), np.stack([X, Y], -1), .35 + .4 * rif * w, f); return dict(buf=b, module=(4, 0, 0), pivot="same origin as ORRA-0154_RiverFordStones", connections=stream_conns((4, 0, 0), (1, 0, 0)), notes="Water sheet at z = -0.18 with a riffle and foam collars at the stones.", lod=WLOD, water_level=S_WL)

# =====================================================================================
# 0143 ditch, 0152 runoff chute
# =====================================================================================
D_L = 4.
def pitched(b, fr, v0, v1, off, seed, pitch=.29, mats=(LIME, LIME, SHORE, BASALT), u_sign=1, **k):
    """Hand-pitched rubble on a plane: periodic over 4 m in u, clipped to v0..v1."""
    k = dict(dict(depth=.15, spacing=.036, rr=.030, dome=.016, amp=.011, freq=8, corner=.022, chips=.016, tilt=.09, wob=.10, back=False), **k)
    for poly, i in periodic_cells(4., pitch, seed, relax=1):
        p = poly + (2., off); p = clip_poly(clip_poly(p, (0, -1), -v0), (0, 1), v1)
        if p is None: continue
        r = np.random.default_rng(key_seed(seed, i)); p = inset_poly(p, r.uniform(.004, .013))
        if p is None or poly_area(p) < .006: continue
        stone(b, p, fr, r.uniform(-.014, .022), mat=mats[int(r.integers(len(mats)))], seed=key_seed(seed, i, "s"), moss=.5 if r.random() < .35 else .15, **k)
def ditch(seed):
    b = Buf(); ys = np.array([-1.0, -.97, -.93, -.86, -.72, -.55, -.38, -.24, -.19, -.08, .08, .19, .24, .38, .55, .72, .86, .93, .97, 1.0]); X, Y = np.meshgrid(np.linspace(0, 4, 61), ys, indexing="ij")
    Z = np.interp(np.abs(Y), [0, .19, .90, .95, 1.], [-.80, -.80, -.055, -.01, 0.]) + .018 * pn(X, Y, 4., 3, 1431) * sstep(1., .9, np.abs(Y)); pfield(b, X, Y, Z, bank_col(X, Y, Z * .1, 4.), [GRIT, EARTH], np.where(fmid(np.abs(Y)) > .91, 1, 0))
    SL = math.hypot(.72, .745); s, c = .745 / SL, .72 / SL
    pitched(b, frame((0, .18, -.75), (0, -s, c)), 0, SL + .05, 1.0, 14301); pitched(b, frame((4, -.18, -.75), (0, s, c)), 0, SL + .05, 1.0, 14302)
    pitched(b, (np.array([0, 0, -.755]), np.eye(3)), -.185, .185, 0., 14303, pitch=.25, dome=.010, tilt=.04)
    def rz(x, y): return np.interp(np.abs(y), [0, .19, .90, 1.], [-.74, -.74, -.02, 0.])
    for i, (x, y, r) in enumerate([(.7, .93, .11), (1.6, -.95, .13), (2.9, .92, .15), (3.4, -.92, .10), (2.1, .95, .085)]): rock(b, x, y, -.02, r, key_seed(14304, i), mat=SHORE, facet=.22, sink=.35, moss=.5)
    scatter(b, 60, 14305, (0., 4., -.17, .17), rz, .015, .04, sub=2, periodic=(4., None)); moss_tufts(b, 46, 14306, (.05, 3.95, -.97, .97), rz, .03, .085, accept=lambda x, y: .12 + .9 * (abs(y) > .8)); wetline(b, -.62, up=.16, moss=.45)
    P = [[(-1, -.95), (-1, 0), (-.92, 0), (-.18, -.74), (-.18, -.95)], [(-.2, -.95), (-.2, -.74), (.2, -.74), (.2, -.95)], [(1, -.95), (1, 0), (.92, 0), (.18, -.74), (.18, -.95)]]
    return dict(buf=b, clips=tile_clips(0, 4), hulls=yz_hulls(P, [(0, 0, 0), (4, 0, 0)]), module=(4, 0, 0), tiles=("x",), pivot="start of the run on the centre line, z = 0 at field grade; flow is +X", connections=stream_conns((4, 0, 0), (1, 0, 0), -.64), water_level=-.64,
        notes="Trapezoid ditch 2.0 m wide, 0.75 m deep, 0.36 m invert, hand-pitched rubble. Water level z = -0.64 (0.10 m deep); dry version = leave the water sheet out.", view=dict(az=-160, outline=rect_outline(0, 4, -.99, .99)), close=dict(at=(2, .3, -.45), dist=2., az=-120, pitch=38))
def ditch_water(seed):
    b = Buf(); X, Y = np.meshgrid(np.linspace(0, 4, 81), np.linspace(-.34, .34, 17), indexing="ij"); Z = -.64 + win(X, 4.) * .004 * n2(X, Y, 5, 1432); bed = np.interp(np.abs(Y), [0, .19, .90], [-.74, -.74, 0]); water(b, X, Y, Z, bed, np.stack([X, Y], -1), .45, win(X, 4.) * .4 * sstep(.05, .4, n2(X, Y, 3, 1433)), full=.45, over=.05)
    return dict(buf=b, module=(4, 0, 0), pivot="same origin as ORRA-0143_RockLinedDitch", connections=stream_conns((4, 0, 0), (1, 0, 0), -.64), notes="Trickle at z = -0.64.", lod=WLOD, water_level=-.64)

CH_S, CH_N = .2, 8                      # chute grade and step count over 4 m: 0.10 m drop every 0.5 m
def chute(seed):
    b = Buf(); g = np.random.default_rng(seed)
    for k in range(CH_N):
        x, z = k * .5, -(k * .10) - .10; w = [g.uniform(-.06, .10), None]
        for y0, y1, t in ((-.31, w[0], 0), (w[0], .31, 1)): block(b, (.60, y1 - y0 - .010, .13), (x + .28, (y0 + y1) / 2, z - .065 + g.uniform(-.006, .006)), rot("y", -.035) @ rot("z", g.uniform(-.02, .02)), LIME if g.random() < .7 else BASALT, key_seed(seed, k, t), r=.020, step=.045, amp=.007, freq=8, chips=.018, moss=.3, grime=.6)
    for sd in (-1, 1):
        x = 0.
        for i, l in enumerate(split_len(4., .34, .62, np.random.default_rng(key_seed(seed, "e", sd)))):
            m = x + l / 2; r = np.random.default_rng(key_seed(seed, sd, i)); block(b, (l - .010, .15 + r.uniform(-.015, .015), .40), (m, sd * .395, -CH_S * m - .20 + .075 + r.uniform(-.014, .016)), rot("y", math.atan(CH_S)) @ rot("x", r.uniform(-.03, .03)), LIME, key_seed(seed, "es", sd, i), r=.024, step=.05, amp=.009, freq=7, chips=.022, moss=.45, grime=.55); x += l
        X, Y = np.meshgrid(np.linspace(0, 4, 61), np.linspace(.42, .80, 9) if sd > 0 else np.linspace(-.80, -.42, 9), indexing="ij"); Z = -CH_S * X + (.80 - np.abs(Y)) / .38 * (.035 + .05 * pn(X, Y, 4., 2.2, 1521)); pfield(b, X, Y, Z, vcol(X, .1, .55 + .8 * pn(X, Y, 4., 2., 1522), .4), [EARTH])
        for i in range(9): px = g.uniform(.15, 3.85); rock(b, px, sd * g.uniform(.53, .70), -CH_S * px + .02, g.uniform(.05, .12), key_seed(seed, "r", sd, i), mat=SHORE, facet=.2, sink=.38, moss=.5)
    b.paint(lambda V, C: C + np.stack([.75 * sstep(.30, .16, np.abs(V[:, 1])), .35 * sstep(.10, .0, np.abs(np.abs(V[:, 1]) - .32)) * (V[:, 2] < -CH_S * V[:, 0] + .03), 0 * V[:, 0], 0 * V[:, 0]], 1))
    H = [[(x, y, z) for x, d in ((0, 0), (4, -.8)) for y in (-.31, .31) for z in (d - .05 - .25, d - .05)]] + [[(x, sd * y, z) for x, d in ((0, 0), (4, -.8)) for y in (.32, .47) for z in (d - .3, d + .07)] for sd in (-1, 1)]
    return dict(buf=b, clips=tile_clips(0, 4), hulls=H, module=(4, 0, -.8), pivot="top of the run on the centre line, z = 0 at grade; water runs down +X", connections=stream_conns((4, 0, -.8), (1, 0, 0), -.09), water_level=-.09,
        notes="Slope chute: 4 m run, 0.80 m drop (1:5), eight 0.10 m steps to slow the water, 0.62 m clear width, 1.6 m overall. Next module starts at (4, 0, -0.8). Water film about 15 mm over each tread; the notes value is the level at the inlet.", ring_z=lambda x, y: -.2 * np.clip(x, -4, 9), view=dict(az=-32, outline=rect_outline(0, 4, -.79, .79)), close=dict(at=(1.6, 0, -.35), dist=2., az=-35, pitch=35))
def chute_water(seed):
    b = Buf(); P = []
    for k in range(CH_N): x, z = k * .5, -(k * .10) - .10; P += [(x + .045, z + .012, .9), (x + .10, z + .016, .5), (x + .24, z + .019, .08), (x + .40, z + .024, .04), (x + .505, z + .030, .10), (x + .535, z + .008, .5), (x + .545, z - .055, .85)]
    P = np.array([(0., -.094, .4)] + P[:-2] + [(4., -.85 - .02, .4)]); n = len(P); ys = np.linspace(-.318, .318, 13); X, Y = np.meshgrid(P[:, 0], ys, indexing="ij"); Z = np.repeat(P[:, 1:2], 13, 1) + .004 * n2(X, Y, 9, 1523); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P[:, :2], axis=0).T))]; f = np.repeat(P[:, 2:3], 13, 1) * (.75 + .6 * n2(X, Y, 8, 1524)); C = np.stack([.10 + 0 * X, np.clip(np.maximum(f, .45 * sstep(.29, .318, np.abs(Y))), 0, 1), .8 + 0 * X, .5 + 0 * X], -1)
    pfield(b, X, Y, Z, C, [WSURF, WFALL], np.abs(np.diff(Z, axis=0)[:, 1:]) > .6 * np.diff(X, axis=0)[:, 1:], UV=np.stack([np.repeat(s[:, None], 13, 1), Y], -1)); return dict(buf=b, module=(4, 0, -.8), pivot="same origin as ORRA-0152_RunoffChute", connections=stream_conns((4, 0, -.8), (1, 0, 0), -.09), notes="Stepped film with foam at each toe (G).", lod=WLOD, water_level=-.09)

# =====================================================================================
# 0144 pond, 0145 cistern
# =====================================================================================
def arc_poly(c, r0, r1, a0, a1, n=3): t = np.linspace(a0, a1, n); return np.vstack([[c[0] + r0 * math.cos(a0), c[1] + r0 * math.sin(a0)], np.c_[c[0] + r1 * np.cos(t), c[1] + r1 * np.sin(t)], [c[0] + r0 * math.cos(a1), c[1] + r0 * math.sin(a1)]])
Q_R = .8
def quatre(th, r=Q_R): p = (np.asarray(th) + np.pi / 4) % (np.pi / 2) - np.pi / 4; return Q_R * np.cos(p) + np.sqrt(np.maximum(r * r - (Q_R * np.sin(p)) ** 2, 0))
P_WL = .22
def pond(seed):
    b = Buf(); g = np.random.default_rng(seed); t = np.linspace(-1.75, 1.75, 71); X, Y = np.meshgrid(t, t, indexing="ij"); R, T = np.hypot(X, Y), np.arctan2(Y, X); Z = -.25 + .02 * n2(X, Y, 2.5, 1441) + .05 * sstep(.35, 0, quatre(T) - R); pfield(b, X, Y, Z, vcol(X, .95, .35 + .9 * n2(X, Y, 1.5, 1442), .6), [RPEB], keep=R < quatre(T) + .10); H = [box_hull(-1.7, 1.7, -1.7, 1.7, -.4, -.25)]
    for q in range(4):
        a = q * np.pi / 2; c = (Q_R * math.cos(a), Q_R * math.sin(a))
        for z1, dp, n, sh, r0, r1 in ((.285, .19, 7, 0, .815, 1.02), (.085, .19, 6, 1, .80, 1.035), (-.115, .24, 7, 2, .805, 1.05)):
            e = np.linspace(a - np.pi / 2, a + np.pi / 2, n + 1); e[1:-1] += g.uniform(-.04, .04, n - 1)
            for k in range(n): sd = key_seed(seed, q, sh, k); stone(b, inset_poly(arc_poly(c, r0, r1, e[k], e[k + 1], 4), .003), GROUND, z1 + g.uniform(-.003, .003), dp, LIME, sd, .032, rr=.010, dome=.001, amp=.004, freq=12, corner=.008, chips=.008, wob=.012, moss=.35)
        e = np.linspace(a - np.pi / 2, a + np.pi / 2, 7)
        for k in range(6): stone(b, inset_poly(arc_poly(c, .775, 1.085, e[k], e[k + 1], 5), .0025), GROUND, .385 + g.uniform(-.002, .002), .10, LIME, key_seed(seed, "c", q, k), .028, rr=.022, dome=.004, amp=.0025, freq=11, corner=.008, chips=.009, wob=.008, moss=.12, grime=.5); H.append([(x, y, z) for x, y in arc_poly(c, .80, 1.07, e[k], e[k + 1], 2) for z in (-.35, .39)])
        d = a + np.pi / 4; cx, cy = (Q_R + .17) * (math.cos(a) - math.sin(a)), (Q_R + .17) * (math.sin(a) + math.cos(a)); block(b, (.36, .36, .74), (cx, cy, .08), rot("z", a), LIME, key_seed(seed, "p", q), r=.018, step=.05, amp=.0035, chips=.012, moss=.3); block(b, (.42, .42, .085), (cx, cy, .492), rot("z", a), LIME, key_seed(seed, "pc", q), r=.020, step=.05, amp=.002, chips=.010, moss=.15)
        zz = np.array([.53, .545, .56, .585, .62, .665, .71, .745, .765, .772]); tube(b, np.c_[np.full(10, cx), np.full(10, cy), zz], [.10, .095, .055, .075, .108, .122, .108, .075, .035, .008], LIME, 20, key_seed(seed, "f", q), amp=.002, grime=.5, caps=False, v_rep=.4); H.append(box_hull(cx - .2, cx + .2, cy - .2, cy + .2, -.35, .75))
    zz = np.array([-.27, -.16, -.15, -.05, -.02, .10, .24, .34, .40, .455, .475, .485, .478, .45]); tube(b, np.c_[0 * zz, 0 * zz, zz], [.24, .24, .19, .175, .10, .085, .080, .095, .15, .235, .25, .24, .215, .08], LIME, 32, key_seed(seed, "ped"), amp=.004, freq=9, moss=.35, grime=.6, v_rep=1.); tube(b, [(0, 0, z) for z in (.44, .50, .545, .55)], [.028, .024, .021, .015], IRON, 14, 7, grime=.7); H.append(box_hull(-.2, .2, -.2, .2, -.25, .49))
    scatter(b, 60, 14401, (-1.3, 1.3, -1.3, 1.3), lambda x, y: -.245 + 0 * x, .018, .06, accept=lambda x, y: math.hypot(x, y) < quatre(math.atan2(y, x)) - .07 and math.hypot(x, y) > .3); wetline(b, P_WL, up=.05, moss=.5, L=None)
    return dict(buf=b, hulls=H, pivot="centre of the basin, z = 0 at paving grade", connections=[("water_level", (0, 0, P_WL), (0, 0, 1))], water_level=P_WL, grid=.5, notes="Quatrefoil basin, 3.8 m overall, coping top 0.385 m, floor -0.25 m, water level +0.22 m. Four ball finials on the cusps, dry pedestal bowl in the middle.", view=dict(az=-112, ring=False, ground_z=0.), close=dict(at=(.9, -.9, .3), dist=2.1, az=-75, pitch=24))
def pond_water(seed):
    b = Buf(); T, F = np.meshgrid(-np.linspace(0, 2 * np.pi, 128, endpoint=False), np.r_[0., np.linspace(.07, .9, 15), .95, .985, 1.], indexing="ij"); R = F * (quatre(T) + .012); X, Y = R * np.cos(T), R * np.sin(T); d = np.hypot(X, Y); Z = P_WL + .0025 * np.sin(d * 34) * np.exp(-d * 1.6) * (1 - F ** 6) + .0015 * n2(X, Y, 4, 1443); bed = np.full(X.shape, -.25)
    f = np.maximum(.3 * sstep(.96, 1., F), .5 * np.exp(-((d - .10) / .03) ** 2)); water(b, X, Y, Z, bed, np.stack([X, Y], -1), .05, f, keep_all=True, wrap=True); return dict(buf=b, pivot="same origin as ORRA-0144_OrnamentalPondBasin", connections=[("water_level", (0, 0, P_WL), (0, 0, 1))], notes="Still water at z = +0.22.", lod=WLOD, water_level=P_WL)

C_WL = -.35
def cist_bed(X, Y): st = np.where((Y < -.55) & (X > .04), np.maximum(-1.6, -.2 - .2 * np.floor((2. - X) / .28)), -1.6); return st
def cistern_water(seed):
    b = Buf(); X, Y = np.meshgrid(np.linspace(-1.975, 1.975, 78), np.linspace(-1.275, 1.275, 52), indexing="ij"); d = np.hypot(X + 1.40, Y - .6); w = np.minimum(1.975 - np.abs(X), 1.275 - np.abs(Y)); Z = C_WL + .008 * np.sin(d * 17) * np.exp(-d * 1.25) * sstep(0, .2, w) + .0025 * n2(X, Y, 3, 1451) * sstep(0, .2, w); bed = cist_bed(X, Y); f = np.maximum(.3 * sstep(.07, 0., w), .9 * np.exp(-(d / .17) ** 2)); keep = bed < C_WL
    C = np.stack([np.clip((Z - bed) / 1.25, 0, 1), np.clip(f, 0, 1), .08 + .3 * np.exp(-d * 1.5), .5 + 0 * X], -1); pfield(b, X, Y, Z, C, [WSURF], UV=np.stack([X + 2, Y + 1.3], -1), keep=keep)
    h = np.linspace(0, 1, 13) ** 1.4 * (.085 - C_WL + .01); px = -1.585 + .62 * np.sqrt(2 * h / 9.81) ; r = np.interp(h, [0, .1, .44], [.030, .020, .026]); a, _ = np.meshgrid(-np.linspace(0, 2 * np.pi, 10), h, indexing="ij"); q = r * (1 + .25 * n2(np.cos(a) * 2, np.sin(a) * 2 + h * 5, 1., 1452)); fa = np.interp(h, [0, .15, .44], [.35, .75, 1.]) + 0 * a     # thin jet from the inlet pipe
    pfield(b, px + q * np.cos(a), .6 + q * np.sin(a), .085 - h + 0 * a, np.stack([.1 + 0 * a, fa, .9 + 0 * a, .5 + 0 * a], -1), [WFALL], UV=np.stack([h + 0 * a, -a * .03], -1))
    return dict(buf=b, pivot="centre of the cistern, z = 0 at paving grade; the sheet sits at z = -0.35", connections=[("water_level", (0, 0, C_WL), (0, 0, 1))], water_level=C_WL, lod=WLOD, module=(4, 2.6, 0), notes="Primary = the pool surface, 3.95 x 2.55 m, a thin jet from the inlet pipe and ripples spreading from (-1.4, 0.6), cut out over the two dry steps. R = depth over 1.25 m here. Needs the _CisternBasin companion around it.", hulls=[], view=dict(az=-125, ring_z=-.004), close=dict(at=(-1.2, .3, -.3), dist=2.3, az=-50, pitch=30))
def cistern_basin(seed):
    b = Buf(); hs = [.27, .25, .29, .24, .27, .25]; z0 = -1.63; ex = 2.
    for O, out, L, k in (((-2, 1.3, 0), (0, -1, 0), 4., 0), ((2, -1.3, 0), (0, 1, 0), 4., 1), ((-2, -1.3, 0), (1, 0, 0), 2.6, 2), ((2, 1.3, 0), (-1, 0, 0), 2.6, 3)): wall_face(b, frame(O, out), courses(L, hs, .34, .62, key_seed(145, k), 0, z0, periodic=False), depth=.16, joint=.010, rr=.012, dome=.005, amp=.004, chips=.008, spacing=.045, moss=.3, back=False); u = frame(O, out); prism(b, rect(-.2, L + .2, -1.65, -.06), (u[0] - np.array(out) * .03, u[1]), .20, GRIT, 3, grime=.8)
    wall_face(b, (np.array([-2, -1.3, -1.6]), np.eye(3)), courses(4., [.44, .42, .46, .40, .46, .42], .45, .85, 1455, periodic=False), depth=.08, joint=.012, rr=.010, dome=.002, amp=.004, chips=.008, spacing=.06, wet=1., moss=.3, back=False); prism(b, rect(-2.15, 2.15, -1.45, 1.45), (np.array([0, 0, -1.625]), np.eye(3)), .1, GRIT, 4, grime=.9)
    for i, (x0, x1, y0, y1, L) in enumerate(((-2.36, 2.36, -1.70, -1.27, 0), (-2.36, 2.36, 1.27, 1.70, 0), (-2.36, -1.97, -1.27, 1.27, 1), (1.97, 2.36, -1.27, 1.27, 1))):
        t = 0
        for j, l in enumerate(split_len(y1 - y0 if L else x1 - x0, .62, .95, np.random.default_rng(key_seed(146, i)))): a = (x0, x1, y0 + t, y0 + t + l) if L else (x0 + t, x0 + t + l, y0, y1); t += l; stone_box(b, *a, -.07, .105, key_seed(147, i, j), r=.022, step=.05, chips=.013, amp=.004, moss=.2, gap=.007)
    for i in range(7): z = -.2 * (i + 1); stone_box(b, 2. - .28 * (i + 1) - .02, 2., -1.29, -.55, z - .21, z, key_seed(148, i), r=.014, step=.055, chips=.012, amp=.004, moss=.35, grime=.7)
    block(b, (.62, .26, .20), (-1.98, .6, .11), np.eye(3), LIME, key_seed(149), r=.02, step=.04, amp=.004, chips=.012, moss=.4, wet=.5); tube(b, [(-1.72, .6, .10), (-1.64, .6, .10), (-1.58, .6, .085)], [.038, .038, .042], IRON, 14, 3, grime=.8)
    wetline(b, C_WL, up=.14, moss=.55, L=None); H = [box_hull(-2.36, 2.36, 1.28, 1.7, -1.7, .1), box_hull(-2.36, 2.36, -1.7, -1.28, -1.7, .1), box_hull(-2.36, -1.98, -1.28, 1.28, -1.7, .1), box_hull(1.98, 2.36, -1.28, 1.28, -1.7, .1), box_hull(-2, 2, -1.3, 1.3, -1.75, -1.6)] + [box_hull(2. - .28 * (i + 1), 2. - .28 * i, -1.29, -.55, -1.6, -.2 * (i + 1)) for i in range(7)]
    return dict(buf=b, hulls=H, pivot="centre of the cistern, z = 0 at paving grade", connections=[("water_level", (0, 0, C_WL), (0, 0, 1)), ("steps_top", (2, -.92, 0), (1, 0, 0))], water_level=C_WL, notes="Companion structure: 4.0 x 2.6 m clear, 1.6 m deep, coping top +0.105 m, seven 0.20 m steps, stone inlet. Cut a 4.6 x 3.3 m hole in the landscape.")

# =====================================================================================
# 0146 harbour water, 0151 puddle, 0148 foam, 0149 sand
# =====================================================================================
def harbor_h(X, Y):
    P = 2 * np.pi / 8; h = 0
    for i, (kx, ky, a, ph) in enumerate([(1, 2, .030, .3), (2, 1, .022, 1.9), (-1, 3, .016, 4.), (3, 4, .009, 2.2), (4, -2, .008, 5.1), (5, 5, .006, .8), (-6, 4, .005, 3.3), (8, 3, .0035, 1.1)]): s = np.sin(P * (kx * X + ky * Y) + ph); h = h + a * (s + .28 * (s * s * 2 - 1))
    return h
def harbor(seed, edge=True):
    b = Buf(); t = np.linspace(-4, 4, 65); X, Y = np.meshgrid(t, t, indexing="ij"); Z = harbor_h(X, Y); d = 4 - Y; k = pnoise_xy(X + 4, Y + 4, 8., 10, 1461, 3, 8.)
    f = np.clip(np.exp(-d / .22) * .95 + np.exp(-((d - .75 - .4 * k) / .3) ** 2) * .45 + np.exp(-d / 1.2) * .3, 0, 1) if edge else 0 * X; dep = sstep(0, 3.2, d + .4 * k) * .75 + .25 if edge else 0 * X + 1; pfield(b, X, Y, Z, np.stack([dep, f, .5 + .3 * k, .5 + 0 * X], -1), [WSURF], UV=np.stack([X + 4, Y + 4], -1))
    c = [("x-", (-4, 0, 0), (-1, 0, 0)), ("x+", (4, 0, 0), (1, 0, 0)), ("y-", (0, -4, 0), (0, -1, 0)), ("wall_edge" if edge else "y+", (0, 4, 0), (0, 1, 0)), ("water_level", (0, 0, 0), (0, 0, 1))]
    return dict(buf=b, module=(8, 8, 0), tiles=("x", "y"), pivot="centre of the 8 x 8 m tile, z = 0 = mean water level (place at the harbour water height)", connections=c, water_level=0., lod=WLOD, sharp=180., bed_z=-.22, stage=[("ORRA-0157_CanalEdge", (x, 4, .5)) for x in (-4, 0)] if edge else [("ORRA-0146_HarborWaterEdge", (0, 8, 0))] + [("ORRA-0157_CanalEdge", (x, 12, .5)) for x in (-4, 0)], view=dict(az=-118, ring=False, grnd=False, eye=1.7, ground_z=0., fig=(2.4, 4.7, .5) if edge else (2.4, 12.7, .5), cube=(-2.6, 4.9, .5) if edge else (-2.6, 12.9, .5)), close=dict(at=(0, 3.4, 0), dist=3., az=-100, pitch=24),
        notes=("Edge tile: put y = +4 against the quay. G holds the wall foam, R the depth tint; T_BM_HarborEdgeMask_M carries the same mask at texture resolution (sample with UV0 / 8). " if edge else "Open-water tile (alternate): same wave heights, no foam. ") + "Edge and open tiles share one periodic surface, so any mix tiles in X and Y without rotation. No collision: use a water volume. If a UE Water body or a single large plane is used for the harbour, keep only the mask setup.")
PUD = lambda T: .80 * (1 + .20 * np.sin(T + .6) + .16 * np.sin(2 * T + 2.1) + .10 * np.sin(3 * T + .4) + .06 * np.sin(5 * T + 1.7) + .035 * np.sin(8 * T + .3))
def puddle(seed):
    b = Buf(); T, F = np.meshgrid(-np.linspace(0, 2 * np.pi, 112, endpoint=False), np.r_[0., np.linspace(.03, 1, 43) ** .95], indexing="ij"); R = F * PUD(T); X, Y = R * np.cos(T) * 1.25, R * np.sin(T); e = 1 - F ** 5; Z = .001 + 0 * X; f = 0 * X
    for x, y, r0, a in ((-.32, .12, .16, .0045), (.42, -.18, .27, .0035), (.15, .30, .09, .005), (-.62, -.22, .22, .003)): d = np.hypot(X - x, Y - y); Z = Z + a * .55 * np.sin((d - r0) * 88) * np.exp(-((d - r0) / .06) ** 2) * e; f = np.maximum(f, .12 * np.exp(-((d - r0) / .03) ** 2))
    C = np.stack([sstep(1.0, .55, F) * .55, np.clip(sstep(.80, 1., F) + f * 0, 0, 1), .05 + 0 * X, .5 + 0 * X], -1); pfield(b, X, Y, Z, C, [WPUD], UV=np.stack([X + 1.5, Y + 1.5], -1), wrap=True)
    return dict(buf=b, pivot="centre of the puddle; z = 0 on the ground, the sheet floats 1 mm above it", lod=WLOD, water_level=0., sharp=180., connections=[("water_level", (0, 0, 0), (0, 0, 1))], notes="Free-form puddle, about 2.5 x 1.5 m, with four frozen raindrop rings. For this mesh G is the EDGE mask (1 at the rim): use 1 - G as opacity, not as foam. No collision. Drop it into a dip or accept a 1 mm film on flat ground.", view=dict(az=-120, ring=False, ground_z=0.), close=dict(at=(0, 0, 0), dist=1.7, az=-120, pitch=24))

SH_WL = -.30
def shore_z(Y): return -.55 * np.clip((2 - np.asarray(Y, float)) / 4, 0, 1) ** 1.25
def sand_z(X, Y):
    S = X + 2; w = sstep(2., 1.6, Y); low = sstep(.9, .1, Y); ph = (Y * 7.2 + 1.3 * pn(S, Y, 4., .8, 1491, 2) + .35 * pn(S, Y, 4., 2.2, 1492, 2)); f = ph % 1; rip = np.where(f < .64, f / .64, (1 - f) / .36); rip = rip * rip * (3 - 2 * rip); fade = sstep(-.45, .15, pn(S, Y, 4., .7, 1493, 2)); berm = .045 * np.exp(-((Y - .95 - .18 * pn(S, 0 * Y, 4., .6, 1494, 2)) / .28) ** 2)
    rill = -.028 * np.exp(-((((S - 1.35 - .22 * np.sin(Y * 2.3)) / .10)) ** 2)) * sstep(1.1, .4, Y) * sstep(-1.7, -.9, Y); return shore_z(Y) + w * (.03 * pn(S, Y, 4., .6, 1495, 3) + berm) + .017 * (rip - .5) * low * fade + rill
def wetsand(seed):
    b = Buf(); X, Y = np.meshgrid(np.linspace(-2, 2, 81), np.linspace(-2, 2, 161), indexing="ij"); Z = sand_z(X, Y); S = X + 2; sw = Y - .55 - .30 * pn(S, 0 * Y, 4., .8, 1496, 2); wet = .15 + .80 * sstep(.12, -.10, sw); C = vcol(X, wet, 0., .25 + .3 * pn(S, Y, 4., 2., 1497), .5 + .3 * pn(S, Y, 4., .5, 1498, 1)); pfield(b, X, Y, Z, C, [SAND]); zf = lambda x, y: sand_z(np.asarray(x), np.asarray(y)); wr = lambda x: .72 + .30 * float(pn(np.array([x + 2]), np.array([0.]), 4., .8, 1496, 2)[0])
    scatter(b, 150, 14901, (-2, 2, -1.9, 1.5), zf, .012, .045, accept=lambda x, y: .9 * math.exp(-((y - wr(x)) / .14) ** 2) + .05, sub=2, periodic=(4., None), wet=.4); scatter(b, 6, 14902, (-1.8, 1.8, -1.2, 1.4), zf, .07, .15, periodic=(4., None), wet=.5, mat=SHORE, facet=.12); g = np.random.default_rng(14903)
    for i in range(70):                                               # wrack line: torn weed ribbons, shell halves, a stick
        x = g.uniform(-1.9, 1.9); y = wr(x) + g.normal(0, .10); n = 9; L = g.uniform(.10, .34); a = g.uniform(-.7, .7) + (np.pi if g.random() < .5 else 0); t = np.linspace(0, 1, n); hx = x + np.cumsum(np.cos(a + .9 * np.sin(t * 5 + i))) * L / n; hy = y + np.cumsum(np.sin(a + .9 * np.sin(t * 5 + i))) * L / n; w = g.uniform(.006, .016) * np.sin(np.pi * (t * .92 + .06)) ** .6
        if abs(hx).max() > 1.97: continue
        nx, ny = -np.gradient(hy), np.gradient(hx); q = np.hypot(nx, ny); nx, ny = nx / q, ny / q; X1 = np.stack([hx - nx * w, hx, hx + nx * w], 1); Y1 = np.stack([hy - ny * w, hy, hy + ny * w], 1); Z1 = zf(X1, Y1) + .005 + .010 * np.abs(np.sin(t * 8 + i))[:, None] + np.array([0, .004, 0]); pfield(b, X1, Y1, Z1, vcol(X1, .85, 0., .95, g.random() * .4), [REED], UV=np.stack([np.repeat(t[:, None] * L, 3, 1), np.repeat([[0, w.max(), 2 * w.max()]], n, 0)], -1))
    for i in range(26): x, y = g.uniform(-1.9, 1.9), g.uniform(-1.5, 1.2); r = g.uniform(.010, .024); blob(b, (x, y, float(zf(np.array([x]), np.array([y]))[0]) + r * .12), (r, r * .8, r * .42), LIME, key_seed(14904, i), 2, amp=.05, flat_bottom=-.2, grime=.15)
    x = np.linspace(-1.2, -.15, 16); y = .80 + .10 * np.sin(x * 3.2); tube(b, np.stack([x, y, zf(x, y) + .020 + .015 * np.sin(x * 5)], 1), np.interp(np.arange(16), [0, 3, 12, 15], [.014, .026, .020, .008]), TIMBER, 9, 14905, amp=.007, freq=11, wet=.4)
    H = [[(x, y, z) for x in (-2, 2) for y in (a, c) for z in (-.9, float(shore_z(y)))] for a, c in ((-2, -.6), (-.6, .7), (.7, 2))]
    return dict(buf=b, clips=tile_clips(-2, 2), hulls=H, module=(4, 0, 0), tiles=("x",), pivot="centre of the 4 x 4 m strip, z = 0 at the landward edge (y = +2); sea on -Y", connections=[("x-", (-2, 0, 0), (-1, 0, 0)), ("x+", (2, 0, 0), (1, 0, 0)), ("land", (0, 2, 0), (0, 1, 0)), ("sea", (0, -2, -.55), (0, -1, 0)), ("water_level", (0, -.46, SH_WL), (0, 1, 0))], water_level=SH_WL,
        notes="Swash strip: dry berm and wrack line at the top, rippled wet sand below. Falls 0.55 m over 4 m; waterline at z = -0.30, y about -0.46. ORRA-0148 drops in at the same transform.", ring_z=lambda x, y: shore_z(y) - .01, view=dict(az=62), close=dict(at=(0, .4, -.2), dist=2., az=-140, pitch=28))
def shore_water(seed):
    b = Buf(); X, Y = np.meshgrid(np.linspace(-2, 2, 81), np.linspace(-2, -.1, 49), indexing="ij"); S = X + 2; d0 = SH_WL - sand_z(X, Y); Z = SH_WL + .014 * pn(S, Y, 4., 1.6, 1499, 2) * sstep(0, .10, d0); f = .55 * sstep(-.02, .3, pn(S, Y, 4., 3., 1500)) * sstep(.10, .0, d0); water(b, X, Y, Z, sand_z(X, Y), np.stack([S, Y + 2], -1), .2, f, full=.35)
    return dict(buf=b, module=(4, 0, 0), tiles=("x",), pivot="same origin as ORRA-0149_WetShoreSand", connections=[("water_level", (0, -.46, SH_WL), (0, 1, 0))], notes="Shallow sea edge at z = -0.30; replace by the harbour plane or a Water body where one reaches this far.", lod=WLOD, water_level=SH_WL)
def foam_card(seed):
    b = Buf(); X, V = np.meshgrid(np.linspace(-2, 2, 81), np.linspace(0, 1, 17), indexing="ij"); Y = -1.05 + 1.2 * V + .06 * np.sin(2 * np.pi * (X + 2) / 4 + .5); g = np.maximum(sand_z(X, Y), SH_WL + .014 * .5) + .007; g = np.maximum(g, .5 * (np.roll(g, 1, 1) + np.roll(g, -1, 1)) * (V > .06) * (V < .94) + g * ((V <= .06) | (V >= .94))); pfield(b, X, Y, g, vcol(X, 0., 0., 0., .5), [FOAM], UV=np.stack([X + 2, V * 4], -1))
    return dict(buf=b, module=(4, 0, 0), tiles=("x",), pivot="same origin as ORRA-0149_WetShoreSand (centre of its 4 x 4 m strip)", connections=[("x-", (-2, 0, 0), (-1, 0, 0)), ("x+", (2, 0, 0), (1, 0, 0)), ("water_level", (0, -.46, SH_WL), (0, 1, 0))], water_level=SH_WL, sharp=180., lod="Not Nanite: translucent card. No shadows, no collision; cull at about 40 m.",
        notes="Decal proxy: 4.0 x 1.2 m card draped 7 mm above the 0149 sand and waterline, UV 0..1 across (V = 1 landward), tileable in X. On other terrain use the same textures as a Deferred Decal (4.0 x 1.2 m) instead of this card.", stage=[("ORRA-0149_WetShoreSand", (0, 0, 0)), ("ORRA-0149_WetShoreSand_WaterSurface", (0, 0, 0))], ring_z=lambda x, y: shore_z(y) - .01, view=dict(az=62, outline=rect_outline(-2, 2, -2, 2)), close=dict(at=(0, -.45, -.3), dist=1.9, az=-140, pitch=32))

# =====================================================================================
# 0147 tidal pool, 0150 flooded path, 0153 spring, 0155 marsh, 0156 gravel bed
# =====================================================================================
TP_WL = .05
def tp_shape(T):
    c, s = np.cos(T), np.sin(T); return 1.85 * (1 + .20 * n2(c * 1.1 + 3, s * 1.1, 1., 1471, 2) + .05 * n2(c * 4, s * 4 + 9, 1., 1472, 2))
def tp_h(F, T):
    c, s = np.cos(T), np.sin(T); crest = .27 + .22 * n2(c * 1.3, s * 1.3 + 5, 1., 1473, 2) + .10 * n2(c * 5 + 7, s * 5, 1., 1474, 2); notch = np.exp(-((((T + 1.1 + np.pi) % (2 * np.pi)) - np.pi) / .16) ** 2); crest = np.maximum(.10, crest) * (1 - notch) + (TP_WL + .005) * notch
    fl = -.36 + .10 * n2(F * c * 2, F * s * 2 + 2, 1.4, 1475); up = sstep(.34, .66, F); dn = sstep(.70, 1.0, F); h = fl * (1 - up) + crest * up; h = h * (1 - dn) + (-.30) * dn; q = .085; st = np.floor(h / q + .25 * n2(c * 2, s * 2, 1., 1476)) * q; fr = (h - st) / q; return h * .45 + (st + q * sstep(.25, .75, fr)) * .55
def tidepool(seed):
    b = Buf(); T, F = np.meshgrid(-np.linspace(0, 2 * np.pi, 200, endpoint=False), np.linspace(0, 1, 74), indexing="ij"); R = F * tp_shape(T); X, Y, Z = R * np.cos(T), R * np.sin(T), tp_h(F, T); P = np.stack([X, Y, Z], -1).reshape(-1, 3); w = sstep(0, .15, F); D = fbm3(P * 3.1, 1477, 4, .55).reshape(X.shape) * .070 * w; D2 = noise3(P * 14, 1478).reshape(X.shape) * .010
    r_ = F.clip(.01); X = X + D * .8 * np.cos(T) * sstep(.6, .9, F); Y = Y + D * .8 * np.sin(T) * sstep(.6, .9, F); Z = Z + D + D2; pfield(b, X, Y, Z, vcol(X, .30, .25 + .8 * n2(X, Y, 1.4, 1479), .45 + .5 * D / .07, .5 + .3 * n2(X, Y, .9, 1480, 1)), [SHORE], uv="box", wrap=True)
    def zf(x, y): f = np.hypot(x, y); t = np.arctan2(y, x); return tp_h(f / tp_shape(t), t)
    g = np.random.default_rng(seed)
    for i in range(19):                                              # angular ledge blocks break the ring outline
        t = i / 19 * 2 * np.pi + g.uniform(-.12, .12); q = g.uniform(.66, .93); rr = q * float(tp_shape(np.array([t]))[0]); x, y = rr * math.cos(t), rr * math.sin(t); r = g.uniform(.13, .30) * (1 if abs((t + 1.1 + np.pi) % (2 * np.pi) - np.pi) > .32 else .35)
        blob(b, (x, y, float(zf(np.array([x]), np.array([y]))[0]) + r * .10), (r, r * g.uniform(.6, .9), r * g.uniform(.45, .8)), SHORE, key_seed(seed, i), 4 if r > .15 else 3, amp=.10, freq=1.6, facet=.34, wet=.3, moss=.35, flat_bottom=-.75)
    scatter(b, 95, 14701, (-1.1, 1.1, -1.1, 1.1), zf, .015, .07, accept=lambda x, y: math.hypot(x, y) < .55 * float(tp_shape(np.array([math.atan2(y, x)]))[0]), wet=1.)
    for i in range(130):                                             # limpets
        t, q = g.uniform(0, 6.283), g.uniform(.45, .80); rr = q * float(tp_shape(np.array([t]))[0]); x, y = rr * math.cos(t), rr * math.sin(t); r = g.uniform(.010, .022); blob(b, (x, y, float(zf(np.array([x]), np.array([y]))[0]) + .012), (r, r * .85, r * .75), LIME, key_seed(seed, "l", i), 2, amp=.10, flat_bottom=-.1, grime=.5, wet=.5)
    wetline(b, TP_WL, up=.13, moss=.55, L=None); H = [box_hull(-1.0, 1.0, -1.0, 1.0, -.55, -.33)]
    for k in range(12): t0, t1 = k * np.pi / 6, (k + 1) * np.pi / 6; h = float(np.clip(tp_h(np.array([.68]), np.array([(t0 + t1) / 2]))[0], .05, .6)); H.append([(q * float(tp_shape(np.array([t]))[0]) * math.cos(t), q * float(tp_shape(np.array([t]))[0]) * math.sin(t), z) for t in (t0, t1) for q, z in ((.46, -.45), (.60, h), (.78, h), (.98, -.3), (.98, -.45))])
    tidepool.obs = []; return dict(buf=b, hulls=H, pivot="centre of the pool, z = 0 at the surrounding rock-shelf grade; the skirt dips to -0.35 m", connections=[("water_level", (0, 0, TP_WL), (0, 0, 1)), ("overflow_notch", (round(1.25 * math.cos(-1.1), 3), round(1.25 * math.sin(-1.1), 3), TP_WL), (round(math.cos(-1.1), 3), round(math.sin(-1.1), 3), 0))], water_level=TP_WL,
        notes="Free-standing ring, about 4 m across, crest 0.1-0.5 m, pool floor -0.36 m, water level +0.05 m with an overflow notch. Rotate and scale freely; sink the skirt into the shelf.", view=dict(az=-95, ring=False, ground_z=-.10), close=dict(at=(.3, .5, .1), dist=2.2, az=-75, pitch=30))
def tidepool_water(seed):
    b = Buf(); T, F = np.meshgrid(-np.linspace(0, 2 * np.pi, 128, endpoint=False), np.linspace(0, .70, 40), indexing="ij"); R = F * tp_shape(T); X, Y = R * np.cos(T), R * np.sin(T); P = np.stack([X, Y, tp_h(F, T)], -1).reshape(-1, 3); bed = tp_h(F, T) + fbm3(P * 3.1, 1477, 4, .55).reshape(X.shape) * .070 * sstep(0, .15, F); Z = TP_WL + .002 * n2(X, Y, 4, 1481)
    water(b, X, Y, Z, bed, np.stack([X, Y], -1), .04, 0., over=.05, wrap=True); return dict(buf=b, pivot="same origin as ORRA-0147_TidalPoolRim", connections=[("water_level", (0, 0, TP_WL), (0, 0, 1))], notes="Still pool at z = +0.05.", lod=WLOD, water_level=TP_WL)

FP_WL = -.045
def flood_z(X, Y):
    S = X + 2; e = 1 - sstep(1.55, 1.98, np.abs(Y)); ruts = sum(-.045 * np.exp(-((Y - y0 - .07 * pn(S, 0 * Y, 4., .6, 1501, 2)) / .17) ** 2) for y0 in (-.62, .62)); dips = sum(-a * np.exp(-(((X - x) / rx) ** 2 + ((Y - y) / ry) ** 2)) for x, y, rx, ry, a in ((-.75, -.45, .75, .48, .085), (.95, .50, .62, .55, .095), (.15, -.95, .40, .28, .05))); return e * (ruts + dips * win(S, 4., .5) + .030 * pn(S, Y, 4., 1., 1502, 3) + .010 * pn(S, Y, 4., 5., 1503, 2) - .008) + .03 * np.exp(-((np.abs(Y) - 1.62) / .14) ** 2)
FP_SLABS = [(-1.45, .10, .30), (-.78, -.42, .33), (-.20, .16, .27), (.42, -.16, .31), (1.02, .42, .34), (1.58, -.05, .26)]
def flooded_path(seed):
    b = Buf(); X, Y = np.meshgrid(np.linspace(-2, 2, 101), np.linspace(-2, 2, 101), indexing="ij"); Z = flood_z(X, Y); S = X + 2; pfield(b, X, Y, Z, vcol(X, .25 + .75 * sstep(FP_WL + .03, FP_WL + .004, Z), np.clip(.3 + pn(S, Y, 4., 1.5, 1504), 0, 1) * sstep(1.1, 1.6, np.abs(Y)), np.clip(.4 + .4 * pn(S, Y, 4., 3., 1505), 0, 1), .5 + .4 * pn(S, Y, 4., .7, 1506, 1)), [EARTH]); H = [[(x, y, z) for x in (-2, 2) for y, z in ((-2, 0), (2, 0), (-2, -.3), (2, -.3), (-.6, -.03), (.6, -.03))]]; H = [box_hull(-2, 2, -2, 2, -.3, -.02)]; ob = []
    for i, (x, y, r) in enumerate(FP_SLABS):
        g = np.random.default_rng(key_seed(1507, i)); n = int(g.integers(5, 9)); a = np.linspace(0, 2 * np.pi, n, endpoint=False) + g.uniform(0, 6) + g.uniform(-.9, .9, n) / n * 2.4; rr = r * g.uniform(.72, 1.14, n); p = np.stack([x + rr * np.cos(a) * 1.15, y + rr * np.sin(a)], 1); z = float(flood_z(np.array([x]), np.array([y]))[0]) + g.uniform(.030, .055); stone(b, p, GROUND, z, .12, SHORE if i % 3 == 1 else LIME, key_seed(1508, i), .026, rr=.036, dome=.010, amp=.013, freq=6, corner=.05, chips=.024, tilt=.05, wob=.12, moss=.45, grime=.75, wet=.55, back=False); ob.append((x, y, z, r))
    zf = lambda x, y: flood_z(np.asarray(x), np.asarray(y))
    for sd in (-1, 1):                                               # loose edge stones along both verges
        g = np.random.default_rng(key_seed(1509, sd)); x = -2. + g.uniform(.05, .2)
        while x < 1.85: r = g.uniform(.07, .15); y = sd * (1.62 + g.uniform(-.07, .07)); rock(b, min(x + r, 1.84), y, float(zf(np.array([x]), np.array([y]))[0]), r, key_seed(1509, sd, round(x, 3)), mat=(SHORE, LIME)[int(g.integers(2))], facet=.2, sink=.36, moss=.6); x += 2 * r + g.uniform(.02, .32)
    scatter(b, 170, 15001, (-2, 2, -1.5, 1.5), zf, .010, .034, sub=2, periodic=(4., None), accept=lambda x, y: .25 + .75 * (abs(abs(y) - 1.25) < .3)); moss_tufts(b, 70, 15002, (-1.9, 1.9, -1.95, 1.95), zf, .03, .10, accept=lambda x, y: abs(y) > 1.4); flooded_path.obs = ob
    return dict(buf=b, clips=tile_clips(-2, 2), hulls=H, module=(4, 0, 0), tiles=("x",), pivot="centre of the 4 x 4 m patch, z = 0 at both verges (y = +-2); path runs along X", connections=[("x-", (-2, 0, 0), (-1, 0, 0)), ("x+", (2, 0, 0), (1, 0, 0)), ("water_level", (0, 0, FP_WL), (0, 0, 1))], water_level=FP_WL,
        notes="Rutted earth path with standing water at z = -0.045 (up to about 0.1 m deep) and six half-sunk slabs to step on. Ends match copies of itself, not the dry path ORRA-0105.", view=dict(az=-155), close=dict(at=(-.4, -.3, 0), dist=2., az=-140, pitch=28))
def flood_water(seed):
    b = Buf(); X, Y = np.meshgrid(np.linspace(-2, 2, 85), np.linspace(-1.5, 1.5, 65), indexing="ij"); Z = np.full(X.shape, FP_WL) + .0012 * pn(X + 2, Y, 4., 5., 1510, 1); bed = flood_z(X, Y); d = Z - bed; C = np.stack([np.clip(d / .2, 0, .8), 0 * X, .03 + 0 * X, .5 + 0 * X], -1); pfield(b, X, Y, Z, C, [WSURF], UV=np.stack([X + 2, Y + 2], -1), keep=d > -.012)
    return dict(buf=b, module=(4, 0, 0), pivot="same origin as ORRA-0150_FloodedPath", connections=[("water_level", (0, 0, FP_WL), (0, 0, 1))], notes="Standing water at z = -0.045, muddy: use a browner tint than the stream. R = depth over 0.2 m.", lod=WLOD, water_level=FP_WL)

SP_R, SP_WL = 1.2, -.06
def spring(seed):
    b = Buf(); L = np.pi * SP_R; top = lambda x: .52 + .98 * np.sin(np.pi * np.clip(x / L, 0, 1)) ** 1.5
    def bend(V): a = np.pi - V[:, 0] / SP_R; r = SP_R + V[:, 1]; return np.stack([r * np.cos(a), r * np.sin(a), V[:, 2]], 1)
    def cl(p):
        m = p.mean(0); sl = (top(m[0] + .02) - top(m[0] - .02)) / .04; n = np.array([-sl, 1.]) / math.hypot(sl, 1); p = clip_poly(p, n, n @ np.array([m[0], top(m[0]) - .03]))
        if p is None: return None
        if .34 < p[:, 1].mean() < .86 and p[:, 0].max() > L / 2 - .26 and p[:, 0].min() < L / 2 + .26: p = clip_poly(p, (1, 0), L / 2 - .25) if m[0] < L / 2 else clip_poly(p, (-1, 0), -(L / 2 + .25))
        return p
    w = Buf(); wall_face(w, frame((0, 0, 0), (0, -1, 0)), courses(L, [.20, .19, .21, .17, .20, .16, .19, .17, .18, .16], .20, .44, 1531, periodic=False, z0=-.36), depth=.24, clip=cl, joint=.014, proud=.014, rr=.026, dome=.018, amp=.009, chips=.014, spacing=.038, moss=.55, back=False)
    X, Zg = np.meshgrid(np.linspace(0, L, 49), np.linspace(-.4, 1., 9), indexing="ij"); Z = -.4 + (top(X) + .36) * (Zg + .4) / 1.4; hole = (np.abs(fmid(X) - L / 2) < .24) & (fmid(Z) > .36) & (fmid(Z) < .84); q = Buf(); pfield(q, X, 0 * X + .05, Z, vcol(X, .4, .5, .9), [GRIT], UV=np.stack([X, Z], -1)); f = q.F[0][~hole.reshape(-1)]; q.U[0] = q.U[0][~hole.reshape(-1)]; q.M[0] = q.M[0][~hole.reshape(-1)]; q.F[0] = f; w.merge(q)
    t = 0.
    for j, l in enumerate(split_len(L, .34, .52, np.random.default_rng(1532))): m = t + l / 2; sl = math.atan((top(t + l) - top(t)) / l); block(w, (l / math.cos(sl) - .008, .34, .095), (m, .10, top(m) + .012), rot("y", -sl), LIME, key_seed(1533, j), r=.022, step=.05, amp=.006, chips=.016, moss=.55, grime=.5); t += l
    block(w, (.86, .26, .17), (L / 2, .085, .93), np.eye(3), LIME, 15331, r=.02, step=.045, amp=.006, chips=.018, moss=.5); block(w, (.62, .46, .10), (L / 2, -.04, .33), rot("x", .07), LIME, 15332, r=.018, step=.04, amp=.005, chips=.016, moss=.5, wet=.8); [block(w, (.40, .22, .15), (L / 2 + s * .325, .09, .61), rot("y", math.pi / 2), LIME, 15333 + s, r=.018, step=.045, amp=.006, chips=.014, moss=.45) for s in (-1, 1)]; b.merge(w.deform(bend))
    c = lambda x, y, z: (x, y, z); box = Buf(); prism(box, rect(-.30, .30, .25, .92), frame((0, 1.86, 0), (0, -1, 0)), .04, GRIT, 5, wet=.9, grime=1.); [prism(box, rect(0, .60, .25, .92), frame((s * .27, 1.86 if s > 0 else 1.26, 0), (-s, 0, 0)), .04, SHORE, 6, wet=.9, grime=1.) for s in (-1, 1)]; prism(box, rect(-.30, .30, 1.264, 1.856), (np.array([0, 0, .36]), np.eye(3)), .04, SHORE, 7, wet=1., grime=1.); prism(box, rect(-.3, .3, -1.856, -1.264), (np.array([0, 0, .86]), rot("x", math.pi)), .04, SHORE, 8, wet=.8, grime=1.); b.merge(box)
    for i, (x, y, r) in enumerate([(-.13, 1.62, .15), (.14, 1.66, .17), (.02, 1.74, .15)]): blob(b, (x, y, .40), (r, r * .8, r * .7), SHORE, key_seed(1534, i), 3, amp=.1, facet=.3, wet=1., moss=.5)
    # basin floor, front kerb with outlet, apron channel
    t = np.linspace(-1.3, 1.3, 53); X, Y = np.meshgrid(t, np.linspace(-.12, 1.3, 30), indexing="ij"); Z = -.32 + .02 * n2(X, Y, 3, 1535); pfield(b, X, Y, Z, vcol(X, 1., .3, .5), [RPEB], keep=np.hypot(X, Y.clip(0)) < 1.29)
    for i, (x0, x1) in enumerate(((-1.42, -.92), (-.92, -.24), (.24, .86), (.86, 1.42))): stone_box(b, x0, x1, -.30, .02, -.42, .085, key_seed(1536, i), r=.03, step=.05, amp=.009, chips=.022, moss=.5)
    stone_box(b, -.25, .25, -.34, .03, -.42, -.085, 15365, r=.02, step=.04, amp=.006, wet=1., moss=.4); [stone_box(b, s * .335 - .085, s * .335 + .085, -1.1 + .4 * k, -.72 + .4 * k, -.30, .045, key_seed(1537, k, s), r=.022, step=.05, amp=.008, chips=.018, moss=.45) for s in (-1, 1) for k in (0, 1)]; [stone_box(b, -.26, .26, -1.1 + .4 * k, -.71 + .4 * k, -.30, -.125 - .02 * (1 - k), key_seed(1538, k), r=.016, step=.045, amp=.006, wet=1., moss=.35) for k in (0, 1)]
    scatter(b, 60, 15301, (-1.05, 1.05, .05, 1.1), lambda x, y: -.31 + 0 * x, .02, .085, accept=lambda x, y: math.hypot(x, y) < 1.08, wet=1.)
    # earth mound hides the wall back
    T, F = np.meshgrid(-np.linspace(-.52, np.pi + .52, 77)[::-1] * -1, np.linspace(0, 1, 15), indexing="ij"); T = T[::-1]; R = 1.36 + F * (1.05 + .12 * n2(np.cos(T) * 2, np.sin(T) * 2, 1., 1539)); h = top((np.pi - np.clip(T, 0, np.pi)) * SP_R) * (1 - sstep(0, 1, F)) + .02; ov = np.maximum(-T, T - np.pi).clip(0); lp = sstep(0, .14, ov); h = h * (1 - lp + lp * np.sin(np.pi * np.clip(F * 1.25 + .0, 0, 1)) * 1.3) * sstep(.50, .04, ov) - .05 * lp * (F == 0); X, Y = R * np.cos(T), R * np.sin(T); Z = h - .06 * sstep(.8, 1, F) + .06 * n2(X, Y, 2.2, 1540) * sstep(0, .15, F) * sstep(1, .7, F); X, Y, Z = X[::-1], Y[::-1], Z[::-1]; pfield(b, X, Y, Z, vcol(X, .05, .62 + .9 * n2(X, Y, 1.4, 1551), .4), [EARTH], uv="box")      # reversed so the bank faces up
    for i in range(16): t = math.pi * (i + .5) / 16 + .05 * math.sin(i * 7); g = np.random.default_rng(key_seed(1552, i)); r = g.uniform(1.62, 2.2); x, y = r * math.cos(t), r * math.sin(t); rock(b, x, y, float(top((np.pi - t) * SP_R)) * (1 - float(sstep(0, 1, np.array([(r - 1.36) / 1.05]))[0])) - .02, g.uniform(.08, .2), key_seed(1553, i), mat=SHORE, facet=.28, sink=.42, moss=.6)
    g = np.random.default_rng(1554)
    for i in range(46): t, r = g.uniform(.05, 3.09), g.uniform(1.42, 2.1); q = g.uniform(.04, .12); blob(b, (r * math.cos(t), r * math.sin(t), float(top((np.pi - t) * SP_R)) * (1 - float(sstep(0, 1, np.array([(r - 1.36) / 1.05]))[0])) + .01), (q, q * .8, q * .3), MOSS, key_seed(1555, i), 3, amp=.3, freq=2.2, flat_bottom=-.3)
    wetline(b, SP_WL, up=.12, moss=.5, L=None); b.paint(lambda V, C: C + np.stack([.8 * np.exp(-(V[:, 0] / .22) ** 2) * (V[:, 1] > .7) * (V[:, 1] < 1.3) * (V[:, 2] < .4), .4 * np.exp(-(V[:, 0] / .4) ** 2) * (V[:, 1] > .7) * (V[:, 1] < 1.3) * (V[:, 2] < .4), 0 * V[:, 0], 0 * V[:, 0]], 1))
    H = [box_hull(-1.42, 1.42, -.3, 1.2, -.45, -.32), box_hull(-1.42, -.24, -.30, .02, -.4, .08), box_hull(.24, 1.42, -.30, .02, -.4, .08)] + [box_hull(s * .335 - .085, s * .335 + .085, -1.1, -.3, -.3, .04) for s in (-1, 1)]
    for k in range(8): t0, t1 = k * np.pi / 8, (k + 1) * np.pi / 8; h = float(top((np.pi - (t0 + t1) / 2) * SP_R)); H.append([(r * math.cos(t), r * math.sin(t), z) for t in (t0, t1) for r, z in ((1.2, -.4), (1.2, h), (1.45, h), (2.3, 0), (2.3, -.4))])
    return dict(buf=b, hulls=H, pivot="centre of the half-round basin front, z = 0 at paving grade; opens towards -Y, mound on +Y", connections=[("outflow", (0, -1.1, -.16), (0, -1, 0)), ("water_level", (0, .5, SP_WL), (0, -1, 0))], water_level=SP_WL, notes="Half-round rubble niche, 2.4 m clear, 1.5 m high, water leaves a rock cleft at z = 0.40 and spills over a sill into a basin (level -0.06 m), then out through a 0.5 m channel. The earth mound hides the wall back; sink it into a slope.", view=dict(az=-104, outline=np.array([(-1.42, -.29), (-.42, -.29), (-.42, -1.09), (.42, -1.09), (.42, -.29), (1.42, -.29), (1.42, 1.2), (-1.42, 1.2)])), close=dict(at=(0, .9, .45), dist=2.4, az=-85, pitch=18))
def spring_water(seed):
    b = Buf(); X, Y = np.meshgrid(np.linspace(-1.2, 1.2, 49), np.linspace(-.02, 1.2, 25), indexing="ij"); d = np.hypot(X, Y - .82); Z = SP_WL + .006 * np.sin(d * 26) * np.exp(-d * 2.2) + .002 * n2(X, Y, 5, 1556); f = np.maximum(np.exp(-(d / .20) ** 2), .6 * sstep(1.13, 1.2, np.hypot(X, Y))); water(b, X, Y, Z, np.where(np.hypot(X, Y) < 1.21, -.32, 1.), np.stack([1.2 - Y, X], -1), .12, f)
    P = np.array([(1.70, .425, .2), (1.45, .418, .2), (1.15, .402, .25), (.98, .398, .35), (.945, .385, .5), (.915, .33, .6), (.885, .22, .7), (.86, .08, .85), (.845, -.05, 1.)]); ys = np.linspace(-1, 1, 11); w = np.interp(P[:, 0], [.84, .95, 1.7], [.13, .20, .16]); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P[:, :2], axis=0).T))]; X1 = -ys[None] * w[:, None] ; X1 = X1 + .015 * n2(X1 * 6, np.repeat(s[:, None], 11, 1) * 4, 1., 1557); Y1 = np.repeat(P[:, :1], 11, 1) + .012 * n2(X1 * 9, np.repeat(s[:, None], 11, 1) * 3, 1., 1558) * (P[:, 1] < .39)[:, None]; Z1 = np.repeat(P[:, 1:2], 11, 1)
    # flow is -Y, its left is +X: mirror the across axis so the sheet faces up and out
    X1 = -X1; mi = np.repeat((np.abs(np.diff(P[:, 1])) > .4 * np.abs(np.diff(P[:, 0])))[:, None], 10, 1); C = np.stack([.12 + 0 * X1, np.clip(np.repeat(P[:, 2:3], 11, 1) * .8 + .5 * n2(X1 * 7, Y1 * 7, 1., 1559), 0, 1), .8 + 0 * X1, .5 + 0 * X1], -1); pfield(b, X1, Y1, Z1, C, [WSURF, WFALL], mi, UV=np.stack([np.repeat(s[:, None], 11, 1), X1], -1))
    P = np.array([(.0, SP_WL - .003, .2), (-.12, -.068, .3), (-.30, -.072, .3), (-.345, -.085, .6), (-.36, -.110, .8), (-.50, -.115, .4), (-.70, -.118, .25), (-.72, -.13, .5), (-.90, -.134, .25), (-1.1, -.136, .2)]); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P[:, :2], axis=0).T))]; X1 = np.repeat(np.linspace(-.262, .262, 11)[None], len(P), 0); Y1, Z1 = np.repeat(P[:, :1], 11, 1), np.repeat(P[:, 1:2], 11, 1); C = np.stack([.15 + 0 * X1, np.maximum(np.repeat(P[:, 2:3], 11, 1) * .7, .7 * sstep(.235, .262, np.abs(X1))), .6 + 0 * X1, .5 + 0 * X1], -1); pfield(b, X1, Y1, Z1, C, [WSURF], UV=np.stack([np.repeat(s[:, None], 11, 1), X1], -1))
    return dict(buf=b, pivot="same origin as ORRA-0153_SpringSurround", connections=[("water_level", (0, .5, SP_WL), (0, -1, 0))], notes="Three sheets in one mesh: cleft and fall, basin (z = -0.06), outflow.", lod=WLOD, water_level=SP_WL)

M_WL = -.16
def marsh_z(X, Y):
    S = X + 2; hm = np.clip(pn(S, Y, 4., 1.3, 1561, 2), 0, 1); return np.interp(Y, [-2, -1.2, -.2, .6, 1.4, 2], [-.46, -.40, -.24, -.12, -.02, 0]) + sstep(2., 1.4, Y) * (.05 * pn(S, Y, 4., .9, 1562, 3) + .15 * hm * sstep(-1.7, -.6, Y) + .015 * pn(S, Y, 4., 5., 1563, 2))
def reed_blades(b, roots, seed, mat=None):
    """roots rows: x, y, z, height, lean angle, lean amount, half-width. Folded ribbons, 7 stations x 3 vertices each. Needs a two-sided material."""
    R = np.asarray(roots, float); n, m = len(R), 7; g = np.random.default_rng(seed); t = np.linspace(0, 1, m); th = g.uniform(0, 6.283, n); d = np.stack([np.cos(R[:, 4]), np.sin(R[:, 4])], 1); w = np.stack([np.cos(th), np.sin(th)], 1); nd = np.stack([-np.sin(th), np.cos(th)], 1); curve = (t ** 2.2)[None] * R[:, 5:6]; droop = 1 - .22 * (R[:, 5:6]) * t[None] ** 3
    P = R[:, None, :3] + np.concatenate([d[:, None] * (curve * R[:, 3:4])[..., None], (t[None] * droop * R[:, 3:4])[..., None]], -1); hw = R[:, 6:7] * np.clip(1.02 - t[None] ** 2.6, .03, 1) * np.interp(t, [0, .15, 1], [.55, 1, 1])[None]
    V = np.stack([np.concatenate([P[..., :2] + s * w[:, None] * hw[..., None] + (nd[:, None] * hw[..., None] * .45 if s == 0 else 0), P[..., 2:]], -1) for s in (-1, 0, 1)], 2).reshape(-1, 3)
    k = np.arange(n)[:, None, None] * m * 3 + np.arange(m - 1)[None, :, None] * 3 + np.arange(2)[None, None]; k = k.reshape(-1); F = np.stack([k, k + 1, k + 4, k + 3], 1); U = np.stack([(t[None, :, None] * R[:, 3][:, None, None]).repeat(3, 2), (np.array([0, 1, 2.])[None, None] * R[:, 6][:, None, None]).repeat(m, 1) + g.random((n, 1, 1)) * .5], -1).reshape(-1, 2) + np.repeat(g.random((n, 1)), m * 3, 0) * .5
    C = np.zeros((len(V), 4)); C[:, 2] = np.repeat(np.tile(np.interp(t, [0, .12, .5, 1], [.9, .35, .12, .25]), n), 3); C[:, 3] = np.repeat(g.random(n), m * 3); C[:, 0] = np.repeat(np.tile(np.interp(t, [0, .1, .2], [.8, .4, 0]), n), 3); return addm(b, V, F, (U / TILE_M[REED])[F], C, [REED], np.zeros(len(F), int))
def marsh(seed):
    b = Buf(); X, Y = np.meshgrid(np.linspace(-2, 2, 97), np.linspace(-2, 2, 97), indexing="ij"); Z = marsh_z(X, Y); S = X + 2; pfield(b, X, Y, Z, vcol(X, np.clip(.25 + .75 * sstep(M_WL + .10, M_WL + .01, Z), 0, 1), np.clip(.40 + 1.0 * pn(S, Y, 4., 1.5, 1564), 0, 1) * sstep(M_WL - .02, M_WL + .06, Z), np.clip(.4 + .4 * pn(S, Y, 4., 3., 1565), 0, 1), .5 + .4 * pn(S, Y, 4., .7, 1566, 1)), [SILT, EARTH], np.where(fmid(Z) > M_WL + .05 + .06 * fmid(pn(S, Y, 4., 3., 1567, 2)), 1, 0)); zf = lambda x, y: marsh_z(np.asarray(x), np.asarray(y)); g = np.random.default_rng(seed); roots, heads = [], []
    CL = [(-1.55, -.55, 1.), (-1.05, -1.20, .95), (-.60, -.35, .8), (-.35, -1.45, .7), (.05, -.85, 1.1), (.55, -.30, .85), (.80, -1.30, 1.), (1.20, -.70, .9), (1.62, -1.15, .75), (1.60, -.10, .7), (-1.7, .30, .6), (-.15, .35, .5), (1.05, .50, .45)]
    for i, (cx, cy, sc) in enumerate(CL):
        for j in range(int(62 * sc)):
            a, q = g.uniform(0, 6.283), .24 * sc * math.sqrt(g.random()); x, y = np.clip(cx + q * math.cos(a), -1.93, 1.93), cy + q * math.sin(a); h = g.uniform(.65, 1.45) * (.72 + .3 * sc) * (1 - .8 * q); roots.append((x, y, float(zf(np.array([x]), np.array([y]))[0]) - .02, h, a + g.normal(0, .6), g.uniform(.05, .42) * (1 + 1.6 * q), g.uniform(.0045, .0095)))
        for j in range(int(5 * sc)): a, q = g.uniform(0, 6.283), .20 * sc * math.sqrt(g.random()); heads.append((cx + q * math.cos(a), cy + q * math.sin(a), g.uniform(1.25, 1.85) * (.75 + .25 * sc), a, g.uniform(.02, .11)))
    for i in range(210): x, y = g.uniform(-1.9, 1.9), g.uniform(.2, 1.85); roots.append((x, y, float(zf(np.array([x]), np.array([y]))[0]) - .01, g.uniform(.10, .32), g.uniform(0, 6.283), g.uniform(.2, .8), g.uniform(.0025, .005)))
    fl = lambda x, a, reach: math.pi - a if abs(x + math.cos(a) * reach) > 1.96 else a      # stems lean inwards near the tile border, so none is cut by it
    roots = [(x, y, z, h, fl(x, a, l * h + .02), l, w) for x, y, z, h, a, l, w in roots]; heads = [(float(np.clip(x, -1.94, 1.94)), y, h, fl(x, a, l * h + .17), l) for x, y, h, a, l in heads]; reed_blades(b, roots, 1568)
    for i, (x, y, h, a, l) in enumerate(heads):                      # flowering stems with drooping seed plumes
        z = float(zf(np.array([x]), np.array([y]))[0]) - .02; t = np.linspace(0, 1, 7); p = np.stack([x + math.cos(a) * l * h * t ** 2, y + math.sin(a) * l * h * t ** 2, z + h * t], 1); tube(b, p, np.linspace(.0050, .0022, 7), REED, 5, key_seed(1569, i), caps=False, grime=.3, v_rep=.1); e = p[-1]; t = np.linspace(0, 1, 8); L = .24; pp = np.stack([e[0] + math.cos(a) * L * .55 * t ** 1.6, e[1] + math.sin(a) * L * .55 * t ** 1.6, e[2] + L * (t - .45 * t ** 2.2) - .02], 1); tube(b, pp, .003 + .015 * np.sin(np.pi * np.clip(t * .95 + .05, 0, 1)) ** 1.3, TIMBER, 7, key_seed(1570, i), amp=.010, freq=60, caps=False, grime=.7)
    for i in range(26):                                              # flattened dead stems
        x, y, a, L = g.uniform(-1.6, 1.6), g.uniform(-1., .9), g.uniform(0, 6.283), g.uniform(.25, .7); t = np.linspace(-.5, .5, 7); px, py = np.clip(x + math.cos(a) * L * t, -1.95, 1.95), y + math.sin(a) * L * t; tube(b, np.stack([px, py, np.maximum(zf(px, py), M_WL) + .008], 1), .0045, TIMBER, 5, key_seed(1571, i), grime=.4)
    moss_tufts(b, 60, 15501, (-1.9, 1.9, -.3, 1.95), zf, .04, .12, accept=lambda x, y: .8); H = [[(x, y, z) for x in (-2, 2) for y in (a, c) for z in (-.8, float(np.interp(y, [-2, -1.2, -.2, .6, 1.4, 2], [-.44, -.38, -.21, -.09, 0, 0])))] for a, c in ((-2, -.2), (-.2, .6), (.6, 2))]
    return dict(buf=b, clips=tile_clips(-2, 2), hulls=H, module=(4, 0, 0), tiles=("x",), pivot="centre of the 4 x 4 m strip, z = 0 at the dry edge (y = +2); open water on -Y", connections=[("x-", (-2, 0, 0), (-1, 0, 0)), ("x+", (2, 0, 0), (1, 0, 0)), ("land", (0, 2, 0), (0, 1, 0)), ("marsh", (0, -2, -.46), (0, -1, 0)), ("water_level", (0, 0, M_WL), (0, -1, 0))], water_level=M_WL,
        notes="Hummocky mud with 13 reed clumps of folded-ribbon blades (own two-sided slot M_BM_ReedBlade; put wind only on that slot). Dry edge at y = +2, bed -0.46 m at y = -2, water level z = -0.16. Reeds are part of this mesh; standalone reeds are ORRA-0186.", lod="Nanite with Preserve Area on for the blades; if Nanite foliage is off, build LOD1 at 40 % and LOD2 at 12 %", view=dict(az=-140), close=dict(at=(0, -.4, .2), dist=2.4, az=-130, pitch=16))
def marsh_water(seed):
    b = Buf(); X, Y = np.meshgrid(np.linspace(-2, 2, 81), np.linspace(-2, 1.2, 65), indexing="ij"); Z = M_WL + .0015 * pn(X + 2, Y, 4., 4., 1572, 1); bed = marsh_z(X, Y); water(b, X, Y, Z, bed, np.stack([X + 2, Y + 2], -1), .04, 0., full=.3, over=.03); b.paint(lambda V, C: C * np.array([1, .55, 1, 1])); return dict(buf=b, module=(4, 0, 0), tiles=("x",), pivot="same origin as ORRA-0155_ReedMarshEdge", connections=[("water_level", (0, 0, M_WL), (0, -1, 0))], notes="Still, tannin-brown water at z = -0.16. R = depth over 0.3 m.", lod=WLOD, water_level=M_WL)

def grav_z(X, Y): S, T = X + 2, Y + 2; return .045 * pnoise_xy(S, T, 4., 3, 1581, 2, 4.) + .022 * pnoise_xy(S, T, 4., 9, 1582, 2, 4.) + .030 * np.sin(2 * np.pi * (S + .5 * np.sin(2 * np.pi * T / 4)) / 4 * 3) * .5
def gravel_bed(seed):
    b = Buf(); t = np.linspace(-2, 2, 91); X, Y = np.meshgrid(t, t, indexing="ij"); Z = grav_z(X, Y); S, T = X + 2, Y + 2; lens = pnoise_xy(S, T, 4., 4, 1583, 3, 4.); pfield(b, X, Y, Z, vcol(X, .85, .10 + .5 * pnoise_xy(S, T, 4., 5, 1584, 2, 4.), .35 + .3 * pnoise_xy(S, T, 4., 12, 1585, 2, 4.), .5), [RPEB, SAND], np.where(fmid(lens) > .17, 1, 0)); zf = lambda x, y: grav_z(np.asarray(x), np.asarray(y)); ln = lambda x, y: float(pnoise_xy(np.array([x + 2]), np.array([y + 2]), 4., 4, 1583, 3, 4.)[0]); a = (-2, 2, -2, 2); k = dict(periodic=(4., 4.), wet=.85, cut_closed=True)
    scatter(b, 26, 15601, a, zf, .11, .21, accept=lambda x, y: 1. if ln(x, y) < .1 else .1, power=1.3, sink=.32, moss=.2, **k); scatter(b, 210, 15602, a, zf, .05, .115, accept=lambda x, y: 1. if ln(x, y) < .12 else .08, **k); scatter(b, 900, 15603, a, zf, .016, .045, accept=lambda x, y: .95 if ln(x, y) < .16 else .12, sub=2, **k)
    g = np.random.default_rng(15604); x = np.linspace(-.9, .35, 18); y = .55 + .22 * np.sin(x * 2.2); tube(b, np.stack([x, y, zf(x, y) + .035 + .02 * np.sin(x * 6)], 1), np.interp(np.arange(18), [0, 4, 14, 17], [.018, .034, .024, .006]), TIMBER, 10, 15605, amp=.010, freq=9, wet=.9, grime=.8)
    return dict(buf=b, clips=tile_clips(-2, 2, -2, 2, cap=True), hulls=[box_hull(-2, 2, -2, 2, -.3, .02)], module=(4, 4, 0), tiles=("x", "y"), pivot="centre of the 4 x 4 m tile, z = 0 = mean bed height; place it at the river floor", connections=[("x-", (-2, 0, 0), (-1, 0, 0)), ("x+", (2, 0, 0), (1, 0, 0)), ("y-", (0, -2, 0), (0, -1, 0)), ("y+", (0, 2, 0), (0, 1, 0))],
        notes="Bed tile for rivers wider than the 3 m stream: cobble clusters, gravel and sand lenses, one waterlogged branch. Tiles on all four sides without rotation. No own water sheet: it goes under a Water body or the harbour plane, or stays dry as a gravel bar.", view=dict(az=-125, ring_z=.012), close=dict(at=(0, 0, .05), dist=1.9, pitch=32))

# =====================================================================================
# 0157 canal edge, 0158 waterfall, 0159 millrace, 0160 weir
# =====================================================================================
K_WL = -.50
def canal_edge(seed):
    b = Buf(); L = 4.; hs = [.30, .27, .31, .26, .28, .27]; z0 = -1.92; st = courses(L, hs, .42, .86, 157, 0, z0); wall_face(b, frame((0, 0, 0), (0, -1, 0)), st, depth=.26, joint=.014, proud=.012, rr=.020, dome=.010, amp=.007, chips=.018, spacing=.042, moss=.35, mat=LIME); block(b, (L - .002, .34, 1.74), (L / 2, .045 + .17, z0 + .87), mat=GRIT, r=.004, step=.6, amp=0, seed=1, grime=.95); g = np.random.default_rng(seed); cps = []
    for a, c, _, _, sid in courses(L, [.235], .85, 1.35, 1571, 0, -.235, True): r = np.random.default_rng(sid); block(b, (c - a - .010, .60, .235), ((a + c) / 2, .245 + r.uniform(-.006, .006), -.1175 + r.uniform(-.004, .003)), np.eye(3), LIME, sid, r=.040, step=.05, amp=.006, freq=7, chips=.024, moss=.25, grime=.5); cps.append((a, c))
    for x in sorted({round(c, 4) for _, c in cps if .3 < c < 3.7}): block(b, (.20, .045, .016), (x, .33, .003), np.eye(3), IRON, key_seed(1572, x), r=.004, step=.03, amp=.001, grime=.8); [block(b, (.03, .06, .018), (x + s * .095, .33, .004), np.eye(3), IRON, key_seed(1573, x, s), r=.004, step=.03, amp=.001, grime=.8) for s in (-1, 1)]
    r_ = np.random.default_rng(1574)                                  # basalt sett strip behind the coping
    for j in range(5):
        for a, c, _, _, sid in courses(L, [.13], .13, .20, key_seed(1575, j), 0, 0, True): r = np.random.default_rng(sid); p = inset_poly(rect(a, c, .56 + j * .128, .56 + (j + 1) * .128), r.uniform(.003, .007)); stone(b, p, GROUND, r.uniform(-.010, .002), .09, BASALT if r.random() < .85 else LIME, sid, .026, rr=.018, dome=.006, amp=.003, corner=.014, tilt=.03, back=False, moss=.3 if r.random() < .3 else .08)
    X, Y = np.meshgrid(np.linspace(0, 4, 61), np.linspace(.50, 1.2, 13), indexing="ij"); pfield(b, X, Y, -.034 + .006 * pn(X, Y, 4., 6., 1576), vcol(X, .2, .35 + .8 * pn(X, Y, 4., 2., 1577), .5), [GRIT])
    for x in (1.0, 3.0): beam(b, (x, -.075, -1.75), (x, -.075, -.04), .15, .15, seed=key_seed(1578, x), up=(0, 1, 0), chips=.014, amp=.003, step=(.09, .05, .05), r=.012, grime=.6, bow=.008); [tube(b, [(x, -.150, z), (x, -.162, z)], [.017, .014], IRON, 8, key_seed(x, z), grime=.8) for z in (-.30, -1.25)]
    th = np.linspace(0, 2 * np.pi, 20, endpoint=False); tube(b, np.stack([2.02 + .098 * np.cos(th), 0 * th - .035, -.86 + .098 * np.sin(th)], 1), .026, LIME, 10, 1579, closed=True, amp=.004, grime=.7, wet=.5, v_rep=.3); prism(b, np.stack([.10 * np.cos(-th[::-1]), .10 * np.sin(-th[::-1])], 1), (np.array([2.02, -.018, -.86]), frame((0, 0, 0), (0, -1, 0))[1]), .02, SILT, 5, wet=1., grime=1.)
    X, Y = np.meshgrid(np.linspace(0, 4, 61), np.linspace(-1.2, .02, 19), indexing="ij"); Z = -1.72 + .10 * sstep(-.7, 0, Y) + .05 * pn(X, Y, 4., 1.2, 1580); pfield(b, X, Y, Z, vcol(X, 1., .1, .6), [SILT]); zf = lambda x, y: -1.72 + .10 * sstep(-.7, 0, np.asarray(y)) + .05 * pn(x, y, 4., 1.2, 1580); scatter(b, 24, 15701, (0, 4, -1.0, -.12), zf, .05, .16, periodic=(4., None), wet=1., facet=.15, mat=SHORE)
    def paint(V, C):
        n = pn(V[:, 0], V[:, 1], 4., 2.5, 1581, 2, V[:, 2] * 2.5); face = V[:, 1] < .10; w = sstep(K_WL + .30, K_WL + .02, V[:, 2] + .12 * n) * face; band = np.exp(-((V[:, 2] - K_WL - .06 + .10 * n) / .11) ** 2) * face; drip = np.exp(-((V[:, 0] - 2.02 + .03 * np.sin(V[:, 2] * 9)) / .09) ** 2) * (V[:, 2] < -.82) * face; return C + np.stack([w + .6 * drip, .65 * band + .3 * drip, .25 * band, 0 * n], 1)
    b.paint(paint)
    return dict(buf=b, clips=tile_clips(0, 4), hulls=[box_hull(0, 4, 0, 1.2, -1.9, 0), box_hull(0, 4, -1.2, 0, -2.0, -1.7)] + [box_hull(x - .08, x + .08, -.155, 0, -1.75, -.04) for x in (1., 3.)], module=(4, 0, 0), tiles=("x",), pivot="start of the run at the coping face line (y = 0), z = 0 at the towpath; canal on -Y, land on +Y", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (4, 0, 0), (1, 0, 0)), ("water_level", (0, -.6, K_WL), (1, 0, 0))], water_level=K_WL,
        notes="1.9 m wall with rounded coping, iron cramps, two timber rubbing posts, a land drain and a 0.65 m sett strip. Canal water level z = -0.50, bed about -1.7 m. Only 1.2 m of canal bed is included.", ring_z=lambda x, y: np.where(np.asarray(y) > .15, 0., -1.75), view=dict(az=-62, eye=2.95, outline=rect_outline(0, 4, -2, 1.19), fig=(3.2, 1.75), cube=(.7, 2.1)), close=dict(at=(2.1, 0, -.3), dist=2.1, az=-60, pitch=14))
def canal_water(seed):
    b = Buf(); X, Y = np.meshgrid(np.linspace(0, 4, 65), np.r_[np.linspace(-2, -.3, 24), np.linspace(-.24, .02, 9)], indexing="ij"); Z = K_WL + .006 * pn(X, Y, 4., 1.8, 1582, 2) * sstep(-2.0, -1.7, Y); f = .7 * sstep(-.09, -.005, Y) * (.6 + .8 * pn(X, Y, 4., 4., 1583)); C = np.stack([sstep(.1, -.9, Y), np.clip(f, 0, 1), .12 + 0 * X, .5 + 0 * X], -1); pfield(b, X, Y, Z, C, [WSURF], UV=np.stack([X, Y + 2], -1))
    return dict(buf=b, module=(4, 0, 0), tiles=("x",), pivot="same origin as ORRA-0157_CanalEdge", connections=[("water_level", (0, -.6, K_WL), (1, 0, 0))], notes="Canal surface z = -0.50 from the wall to y = -2.0; the outer edge is flat, so a mirrored copy closes a 4 m wide canal.", lod=WLOD, water_level=K_WL)

F_LIP, F_POOL, F_BOT, F_W = 1.15, -3.70, -4.25, 2.6
def lip_x(Y): return F_LIP + .16 * n2(0 * Y + 3, Y, 1.1, 1591, 2) - .16 * np.exp(-(Y / .8) ** 2)
def top_z(X, Y): a = np.abs(Y); w = sstep(0, .5, X); s = np.where(a < 1.5, stream_end(np.clip(Y, -1.5, 1.5)), 0.); return s + w * (.10 * np.exp(-(Y / .9) ** 2) + .05 * n2(X, Y, 1.5, 1592) + .10 * sstep(1.5, 2.2, a) * (1 + n2(X, Y, 1.1, 1593)))
def cliff_grid():
    rk = lambda k, i: np.vectorize(lambda a, c: (key_seed(1590, int(a), int(c)) % 10007) / 10007.)(k, i)
    ys = np.r_[np.linspace(-F_W, -1.5, 20)[:-1], S_YS, np.linspace(1.5, F_W, 20)[1:]]; nt = (22, 104, 34); X, Y, Z = [], [], []; lx = lip_x(ys); zt = top_z(lx, ys)
    for t in np.linspace(0, 1, nt[0], endpoint=False): x = lx * t; X.append(x); Y.append(ys); Z.append(top_z(x, ys))
    for t in np.linspace(0, 1, nt[1], endpoint=False):
        z = zt + (F_BOT + .10 - zt) * t; q = z * 2.1 + .35 * n2(ys, 0 * ys + 1, .7, 1594, 2); st = np.floor(q); fr = q - st; led = np.array([noise3(np.array([[s * .77, y * .45, 3.3]]), 1595)[0] for s, y in zip(st, ys)]); led1 = np.array([noise3(np.array([[(s + 1) * .77, y * .45, 3.3]]), 1595)[0] for s, y in zip(st, ys)]); ld = led + (led1 - led) * sstep(.78, 1., fr)
        blk = lambda k: (lambda w, u: (lambda i, r_: rk(k, i) + (rk(k, i + 1) - rk(k, i)) * sstep(.90, 1., r_))(np.floor(u / w), u / w % 1))(.62 + .5 * rk(k, 777), ys + 5 + 2 * rk(k, 555))
        bo = np.array([float(0)] * len(ys)); kk = np.unique(st); [bo.__setitem__(st == k, (blk(k) + (blk(k + 1) - blk(k)) * sstep(.86, 1., fr))[st == k]) for k in kk]; bo = (bo - .5) * (.35 + .65 * sstep(.5, 1.3, np.abs(ys)))
        rnd = sstep(0, .035, t); X.append(lx + rnd * (.30 * bo + .24 * ld + .10 * sstep(0, 1, t) - .30 * np.exp(-(ys / .9) ** 2) * sstep(.02, .25, t) + .38 * sstep(.7, 1., t) ** 2 * (1 - .8 * np.exp(-(ys / .9) ** 2))) - .05 * (1 - rnd) * 0); Y.append(ys); Z.append(z)
    x1 = X[-1]; xe = 4.2
    for t in np.linspace(0, 1, nt[2]): x = x1 + .02 + (xe - x1 - .02) * t; X.append(x); Y.append(ys); Z.append(F_BOT + .10 - .10 * sstep(0, .25, t) + (.50 + .12 * n2(ys, 0 * ys + 7, 1.2, 1596)) * sstep(.55, .95, t) + .30 * sstep(1.5, 2.5, np.abs(ys)) * sstep(.05, .3, t))
    X, Y, Z = map(np.array, (X, Y, Z)); P = np.stack([X, Y, Z], -1).reshape(-1, 3); d = fbm3(P * 2.3, 1597, 4, .55).reshape(X.shape); d2 = noise3(P * np.array([9, 9, 15]), 1598).reshape(X.shape); i = np.arange(len(X))[:, None]; face = sstep(nt[0] - 2, nt[0] + 4, i) * sstep(sum(nt[:2]) + 6, sum(nt[:2]) - 4, i); w = sstep(0, .5, X); X = X + face * (.20 * d + .022 * d2); Z = Z + w * ((1 - face) * (.09 * d + .012 * d2) * np.where(i < nt[0], .5, 1.)); return X, Y, Z, nt
def cliff(seed):
    b = Buf(); X, Y, Z, nt = cliff_grid(); i = np.arange(X.shape[0] - 1)[:, None] + 0 * fmid(Y); mi = np.where(i < nt[0] - 4, np.where((np.abs(fmid(Y)) > 1.02 + .1 * n2(fmid(X), fmid(Y), 2, 1599)), 1, 0), 2); mi = np.where((i > sum(nt[:2]) + 8) & (fmid(Z) < F_BOT + .45), 0, mi); wetf = np.exp(-(Y / 1.15) ** 4); C = vcol(X, np.clip(.25 + wetf * .75, 0, 1), np.clip(.30 + .75 * n2(Y, Z, 1.6, 1600), 0, 1) * np.clip(1.15 - wetf * .6, 0, 1), np.clip(.45 + .5 * n2(Y, Z, 3, 1601), 0, 1), .5 + .4 * n2(Y, Z, .9, 1602, 1)); q = sstep(.15, .8, X)[..., None]; C = bank_col(X, Y, Z, 4.) * (1 - q) + C * q; mi = np.where((i < nt[0]) & (fmid(X) < .5), bank_mi(X, Y, Z, 4.), mi); pfield(b, X, Y, Z, C, [RPEB, EARTH, SHORE], mi, uv="box"); seam_stones(b, (0.,))
    zt = lambda x, y: top_z(np.asarray(x), np.asarray(y)); scatter(b, 34, 15801, (.2, .95, -1.1, 1.1), zt, .04, .12); g = np.random.default_rng(seed)
    for j in range(20):                                              # talus and flanking blocks
        s = -1 if j % 2 else 1; y = s * g.uniform(1.05, 2.45); r = g.uniform(.18, .50) * (.7 + .3 * abs(y) / 2.4); x = g.uniform(1.7, 3.6) if j < 14 else g.uniform(1.25, 1.7); blob(b, (x, y, F_BOT + .30 + r * .25 + (.35 if x < 1.7 else 0)), (r, r * g.uniform(.6, .95), r * g.uniform(.55, .9)), SHORE, key_seed(158, j), 4, amp=.10, freq=1.5, facet=.36, wet=.6, moss=.4)
    for j, (x, y, r) in enumerate([(1.95, -.55, .30), (2.10, .62, .26), (2.9, .15, .30), (3.35, -.7, .22), (3.5, .75, .25)]): blob(b, (x, y, F_BOT + .30), (r, r * .8, r * .8), SHORE, key_seed(159, j), 4, amp=.12, freq=1.4, facet=.30, wet=1., moss=.3)
    for j, (x, y, r) in enumerate([(.85, -1.35, .24), (.95, 1.42, .27), (.55, 1.75, .20), (.45, -1.95, .22)]): blob(b, (x, y, float(top_z(np.array([x]), np.array([y]))[0]) + r * .2), (r, r * .8, r * .62), SHORE, key_seed(160, j), 4, amp=.10, freq=1.5, facet=.34, moss=.6)
    scatter(b, 110, 15802, (2.2, 4.1, -2.2, 2.2), lambda x, y: F_BOT + .02 + .50 * sstep(.55, .95, (np.asarray(x) - 1.7) / 2.5), .03, .13, wet=1.); moss_tufts(b, 60, 15803, (.1, 1.0, -2.5, 2.5), zt, .04, .13, accept=lambda x, y: abs(y) > 1.15)
    wetline(b, S_WL, moss=.35, mask=lambda V: sstep(.9, .2, V[:, 0]) * (V[:, 2] > -1))
    H = [box_hull(0, 1.0, -F_W, -1.05, -4.3, 0), box_hull(0, 1.0, 1.05, F_W, -4.3, 0), box_hull(0, 1.0, -1.05, 1.05, -4.3, -.40), box_hull(.9, 4.2, -F_W, F_W, -4.6, -4.25)]
    return dict(buf=b, clips=tile_clips(0, None, -F_W, F_W), hulls=H, pivot="stream inlet on the centre line, z = 0 at bank grade; flow is +X, fall at x about 1.1", connections=[("upstream", (0, 0, 0), (-1, 0, 0)), ("pool_level", (3, 0, F_POOL), (1, 0, 0)), ("outlet", (4.2, 0, F_POOL), (1, 0, 0))], water_level=S_WL, notes="Companion rock for ORRA-0158: inlet matches the 3 m stream section; 3.5 m drop to a plunge pool (level -3.70, floor -4.25). 5.2 m wide, sides are open edges to bury in cliff modules.")
def ribbon(b, path, y0, hw, seed, ny=15, wob=.05, foam0=.2, foam1=.80, depth=.35, fray=.5, speed=.95):
    """Falling sheet along path (x,z) with ragged, thinning edges. Faces outward (+X / up)."""
    P = np.asarray(path, float); n = len(P); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; q = np.linspace(-1, 1, ny); S, Q = np.meshgrid(s, q, indexing="ij"); t = S / s[-1]; half = hw * (1 - fray * .35 * t) + .10 * n2(0 * S + (Q > 0) * 5., S, 1.6, seed, 3) * sstep(0, .2, t); Y = y0 + Q * half; fall = sstep(.12, .35, t)
    X = P[:, :1] + wob * fall * (n2(Y * 5, S * .9, 1., seed + 1, 3) + .4 * np.cos(Q * 1.4)) ; Z = P[:, 1:2] + 0 * Y; st = np.clip(.5 + 1.3 * n2(Y * 9, S * .55, 1., seed + 2, 3), 0, 1); C = np.stack([np.clip(depth * (1 - .6 * t) * (1 - np.abs(Q) ** 4), .02, 1), np.clip((foam0 + (foam1 - foam0) * sstep(.05, .75, t)) * (.45 + .75 * st) + .5 * np.abs(Q) ** 5 * fall, 0, 1), speed + 0 * S, .5 + 0 * S], -1)
    pfield(b, X, Y, Z, C, [WFALL], UV=np.stack([S, Y], -1))
def spill(seed):
    b = Buf(); x0 = F_LIP - .18; h = np.linspace(0, 1, 30) ** 1.5 * (S_WL - .05 - F_POOL); v = .95; fall = np.c_[x0 + .16 + v * np.sqrt(2 * h / 9.81), S_WL - .05 - h]
    X, Y = np.meshgrid(np.linspace(0, x0, 20), np.linspace(-1.5, 1.5, 49), indexing="ij"); w = sstep(0, .5, X); Z = S_WL + w * .006 * n2(X, Y, 3, 1611) - .012 * sstep(.6, 1., X / x0); Zb = top_z(X, Y); water(b, X, Y, Z, Zb, np.stack([X, Y], -1), .4 + .4 * w, .5 * sstep(.6, 1, X / x0) * sstep(0, .3, n2(X, Y, 4, 1612)), over=.05)
    lead = np.array([(x0 - .02, S_WL - .010), (x0 + .06, S_WL - .018), (x0 + .12, S_WL - .032)]); ribbon(b, np.vstack([lead, fall]), 0., 1.02, 1613, 25, .07, .15, .85, .45, .55)
    for i, (y, hw, dx, dz, hs, fr) in enumerate([(-.62, .30, .10, 0., 1.0, .9), (.48, .36, .13, .0, 1.0, .8), (.02, .22, .20, .0, 1., .9), (-1.02, .16, -.13, -.05, .86, .6), (1.04, .15, -.10, -.04, .86, .7)]): p = np.vstack([lead[1:], fall]) + (0, dz); p[:, 0] = p[:, 0] + dx * sstep(0, .5, np.linspace(0, 1, len(p))); p[:, 0] = x0 + (p[:, 0] - x0) * hs; ribbon(b, p, y, hw, 1620 + i * 7, 9, .10, .45, 1., .2, fr)
    X, Y = np.meshgrid(np.linspace(1.15, 4.2, 56), np.linspace(-2.1, 2.1, 71), indexing="ij"); cx = fall[-1, 0] + .05; d = np.hypot((X - cx) / .55, Y / 1.05); boil = np.exp(-d ** 2 * .9); e = sstep(0, .4, 4.2 - X); Z = F_POOL + e * (.045 * boil * (1 + n2(X, Y, 5, 1614)) + .012 * np.sin(np.hypot(X - cx, Y) * 15) * np.exp(-d * .7) + .006 * n2(X, Y, 3, 1615)); f = np.clip(boil * 1.15 + .38 * np.exp(-((d - 1.7) / .55) ** 2) * sstep(-.1, .3, n2(X, Y, 3.5, 1616)), 0, 1)
    bed = F_BOT + .5 * sstep(.55, .95, (X - 1.7) / 2.5) + .55 * sstep(1.75, 2.1, np.abs(Y)); water(b, X, Y, Z, bed, np.stack([X, Y], -1), .3 + .5 * boil, f, full=.5, keep_all=True)
    return dict(buf=b, pivot="stream inlet on the centre line, z = 0 at bank grade (same origin as ORRA-0158_CliffRock)", connections=[("upstream", (0, 0, 0), (-1, 0, 0)), ("water_level", (0, 0, S_WL), (1, 0, 0)), ("pool_level", (3, 0, F_POOL), (1, 0, 0))], water_level=S_WL, lod=WLOD, notes="Primary = the spill: inlet sheet, one main fall and five offset strands with ragged edges, plunge pool with a foam boil. U runs down the fall in metres, G rises to 1 at the foot. Drop 3.5 m, 2.0 m wide. Add mist and spray with Niagara in Unreal.",
        view=dict(az=-32, eye=1.65, outline=rect_outline(0, 4.19, -2.59, 2.59), ring_z=F_POOL - .03, lens=30, ground_z=F_POOL - .03), close=dict(at=(1.4, 0, -1.2), dist=4.2, az=-25, pitch=6))

R_HW, R_UP, R_DN = .45, -.20, -.62        # millrace half width, head and tail water levels
def race_floor(x): x = np.asarray(x, float); arc = .45 - np.sqrt(np.maximum(1.25 ** 2 - (x - 2.7) ** 2, .3)); return np.where(x < 1.95, -.55, np.where(x < 2.7, np.maximum(arc, -.80), -.80))
def millrace(seed):
    b = Buf(); L = 4.; hs = [.24, .22, .25, .21]; g = np.random.default_rng(seed)
    for sd in (-1, 1):
        fr = frame((0, R_HW, 0), (0, -1, 0)) if sd > 0 else frame((4, -R_HW, 0), (0, 1, 0)); wall_face(b, fr, courses(L, hs, .34, .66, key_seed(1591, sd), 0, -1.03), depth=.20, joint=.010, proud=.008, rr=.015, dome=.006, amp=.005, chips=.012, spacing=.042, moss=.35, back=False); block(b, (L - .002, .28, .98), (2, sd * (R_HW + .04 + .14), -.60), mat=GRIT, r=.004, step=.6, amp=0, seed=2, grime=.9)
        for a, c, _, _, sid in courses(L, [.12], .62, 1.05, key_seed(1592, sd), 0, -.12, True): r = np.random.default_rng(sid); block(b, (c - a - .008, .385, .125), ((a + c) / 2, sd * (R_HW + .173), -.0625 + r.uniform(-.004, .004)), np.eye(3), LIME, sid, r=.020, step=.05, amp=.005, chips=.016, moss=.3, grime=.5)
    e = np.r_[np.linspace(0, 1.95, 4), 1.95 + np.linspace(0, .75, 5)[1:], 2.7 + np.linspace(0, 1.3, 3)[1:]]
    for i in range(len(e) - 1): x0, x1 = e[i], e[i + 1]; z0, z1 = float(race_floor(x0 + 1e-4)), float(race_floor(x1 - 1e-4)); a = math.atan2(z1 - z0, x1 - x0); block(b, (math.hypot(x1 - x0, z1 - z0) - .006, .92, .12), ((x0 + x1) / 2 + math.sin(a) * .06, 0, (z0 + z1) / 2 - .06 * math.cos(a)), rot("y", -a), LIME, key_seed(1593, i), r=.010, step=.06, amp=.004, chips=.008, wet=1., moss=.35, grime=.8)
    # sluice: posts in the coping, slotted guides, three-board gate raised 0.16 m, rack and pinion lift
    for sd in (-1, 1): beam(b, (1.15, sd * .53, -.56), (1.15, sd * .53, 1.20), .15, .13, seed=key_seed(1594, sd), up=(1, 0, 0), chips=.010, amp=.002, step=(.08, .05, .05), grime=.5); beam(b, (1.02, sd * .43, -.55), (1.02, sd * .43, .95), .05, .045, seed=key_seed(1595, sd), up=(1, 0, 0), amp=.001); beam(b, (1.15, sd * .56, .02), (1.62, sd * .56, .02 + .02), .10, .10, seed=key_seed(1596, sd), chips=.008); beam(b, (1.17, sd * .56, .62), (1.55, sd * .56, .05), .075, .075, seed=key_seed(1597, sd), chips=.006)
    beam(b, (1.15, -.78, 1.25), (1.15, .78, 1.25), .17, .14, seed=1598, chips=.014, amp=.003, step=(.08, .05, .05)); gz = -.55 + .16
    for k in range(3): beam(b, (1.085, -.44, gz + .10 + k * .195), (1.085, .44, gz + .10 + k * .195), .042, .188, seed=key_seed(1599, k), step=(.07, .04, .04), amp=.0025, chips=.006, wet=.9 if k < 2 else .4, moss=.25, grime=.7)
    [beam(b, (1.052, y, gz + .02), (1.052, y, gz + .60), .022, .07, seed=key_seed(1600, y), up=(0, 1, 0), amp=.001) for y in (-.27, .27)]; block(b, (1.55 - gz - .3, .016, .055), (1.052, 0, (gz + .3 + 1.55) / 2), rot("y", math.pi / 2), IRON, 1601, r=.004, step=.04, amp=.0008, grime=.7)
    for k in range(19): block(b, (.020, .030, .018), (1.052 - .034, 0, .86 + k * .036), np.eye(3), IRON, key_seed(1602, k), r=.003, step=.03, amp=0, grime=.8)
    tube(b, [(1.0, -.24, 1.375), (1.0, .34, 1.375)], .017, IRON, 12, 1603, grime=.6); [block(b, (.10, .05, .13), (1.03, y, 1.365), np.eye(3), IRON, key_seed(1604, y), r=.008, step=.03, amp=.001, grime=.7) for y in (-.18, .18)]; tube(b, [(1.0, -.026, 1.375), (1.0, .026, 1.375)], .046, IRON, 16, 1605, grime=.7); th = np.linspace(0, 2 * np.pi, 28, endpoint=False); tube(b, np.stack([1.0 + .19 * np.cos(th), 0 * th + .335, 1.375 + .19 * np.sin(th)], 1), .013, IRON, 9, 1606, closed=True, grime=.5); [tube(b, [(1.0, .335, 1.375), (1.0 + .19 * math.cos(a), .335, 1.375 + .19 * math.sin(a))], .009, IRON, 8, 1607 + i, grime=.6) for i, a in enumerate(np.arange(5) * 2 * np.pi / 5 + .3)]
    for k in range(3): beam(b, (.36 + k * .215, -.80, .032), (.36 + k * .215, .80, .032), .205, .045, seed=key_seed(1608, k), step=(.08, .05, .04), amp=.002, chips=.006, bow=.006, grime=.5)                              # service planks upstream of the gate
    for sd in (-1, 1):                                               # axle bearings: stone block, timber cheek, iron half shell
        y = sd * .665; block(b, (.62, .34, .27), (2.7, y, .135), np.eye(3), LIME, key_seed(1609, sd), r=.022, step=.045, amp=.005, chips=.016, moss=.25); block(b, (.46, .24, .085), (2.7, y, .312), np.eye(3), TIMBER, key_seed(1610, sd), r=.008, step=.05, amp=.002, chips=.008, grime=.8); a = np.linspace(np.pi, 2 * np.pi, 19); lp = np.concatenate([np.c_[.063 * np.cos(a), .063 * np.sin(a)], np.c_[.100 * np.cos(a[::-1]), .100 * np.sin(a[::-1])]]); X, Y = np.meshgrid(lp[:, 0], np.linspace(-.095, .095, 5), indexing="ij"); pfield(b, 2.7 + X, y + Y, .45 + np.repeat(lp[:, 1:], 5, 1), vcol(X, .1, 0., .85), [IRON], uv="box", wrap=True)
        for e_ in (-1, 1): A, Q = np.meshgrid(a, np.array([.063, .0815, .100])[::e_], indexing="ij"); pfield(b, 2.7 + Q * np.cos(A), y + 0 * A + e_ * .095, .45 + Q * np.sin(A), vcol(A, .1, 0., .85), [IRON], uv="box")
        [block(b, (.09, .20, .035), (2.7 + s * .15, y, .372), np.eye(3), IRON, key_seed(1612, sd, s), r=.005, step=.04, amp=.001, grime=.7) for s in (-1, 1)]; [tube(b, [(2.7 + s * .165, y + q, .38), (2.7 + s * .165, y + q, .415)], .014, IRON, 6, 1, grime=.8) for s in (-1, 1) for q in (-.06, .06)]
    def paint(V, C):
        wl = np.where(V[:, 0] < 1.1, R_UP, np.where(V[:, 0] < 1.9, -.40, R_DN)); n = pn(V[:, 0], V[:, 1], 4., 3., 1613, 2, V[:, 2] * 3); ins = np.abs(V[:, 1]) < .56; w = sstep(wl + .14, wl, V[:, 2] + .08 * n) * ins; return C + np.stack([w, .55 * np.exp(-((V[:, 2] - wl - .03 + .05 * n) / .08) ** 2) * ins, 0 * n, 0 * n], 1)
    b.paint(paint); H = [box_hull(0, 4, sd * .45 if sd > 0 else -.84, .84 if sd > 0 else -.45, -1.1, 0) for sd in (-1, 1)] + [box_hull(0, 1.95, -.45, .45, -1.1, -.55), box_hull(1.95, 4, -.45, .45, -1.1, -.80)] + [box_hull(2.39, 3.01, sd * .665 - .17, sd * .665 + .17, 0, .40) for sd in (-1, 1)] + [box_hull(1.08, 1.22, sd * .53 - .075, sd * .53 + .075, 0, 1.2) for sd in (-1, 1)] + [box_hull(1.06, 1.11, -.45, .45, gz, .2), box_hull(1.0, 1.24, -.78, .78, 1.18, 1.56), box_hull(.25, .90, -.8, .8, 0, .055)]
    return dict(buf=b, clips=tile_clips(0, 4, cap=False), hulls=H, module=(4, 0, 0), pivot="upstream end on the channel centre line, z = 0 at the coping; flow is +X", connections=[("upstream", (0, 0, 0), (-1, 0, 0)), ("downstream", (4, 0, 0), (1, 0, 0)), ("wheel_axle", (2.7, 0, .45), (0, 1, 0)), ("water_level", (0, 0, R_UP), (1, 0, 0)), ("tail_level", (4, 0, R_DN), (1, 0, 0))], water_level=R_UP,
        notes="No wheel included. Clear width 0.90 m, head water -0.20, tail water -0.62. Bearings take an axle of 0.06 m radius at (2.7, z = 0.45), wheel up to 2.4 m diameter and 0.80 m wide (5 cm clearance over the curved breast). Floor drops from -0.55 to -0.80, so two of these do not chain directly; masonry courses do line up. Gate is one mesh with the frame: split it if it should move.", view=dict(az=-24, eye=1.75), close=dict(at=(2.2, 0, .2), dist=2.9, az=-50, pitch=28))
def millrace_water(seed):
    b = Buf(); ys = np.linspace(-.455, .455, 17); X, Y = np.meshgrid(np.linspace(0, 1.075, 24), ys, indexing="ij"); Z = R_UP + .004 * n2(X, Y, 4, 1621) * sstep(0, .3, X); e = sstep(.40, .455, np.abs(Y)); pfield(b, X, Y, Z, np.stack([.75 + 0 * X, np.clip(.45 * e + .5 * sstep(.98, 1.07, X), 0, 1), .3 + 0 * X, .5 + 0 * X], -1), [WSURF], UV=np.stack([X, Y + .5], -1))
    x = np.r_[np.linspace(1.09, 2.7, 34), np.linspace(2.76, 4., 24)]; zl = np.interp(x, [1.09, 1.25, 1.6, 1.95, 2.2, 2.45, 2.7, 2.95, 3.3, 4.], [-.40, -.405, -.42, -.44, -.53, -.61, -.655, -.625, R_DN, R_DN]); X, Y = np.meshgrid(x, ys, indexing="ij"); Z = np.repeat(zl[:, None], 17, 1) + (.012 * np.exp(-((X - 2.95) / .3) ** 2) + .006) * n2(X, Y, 7, 1622) * sstep(4, 3.7, X); f = np.clip(.75 * np.exp(-((X - 1.12) / .16) ** 2) + .75 * np.exp(-((X - 2.95) / .32) ** 2) * (.6 + n2(X, Y, 5, 1623)) + .3 * sstep(1.9, 2.4, X) * sstep(3.6, 2.9, X) + .4 * sstep(.40, .455, np.abs(Y)), 0, 1); pfield(b, X, Y, Z, np.stack([.3 + 0 * X, f, np.interp(X, [1.1, 2.7, 3.4, 4], [.8, 1, .5, .4]), .5 + 0 * X], -1), [WSURF], UV=np.stack([X, Y + .5], -1))
    return dict(buf=b, module=(4, 0, 0), pivot="same origin as ORRA-0159_MillraceSection", connections=[("water_level", (0, 0, R_UP), (1, 0, 0)), ("tail_level", (4, 0, R_DN), (1, 0, 0))], notes="Head pond, jet under the gate and tail race.", lod=WLOD, water_level=R_UP)

W_UP, W_DN = -.18, -1.12
WEIR = [(.30, -.62, -.30, .34), (-.60, -1.22, -.60, .34), (-1.20, -1.84, -.88, .34), (-1.82, -2.42, -1.10, .30)]      # y back, y front, top z, thickness
def weir(seed):
    b = Buf(); X, Y = np.meshgrid(np.linspace(0, 4, 81), np.linspace(.18, 1.4, 25), indexing="ij"); up = lambda x, y: np.interp(y, [.18, .4, 1.4], [-.42, -.48, -.62]) + .045 * pn(x, y, 4., 1.2, 1631); pfield(b, X, Y, up(X, Y), vcol(X, 1., .2, .4 + .3 * pn(X, Y, 4., 3., 1632)), [RPEB]); zu = lambda x, y: up(np.asarray(x), np.asarray(y)); zd = lambda x, y: np.interp(np.asarray(y), [-3.4, -2.6, -2.3], [-1.55, -1.46, -1.30]) + .05 * pn(x, y, 4., 1.2, 1633); X, Y = np.meshgrid(np.linspace(0, 4, 81), np.linspace(-3.4, -2.3, 23), indexing="ij"); pfield(b, X, Y, zd(X, Y), vcol(X, 1., .15, .4), [RPEB])
    for k, (y1, y0, z, h) in enumerate(WEIR):
        rows = ((y0, y1),) if k else ((-.62, -.10), (-.10, .30))
        for j, (a0, a1) in enumerate(rows):
            for a, c, _, _, sid in courses(4., [1.], *((.62, 1.15) if k else (.55, .95)), key_seed(1634, k, j), 0, 0, True): r = np.random.default_rng(sid); fj = r.uniform(-.085, .035); block(b, (c - a - .012, a1 - a0 - .008 - fj, h), ((a + c) / 2, (a0 + a1) / 2 + fj / 2, z - h / 2 + r.uniform(-.028, .024)), rot("x", r.uniform(-.01, .045)) @ rot("y", r.uniform(-.020, .020)) @ rot("z", r.uniform(-.020, .020)), LIME if r.random() < .8 else SHORE, sid, r=.060 if (k == 0 and j == 0) else .045, step=.050, amp=.018, freq=5., chips=.045, wet=.9, moss=.45, grime=.6)
    prism(b, rect(0, 4, -.5, 0), (np.array([0, -.30, -.40]), np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float).T @ np.eye(3) if False else frame((0, 0, 0), (0, -1, 0))[1]), .3, GRIT, 3, wet=1., grime=1.); scatter(b, 30, 16001, (0, 4, .45, 1.3), zu, .04, .12, periodic=(4., None), wet=1.); g = np.random.default_rng(1635)
    for i in range(17): x = (i + g.uniform(.2, .8)) * 4 / 17; y = g.uniform(-3.0, -2.55); r = g.uniform(.13, .27); [blob(b, (x + o, y, float(zd(np.array([x]), np.array([y]))[0]) + r * .22), (r, r * .8, r * .7), SHORE, key_seed(1636, i), 4, amp=.10, freq=1.4, facet=.26, wet=1., moss=.35) for o in ((0,) + ((4.,) if x < .35 else ()) + ((-4.,) if x > 3.65 else ()))]
    [blob(b, (x, y, W_DN - .16), (r, r * .8, r * .85), SHORE, key_seed(1640, i), 4, amp=.11, freq=1.4, facet=.30, wet=.9, moss=.5) for i, (x, y, r) in enumerate([(.62, -2.78, .27), (1.55, -2.98, .22), (2.7, -2.72, .30), (3.42, -3.0, .24)])]; scatter(b, 80, 16002, (0, 4, -3.35, -2.4), zd, .03, .10, periodic=(4., None), wet=1.); b.paint(lambda V, C: C + np.stack([0 * V[:, 0], .35 * np.clip(pn(V[:, 0], V[:, 1], 4., 2., 1637, 2, V[:, 2] * 2) + .15, 0, 1), 0 * V[:, 0], 0 * V[:, 0]], 1)); H = [box_hull(0, 4, y0, y1, z - .5, z) for y1, y0, z, h in WEIR] + [box_hull(0, 4, .3, 1.4, -.9, -.5), box_hull(0, 4, -3.4, -2.42, -1.9, -1.46)]
    return dict(buf=b, clips=tile_clips(0, 4), hulls=H, module=(4, 0, 0), tiles=("x",), pivot="start of the crest line (x = 0, y = 0), z = 0 at bank grade; water flows towards -Y", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (4, 0, 0), (1, 0, 0)), ("water_level", (0, 1.4, W_UP), (0, -1, 0)), ("tail_level", (0, -3.4, W_DN), (0, -1, 0))], water_level=W_UP,
        notes="4 m of crest, 4.8 m along the flow. Crest -0.30, head water -0.18 (stream level), four rough courses down to tail water -1.12, rock toe. Chain in X for any river width; close the ends with banks or walls.", view=dict(az=-62, eye=1.65, outline=rect_outline(0, 4, -3.39, 1.39), ring_z=W_DN - .012, ground_z=W_DN - .012), close=dict(at=(2, -1.0, -.6), dist=2.6, az=-70, pitch=24))
def weir_water(seed):
    b = Buf(); P = [(1.4, W_UP, .0), (1.1, W_UP, .0), (.8, W_UP, .0), (.5, W_UP - .002, .0), (.25, W_UP - .008, .0), (.0, W_UP - .022, .0), (-.25, W_UP - .045, .02), (-.45, W_UP - .066, .05), (-.60, W_UP - .085, .18)]
    for k in range(1, 4): y1, y0, z, h = WEIR[k]; zp = WEIR[k - 1][2]; P += [(WEIR[k - 1][1] - .045, zp + .015, .42), (WEIR[k - 1][1] - .085, (zp + z) / 2 + .02, .58), (WEIR[k - 1][1] - .115, z + .075, .96), (WEIR[k - 1][1] - .20, z + .085, .72), (WEIR[k - 1][1] - .31, z + .075, .22), (y0 + .22, z + .055, .07), (y0 + .06, z + .045, .06)]
    P += [(-2.46, -1.07, .65), (-2.52, -1.10, .97), (-2.68, -1.10, .78), (-2.9, W_DN, .34), (-3.15, W_DN, .14), (-3.4, W_DN, .05)]; P = np.array(P); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P[:, :2], axis=0).T))]; q = np.linspace(0, s[-1], 100); xs = np.linspace(0, 4, 49); Q, X = np.meshgrid(q, xs, indexing="ij"); col_ = lambda c: np.interp(Q, s, P[:, c]); Y, Z, f = col_(0), col_(1), col_(2); act = sstep(.8, .2, Y) * sstep(-3.3, -2.8, Y); n = pn(X, Q, 4., 2.2, 1638); Y = Y + act * .035 * n; Z = Z + act * .020 * pn(X, Q, 4., 5., 1639); C = np.stack([np.where(Y > .2, .55, np.where(Y < -2.6, .6, .15)), np.clip(f * (.92 + .75 * n), 0, 1), np.clip(.35 + f * .6, 0, 1), .5 + 0 * X], -1)
    pfield(b, Y * 0 + X, Y, Z, C, [WSURF, WFALL], np.abs(np.diff(Z, axis=0)[:, 1:]) > .55 * np.abs(np.diff(Y, axis=0)[:, 1:]), UV=np.stack([Q, X], -1)); return dict(buf=b, module=(4, 0, 0), tiles=("x",), pivot="same origin as ORRA-0160_WeirCrest", connections=[("water_level", (0, 1.4, W_UP), (0, -1, 0)), ("tail_level", (0, -3.4, W_DN), (0, -1, 0))], notes="One continuous sheet from head water -0.18 over the steps to tail water -1.12. U runs along the flow (-Y).", lod=WLOD, water_level=W_UP)

def ASSETS(B, pair):
    pair(141, "StreamBedStraight", "Shallow stream bed mesh", stream_bed, "StreamBed_WaterSurface", stream_water)
    pair(142, "RiverBend45", "Meandering river bend mesh", river_bend, "RiverBend45_WaterSurface", bend_water)
    pair(143, "RockLinedDitch", "Rock-lined drainage ditch", ditch, "Ditch_WaterSurface", ditch_water)
    pair(144, "OrnamentalPondBasin", "Small ornamental pond basin", pond, "Pond_WaterSurface", pond_water)
    pair(145, "CisternPoolSurface", "Village cistern pool surface", cistern_water, "CisternBasin", cistern_basin)
    B.add(146, "HarborWaterEdge", "Harbor water plane with edge mask", CAT, harbor); B.add(146, "HarborWaterOpen", "Harbor water plane with edge mask", CAT, harbor, role="alternate", edge=False)
    pair(147, "TidalPoolRim", "Tidal pool rock rim", tidepool, "TidalPool_WaterSurface", tidepool_water)
    B.add(148, "FoamEdgeDecalCard", "Foam edge decal proxy", CAT, foam_card)
    pair(149, "WetShoreSand", "Wet shoreline sand strip", wetsand, "WetShoreSand_WaterSurface", shore_water)
    pair(150, "FloodedPath", "Shallow flooded path patch", flooded_path, "FloodedPath_WaterSurface", flood_water)
    B.add(151, "PuddleRipplePlane", "Puddle ripple plane", CAT, puddle)
    pair(152, "RunoffChute", "Rainwater runoff channel", chute, "RunoffChute_WaterSurface", chute_water)
    pair(153, "SpringSurround", "Stone spring emergence surround", spring, "SpringSurround_WaterSurface", spring_water)
    pair(154, "RiverFordStones", "River ford stone cluster", ford, "RiverFord_WaterSurface", ford_water)
    pair(155, "ReedMarshEdge", "Reed-fringed marsh edge", marsh, "ReedMarsh_WaterSurface", marsh_water)
    B.add(156, "StreamGravelBed", "Stream gravel sediment bed", CAT, gravel_bed)
    pair(157, "CanalEdge", "Weathered canal retaining edge", canal_edge, "CanalEdge_WaterSurface", canal_water)
    pair(158, "WaterfallSpill", "Waterfall cliff spill mesh", spill, "CliffRock", cliff)
    pair(159, "MillraceSection", "Waterwheel millrace section", millrace, "Millrace_WaterSurface", millrace_water)
    pair(160, "WeirCrest", "Stone weir crest module", weir, "WeirCrest_WaterSurface", weir_water)

# =====================================================================================
# WATER PREVIEW MATERIAL, BATCH DRIVER
# =====================================================================================
import orra_core as _core
_core_get_material = _core.get_material
def get_material_w(name, texdir):
    """Preview stand-in for the Unreal water material: Fresnel mix of a depth-tinted transparent layer and a glossy layer, foam from G."""
    if name not in WATERS: return _core_get_material(name, texdir)
    m = bpy.data.materials.get(name)
    if m: return m
    ensure_water_maps(texdir); m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes, nt.links; N.clear(); m.diffuse_color = (.05, .12, .12, 1)
    def img(f): n = N.new("ShaderNodeTexImage"); n.image = bpy.data.images.load(os.path.join(texdir, f), check_existing=True); n.image.colorspace_settings.name = "Non-Color"; return n
    vc = N.new("ShaderNodeVertexColor"); vc.layer_name = "Col"; sp = N.new("ShaderNodeSeparateColor"); L.new(vc.outputs[0], sp.inputs[0]); dep, foam, _ = sp.outputs
    nm = img("T_BM_WaterRipple_N.png"); s2 = N.new("ShaderNodeSeparateColor"); L.new(nm.outputs[0], s2.inputs[0]); inv = N.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1; L.new(s2.outputs[1], inv.inputs[1]); cc = N.new("ShaderNodeCombineColor"); L.new(s2.outputs[0], cc.inputs[0]); L.new(inv.outputs[0], cc.inputs[1]); L.new(s2.outputs[2], cc.inputs[2]); nn = N.new("ShaderNodeNormalMap"); nn.inputs[0].default_value = .40; L.new(cc.outputs[0], nn.inputs["Color"])
    rp = N.new("ShaderNodeValToRGB"); L.new(dep, rp.inputs[0]); e = rp.color_ramp.elements; e[0].position, e[0].color = 0., (.97, .975, .95, 1); e[1].position, e[1].color = 1., (.60, .70, .64, 1); x = e.new(.4); x.color = (.86, .91, .86, 1)
    tr = N.new("ShaderNodeBsdfTransparent"); L.new(rp.outputs[0], tr.inputs[0]); gl = N.new("ShaderNodeBsdfGlossy"); gl.inputs["Roughness"].default_value = .05; L.new(nn.outputs[0], gl.inputs["Normal"]); fr = N.new("ShaderNodeFresnel"); fr.inputs[0].default_value = 1.333; L.new(nn.outputs[0], fr.inputs["Normal"]); m1 = N.new("ShaderNodeMixShader"); L.new(fr.outputs[0], m1.inputs[0]); L.new(tr.outputs[0], m1.inputs[1]); L.new(gl.outputs[0], m1.inputs[2])
    fm = img("T_BM_WaterfallStreaks_M.png" if name == WFALL else "T_BM_WaterFoam_M.png"); fall = name == WFALL; op = lambda o_, x, y, z_=0.: (lambda q: ([L.new(v_, q.inputs[i_]) if hasattr(v_, "is_linked") else setattr(q.inputs[i_], "default_value", v_) for i_, v_ in enumerate((x, y, z_))], setattr(q, "operation", o_), q.outputs[0])[-1])(N.new("ShaderNodeMath"))
    if not fall: tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (.5, .5, .5); L.new(tc.outputs["UV"], mp.inputs[0]); L.new(mp.outputs[0], fm.inputs[0])      # foam tile is 2 m
    mr = N.new("ShaderNodeMapRange"); mr.interpolation_type = "SMOOTHSTEP"; L.new(fm.outputs[0], mr.inputs[0]); e0 = op("SUBTRACT", 1., foam); L.new(e0, mr.inputs[1]); L.new(op("ADD", e0, .6 if fall else .22), mr.inputs[2]); q = op("MULTIPLY", mr.outputs[0], .70 if fall else .92); a = N.new("ShaderNodeMath"); a.operation = "MULTIPLY_ADD"; L.new(foam, a.inputs[0]); a.inputs[1].default_value = .18 if fall else 0.; L.new(q, a.inputs[2]); a.use_clamp = True
    if name == WPUD:                             # G fades the film out at the rim
        cl = N.new("ShaderNodeBsdfTransparent"); m2 = N.new("ShaderNodeMixShader"); L.new(foam, m2.inputs[0]); L.new(m1.outputs[0], m2.inputs[1]); L.new(cl.outputs[0], m2.inputs[2]); o = N.new("ShaderNodeOutputMaterial"); L.new(m2.outputs[0], o.inputs[0]); return m
    df = N.new("ShaderNodeBsdfDiffuse"); df.inputs[0].default_value = (.72, .73, .70, 1); m2 = N.new("ShaderNodeMixShader"); L.new(a.outputs[0], m2.inputs[0]); L.new(m1.outputs[0], m2.inputs[1]); L.new(df.outputs[0], m2.inputs[2]); o = N.new("ShaderNodeOutputMaterial"); L.new(m2.outputs[0], o.inputs[0]); return m
_core.get_material = get_material_w

def ground_ring(outline, z=-.004, far=60.):
    """Preview ground at bank grade with a hole for the module, so channels are seen from the bank."""
    P = np.asarray(outline, float); m = 6 if callable(z) else 1; P = np.concatenate([P + (np.roll(P, -1, 0) - P) * k / m for k in range(m)], 1).reshape(-1, 2); c = P.mean(0); d = P - c; d = d / np.linalg.norm(d, axis=1)[:, None]; n = len(P); zf = z if callable(z) else lambda x, y: np.full(len(x), z); R = (0, .3, .8, 1.6, 3, 5, 9, 16, 30, far) if callable(z) else (0, far)
    V = np.vstack([np.c_[P + d * r, zf(*(P + d * r).T)] for r in R]); i = np.arange(n); j = (i + 1) % n; F = np.concatenate([np.stack([i, i + n, j + n, j], 1) + k * n for k in range(len(R) - 1)])
    me = bpy.data.meshes.new("PV_Ring"); me.from_pydata(V.tolist(), [], F.tolist()); me.polygons.foreach_set("use_smooth", np.ones(len(F), bool)); me.materials.append(bpy.data.materials["PV_Grey"]); o = bpy.data.objects.new("PV_Ring", me); bpy.context.scene.collection.objects.link(o); return o

def rect_outline(x0, x1, y0, y1, n=12): t = np.linspace(0, 1, n, endpoint=False); return np.concatenate([np.c_[x0 + (x1 - x0) * t, 0 * t + y0], np.c_[0 * t + x1, y0 + (y1 - y0) * t], np.c_[x1 - (x1 - x0) * t, 0 * t + y1], np.c_[0 * t + x0, y1 - (y1 - y0) * t]])

class WaterBatch(Batch):
    pairs = {}                                   # primary desc -> companion desc shown with it in previews
    def write(s, entries, partial):
        for e in entries:
            d = s.info.get(e["name"], {})
            if "water_level" in d: e["water_level_m"] = d["water_level"]
            if e["role"] == "companion": e["files"]["preview"] = f"previews/{e['asset_id']}_{next(k for k, v in s.pairs.items() if v == e['name'].split('_', 1)[1])}.png"      # shown together with its primary
        super().write(entries, partial); W = {"N": "textures/T_BM_WaterRipple_N.png", "FOAM": "textures/T_BM_WaterFoam_M.png", "EDGE": "textures/T_BM_HarborEdgeMask_M.png"}
        for m in s.manifest["materials"]:
            if m["name"] == WSURF: m.update(kind="water", texture_px=1024, textures={}, shader_maps=W, notes="Water shader, see README. N = DirectX ripple normal (1 m tile), FOAM = linear foam height, 2 m tile, sample at UV0 x 0.5, threshold at 1 - G, EDGE = harbour edge mask for ORRA-0146 (8 m, UV0 / 8). No base colour map.")
            if m["name"] == WFALL: m.update(kind="water", texture_px=1024, textures={}, shader_maps=dict(N=W["N"], FOAM="textures/T_BM_WaterfallStreaks_M.png"), notes="Falling water: streak height, U runs down the fall (2 m tile), threshold at 1 - G. Pan along +U. Ripple normal at UV0 x 2.")
            if m["name"] == WPUD: m.update(kind="water", texture_px=1024, textures={}, shader_maps=dict(N=W["N"]), notes="Thin translucent film. Opacity = 1 - vertex G (G = rim mask here, not foam).")
            if m["name"] == FOAM: m.update(texture_size_px=[2048, 512], tile_size_m=4., notes="Decal / masked card, 4.0 x 1.2 m, tileable in U only. BC carries opacity in alpha (sRGB on); N DirectX; ORM linear.")
        s.manifest["water_vertex_color"] = dict(name="Col", applies_to=list(WATERS), R="depth, 0 = shoreline, 1 = about 0.45 m or more", G="foam / edge mask", B="flow speed 0..1", A="unused (0.5)"); json.dump(s.manifest, open(f"{s.out}/manifest.json", "w", encoding="utf-8"), indent=1)
    def run(s):
        s.info = {}; pv, cu = s.a.previews, s.a.closeups; s.a.previews = s.a.closeups = False
        for it in s.items:
            def wrap(fn, it=it):
                def f(seed, **k): d = fn(seed, **k); s.info[f"{catalog_ids(it['num'])[0]}_{it['desc']}"] = d; return d
                return f
            it["fn"] = wrap(it["fn"])
        ensure_water_maps(f"{s.out}/textures"); objs = super().run()
        if pv or cu:
            lowres = s.a.samples < 12; setup_render(w=640 if lowres else 960, h=400 if lowres else 600, samples=s.a.samples, threads=s.a.threads); order = [f"{catalog_ids(i['num'])[0]}_{i['desc']}" for i in s.items]
            for nm in order:
                if nm not in objs or nm.split("_", 1)[1] in s.pairs.values(): continue
                d = s.info[nm]; o = objs[nm]; mate = objs.get(f"{nm.split('_')[0]}_{s.pairs.get(nm.split('_', 1)[1], '-')}"); o.location = (0, 0, 0); grp = [o]
                if mate: mate.location = (0, 0, 0); grp.append(mate)
                lo, hi = np.min([np.array(q.bound_box).min(0) for q in grp], 0), np.max([np.array(q.bound_box).max(0) for q in grp], 0); v = dict(d.get("view", {})); ring = None; bpy.context.view_layer.update()
                ol = v.pop("outline", d.get("outline")); rz = d.get("ring_z", v.pop("ring_z", -.004))
                if v.pop("ring", True): ring = ground_ring(rect_outline(lo[0] + .005, hi[0] - .005, lo[1] + .005, hi[1] - .005) if ol is None else ol, rz); grp.append(ring)
                gz = v.pop("ground_z", (rz if callable(rz) else 0.) if ring else lo[2]); stage = []
                for k, at in d.get("stage", ()):
                    if k in objs: q = bpy.data.objects.new("PV_Stage", objs[k].data); q.location = at; bpy.context.scene.collection.objects.link(q); stage.append(q)
                if "bed_z" in d: q = ground_ring(rect_outline(-.01, .01, -.01, .01), d["bed_z"]); q.data.materials.clear(); m = bpy.data.materials.new("PV_Bed"); m.use_nodes = True; m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.035, .045, .040, 1); q.data.materials.append(m); stage.append(q)
                grp += stage
                if pv: shot(grp, f"{s.out}/previews/{nm}.png", lo, hi, gz, lo[2] - .02 if ring else gz, **v); print("preview", nm, flush=True)
                if cu: closeup2(grp, f"{s.out}/previews/{nm}_detail.png", (lo, hi), **d.get("close", {}))
                for q in stage: bpy.data.objects.remove(q)
                o.location = (0, 0, 500)
                if mate: mate.location = (0, 0, 500)
                if ring: bpy.data.objects.remove(ring)
            ps = [f"{s.out}/previews/{e['name']}.png" for e in s.manifest["assets"] if e["role"] != "companion"]; ps = [p for p in ps if os.path.exists(p)]; contact_sheet(ps, f"{s.out}/previews/_contact_sheet.png")
        return objs

def shot(objs, path, lo, hi, gz, under, az=-125., dist=None, eye=1.65, fig=None, cube=None, lens=30, refs=True, grnd=True):
    """Eye-level preview: camera `eye` metres above local ground, 1.75 m figure and 1 m cube placed beside the asset (fig / cube = explicit x, y)."""
    s = bpy.context.scene; show = {o.name for o in objs}; c, e = (lo + hi) / 2, hi - lo; a = math.radians(az); d = np.array([math.cos(a), math.sin(a)]); side = np.array([-d[1], d[0]]); w = abs(e[0] / 2 * side[0]) + abs(e[1] / 2 * side[1]); dep = abs(e[0] / 2 * d[0]) + abs(e[1] / 2 * d[1])
    for o in s.objects:
        if o.type == "MESH": o.hide_render = not (o.name in show or (grnd and o.name == "PV_Ground") or (refs and o.name in ("PV_Figure", "PV_Cube1m")))
    bpy.data.objects["PV_Ground"].location = (c[0], c[1], under); G = gz if callable(gz) else (lambda x, y: gz); far = c[:2] - d * dep * .55; f = far + side * (w * .75 + .5) if fig is None else np.array(fig, float); q = far - side * (w * .75 + .9) if cube is None else np.array(cube, float)
    bpy.data.objects["PV_Figure"].location = (f[0], f[1], float(G(f[0], f[1])) if len(f) < 3 else f[2]); u = bpy.data.objects["PV_Cube1m"]; u.location = (q[0], q[1], float(G(q[0], q[1])) if len(q) < 3 else q[2]); u.rotation_euler = (0, 0, a + .35)
    cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; hw = 18. / lens * .93; hh = hw * s.render.resolution_y / s.render.resolution_x; P = [(x, y, z) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2] if callable(gz) else max(lo[2], gz - .2), hi[2])]
    if refs: z0 = float(G(f[0], f[1])) if len(f) < 3 else f[2]; P += [(f[0] + side[0] * k, f[1] + side[1] * k, z0 + z) for k in (-.25, .25) for z in (0., 1.76)]
    P = np.array(P); q = dep + .6 if dist is None else dist
    while True:                                  # step back until the asset and the whole figure fit the frame
        C = np.array([c[0] + d[0] * q, c[1] + d[1] * q, 0.]); C[2] = float(G(C[0], C[1])) + eye; r = P - C; f0 = -r[:, :2] @ d; l0 = r[:, :2] @ side
        if f0.min() > .35:
            yaw = np.arctan2(l0, f0); pit = np.arctan2(r[:, 2], np.hypot(l0, f0)); ym, pm = (yaw.min() + yaw.max()) / 2, (pit.min() + pit.max()) / 2; F = -d * math.cos(ym) + side * math.sin(ym); F = np.array([*(F * math.cos(pm)), math.sin(pm)]); Rr = np.array([-F[1], F[0], 0]) / math.hypot(F[0], F[1]); U = np.cross(Rr, F) * -1; U = U if U[2] > 0 else -U; w_ = r @ F
            if (np.abs(r @ Rr) / w_).max() < hw and (np.abs(r @ U) / w_).max() < hh: break
        q += .1
    cam.location = C; cam.rotation_euler = Vector(F).to_track_quat("-Z", "Y").to_euler(); s.render.filepath = path; bpy.ops.render.render(write_still=True)

def closeup2(objs, path, bounds, az=-125., dist=1.5, pitch=32., at=None, lens=40):
    s = bpy.context.scene; show = {o.name for o in objs}
    for o in s.objects:
        if o.type == "MESH": o.hide_render = o.name not in show
    lo, hi = bounds; t = Vector((*(lo + hi)[:2] / 2, hi[2]) if at is None else at); a, e = math.radians(az), math.radians(pitch); cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.location = t + Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))) * dist
    cam.rotation_euler = (t - cam.location).to_track_quat("-Z", "Y").to_euler(); s.render.filepath = path; bpy.ops.render.render(write_still=True)

import orra_core, orra_dock, dock_list
orra_dock.named(orra_core, dock_list.PARTS)          # parts that hung in the air (named one by one in dock_list.py)
def main():
    B = WaterBatch("Batch_003", "Water, shore and wet ground", __file__); W = dict(role="companion")
    def pair(num, desc, name, fn, desc2=None, fn2=None, desc2_name=None, **k):
        B.add(num, desc, name, CAT, fn, **k)
        if fn2: B.add(num, desc2, name, CAT, fn2, role="companion"); B.pairs[desc] = desc2
    ASSETS(B, pair); import cut_caps; cut_caps.wrap(B, ("RunoffChute", "CanalEdge", "MillraceSection", "WeirCrest"))
    B.run()

if __name__ == "__main__": main()
