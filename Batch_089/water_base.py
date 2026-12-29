"""Water toolbox: bed textures, stream cross-section, water sheets with depth and foam in the vertex colour, falling water, reeds.
Same functions, seeds and textures as Batch_003, so the narrow and wide pieces fit the first water set."""
import geo_base as G
from way_base import *
import orra_core as core
from orra_core import fbm, worley, sstep, ramp, mix, col, warp, finish, register_material, noise3, fbm3, pnoise_xy, write_png, pebble_layer
import json, math, os

def obs(fn):
    """Stones that stand in the water of the bed fn: (x, y, sx, sy) each. The bed is built first if this run has not made it yet (its stones do not depend on the seed)."""
    if not hasattr(fn, "obs"): fn(1)
    return fn.obs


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
    b.V.append(v); b.F.append(np.where(f >= 0, f + b.n, -1)); b.U.append(np.asarray(u, float)); b.C.append(np.clip(np.broadcast_to(np.asarray(c, float), (len(v), 4)).copy(), 0, 1)); b.M.append(rm[mi]); b.n += len(v)
    if hasattr(b, "W"): b.N.append(np.full((len(v), 3), np.nan)); b.W.append(np.zeros((len(v), 2)))
    return b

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
    """Damp and algae band around a waterline: below wl it is wet, above it only damp (a fully wet bank, value 1, gleams like ice in low sun), fading out `up` metres above it. Noise is periodic along the module."""
    def fn(V, C):
        s, lat = (V[:, 0] - x0, V[:, 1]) if smap is None else smap(V); nz = pn(s, lat, L, 5, seed, 1, V[:, 2] * 5) * .04 if L else noise3(V * 5, seed) * .04; zw = V[:, 2] + nz; w = .30 * sstep(wl + up, wl + .01, zw) + .42 * sstep(wl + .005, wl - .05, zw); C0, C = C, C.copy(); C[:, 0] = np.maximum(C[:, 0], w)
        C[:, 1] = np.clip(C[:, 1] + moss * np.exp(-((V[:, 2] + nz - wl - .02) / .07) ** 2), 0, 1); return C if mask is None else C0 + (C - C0) * mask(V)[:, None]
    return b.paint(fn)

def water(b, X, Y, Z, bed, UV, speed=.3, foam=0., full=.45, keep_all=False, wrap=False, over=.035, rim=.42):
    """Water sheet. Vertex colour: R = depth / `full` m (0..1), G = foam or edge mask, B = flow speed (0..1), A = constant .5.
    Quads more than `over` metres of bank past the shoreline are dropped, so the sheet ends just inside the bank."""
    d = Z - bed; edge = sstep(.045, .0, d); C = np.stack([np.clip(d / full, 0, 1), np.clip(edge * rim + foam, 0, 1), np.clip(np.broadcast_to(np.asarray(speed, float), X.shape), 0, 1), np.full(X.shape, .5)], -1)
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





def pitched(b, fr, v0, v1, off, seed, pitch=.29, mats=(LIME, LIME, SHORE, BASALT), u_sign=1, **k):
    """Hand-pitched rubble on a plane: periodic over 4 m in u, clipped to v0..v1."""
    k = dict(dict(depth=.15, spacing=.036, rr=.030, dome=.016, amp=.011, freq=8, corner=.022, chips=.016, tilt=.09, wob=.10, back=False), **k)
    for poly, i in periodic_cells(4., pitch, seed, relax=1):
        p = poly + (2., off); p = clip_poly(clip_poly(p, (0, -1), -v0), (0, 1), v1)
        if p is None: continue
        r = np.random.default_rng(key_seed(seed, i)); p = inset_poly(p, r.uniform(.004, .013))
        if p is None or poly_area(p) < .006: continue
        stone(b, p, fr, r.uniform(-.014, .022), mat=mats[int(r.integers(len(mats)))], seed=key_seed(seed, i, "s"), moss=.5 if r.random() < .35 else .15, **k)
def arc_poly(c, r0, r1, a0, a1, n=3): t = np.linspace(a0, a1, n); return np.vstack([[c[0] + r0 * math.cos(a0), c[1] + r0 * math.sin(a0)], np.c_[c[0] + r1 * np.cos(t), c[1] + r1 * np.sin(t)], [c[0] + r0 * math.cos(a1), c[1] + r0 * math.sin(a1)]])
def harbor_h(X, Y):
    P = 2 * np.pi / 8; h = 0
    for i, (kx, ky, a, ph) in enumerate([(1, 2, .030, .3), (2, 1, .022, 1.9), (-1, 3, .016, 4.), (3, 4, .009, 2.2), (4, -2, .008, 5.1), (5, 5, .006, .8), (-6, 4, .005, 3.3), (8, 3, .0035, 1.1)]): s = np.sin(P * (kx * X + ky * Y) + ph); h = h + a * (s + .28 * (s * s * 2 - 1))
    return h
def reed_blades(b, roots, seed, mat=None):
    """roots rows: x, y, z, height, lean angle, lean amount, half-width. Folded ribbons, 7 stations x 3 vertices each. Needs a two-sided material."""
    R = np.asarray(roots, float); n, m = len(R), 7; g = np.random.default_rng(seed); t = np.linspace(0, 1, m); th = g.uniform(0, 6.283, n); d = np.stack([np.cos(R[:, 4]), np.sin(R[:, 4])], 1); w = np.stack([np.cos(th), np.sin(th)], 1); nd = np.stack([-np.sin(th), np.cos(th)], 1); curve = (t ** 2.2)[None] * R[:, 5:6]; droop = 1 - .22 * (R[:, 5:6]) * t[None] ** 3
    P = R[:, None, :3] + np.concatenate([d[:, None] * (curve * R[:, 3:4])[..., None], (t[None] * droop * R[:, 3:4])[..., None]], -1); hw = R[:, 6:7] * np.clip(1.02 - t[None] ** 2.6, .03, 1) * np.interp(t, [0, .15, 1], [.55, 1, 1])[None]
    V = np.stack([np.concatenate([P[..., :2] + s * w[:, None] * hw[..., None] + (nd[:, None] * hw[..., None] * .45 if s == 0 else 0), P[..., 2:]], -1) for s in (-1, 0, 1)], 2).reshape(-1, 3)
    k = np.arange(n)[:, None, None] * m * 3 + np.arange(m - 1)[None, :, None] * 3 + np.arange(2)[None, None]; k = k.reshape(-1); F = np.stack([k, k + 1, k + 4, k + 3], 1); U = np.stack([(t[None, :, None] * R[:, 3][:, None, None]).repeat(3, 2), (np.array([0, 1, 2.])[None, None] * R[:, 6][:, None, None]).repeat(m, 1) + g.random((n, 1, 1)) * .5], -1).reshape(-1, 2) + np.repeat(g.random((n, 1)), m * 3, 0) * .5
    C = np.zeros((len(V), 4)); C[:, 2] = np.repeat(np.tile(np.interp(t, [0, .12, .5, 1], [.9, .35, .12, .25]), n), 3); C[:, 3] = np.repeat(g.random(n), m * 3); C[:, 0] = np.repeat(np.tile(np.interp(t, [0, .1, .2], [.8, .4, 0]), n), 3); return addm(b, V, F, (U / TILE_M[REED])[F], C, [REED], np.zeros(len(F), int))
def ribbon(b, path, y0, hw, seed, ny=15, wob=.05, foam0=.2, foam1=.80, depth=.35, fray=.5, speed=.95):
    """Falling sheet along path (x,z) with ragged, thinning edges. Faces outward (+X / up)."""
    P = np.asarray(path, float); n = len(P); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; q = np.linspace(-1, 1, ny); S, Q = np.meshgrid(s, q, indexing="ij"); t = S / s[-1]; half = hw * (1 - fray * .35 * t) + .10 * n2(0 * S + (Q > 0) * 5., S, 1.6, seed, 3) * sstep(0, .2, t); Y = y0 + Q * half; fall = sstep(.12, .35, t)
    X = P[:, :1] + wob * fall * (n2(Y * 5, S * .9, 1., seed + 1, 3) + .4 * np.cos(Q * 1.4)) ; Z = P[:, 1:2] + 0 * Y; st = np.clip(.5 + 1.3 * n2(Y * 9, S * .55, 1., seed + 2, 3), 0, 1); C = np.stack([np.clip(depth * (1 - .6 * t) * (1 - np.abs(Q) ** 4), .02, 1), np.clip((foam0 + (foam1 - foam0) * sstep(.05, .75, t)) * (.45 + .75 * st) + .5 * np.abs(Q) ** 5 * fall, 0, 1), speed + 0 * S, .5 + 0 * S], -1)
    pfield(b, X, Y, Z, C, [WFALL], UV=np.stack([S, Y], -1))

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
    mr = N.new("ShaderNodeMapRange"); mr.interpolation_type = "SMOOTHSTEP"; L.new(fm.outputs[0], mr.inputs[0]); e0 = op("SUBTRACT", 1., foam); L.new(e0, mr.inputs[1]); L.new(op("ADD", e0, .6 if fall else .32), mr.inputs[2]); q = op("MULTIPLY", mr.outputs[0], .70 if fall else .88); a = N.new("ShaderNodeMath"); a.operation = "MULTIPLY_ADD"; L.new(foam, a.inputs[0]); a.inputs[1].default_value = .18 if fall else .16; L.new(q, a.inputs[2]); a.use_clamp = True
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

class WaterBatch(FBatch):
    pairs = {}                                   # primary desc -> companion desc shown with it in previews
    def add(s, num, desc, name, cat, fn, **k):
        def pruned(seed, **q):
            """Drops material slots that ended up without a face."""
            d = fn(seed, **q); b = d["buf"]; used = sorted(set(np.concatenate(b.M).tolist()))
            if len(used) < len(b.mats): m = np.full(len(b.mats), -1); m[used] = np.arange(len(used)); b.M = [m[x] for x in b.M]; b.mats = [b.mats[i] for i in used]
            return d
        super().add(num, desc, name, cat, pruned, **k)
    def write(s, entries, partial):
        for e in entries:
            d = s.info.get(e["name"], {})
            if "water_level" in d: e["water_level_m"] = d["water_level"]
            if e["role"] == "companion" and e["name"].split("_", 1)[1] in s.pairs.values(): e["files"]["preview"] = f"previews/{e['asset_id']}_{next(k for k, v in s.pairs.items() if v == e['name'].split('_', 1)[1])}.png"      # shown together with its primary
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
                gz = v.pop("ground_z", (rz if callable(rz) else 0.) if ring else lo[2]); stage = []; low = float(lo[2])
                for k, at in d.get("stage", ()):
                    me = objs[k].data if k in objs else foreign(k)
                    if me: q = bpy.data.objects.new("PV_Stage", me); q.location = at; bpy.context.scene.collection.objects.link(q); stage.append(q); hi = np.maximum(hi, [-9e9, -9e9, max(c[2] for c in q.bound_box) + at[2]]); low = min(low, min(c[2] for c in q.bound_box) + at[2])
                if "bed_z" in d: q = ground_ring(rect_outline(-1e-4, 1e-4, -1e-4, 1e-4), d["bed_z"]); q.data.materials.clear(); m = bpy.data.materials.new("PV_Bed"); m.use_nodes = True; m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.035, .045, .040, 1); q.data.materials.append(m); stage.append(q)
                grp += stage
                if pv: shot(grp, f"{s.out}/previews/{nm}.png", lo, hi, gz, low - .02 if ring else gz, **v); print("preview", nm, flush=True)
                if cu and not mate and not stage and "bed_z" not in d and all(m.name in WATERS for m in o.data.materials):      # a bare sheet of water: dark ground under it for the close view
                    q = ground_ring(rect_outline(-1e-4, 1e-4, -1e-4, 1e-4), float(lo[2]) - .06); q.data.materials.clear(); m = bpy.data.materials.get("PV_Dark") or bpy.data.materials.new("PV_Dark"); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (.055, .060, .050, 1); p.inputs["Roughness"].default_value = .9; q.data.materials.append(m); stage.append(q); grp = [g for g in grp if g != ring] + [q]
                if cu: closeup2(grp, f"{s.out}/previews/{nm}_detail.png", (lo, hi), **d.get("close", {}))
                for q in stage: bpy.data.objects.remove(q)
                o.location = (0, 0, 500)
                if mate: mate.location = (0, 0, 500)
                if ring: bpy.data.objects.remove(ring)
            ps = [f"{s.out}/previews/{e['name']}.png" for e in s.manifest["assets"] if e["role"] != "companion"]; ps = [p for p in ps if os.path.exists(p)]; ps and contact_sheet(ps, f"{s.out}/previews/_contact_sheet.png")
        return objs

def foreign(name, batches=("Batch_079", "Batch_001", "Batch_073")):
    """Mesh of a piece of another batch, for a picture only (from its .blend, if that is there)."""
    if name in bpy.data.meshes: return bpy.data.meshes[name]
    for b in batches:
        p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", b, "source", b + ".blend")
        if os.path.exists(p):
            with bpy.data.libraries.load(p) as (src, dst): dst.objects = [n for n in src.objects if n == name]
            if dst.objects: return dst.objects[0].data
    print("not found for the picture:", name)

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

# =====================================================================================
# SECTIONS of the narrow (rill) and wide (river) family. Every member of a family has the same end profile and seam stones.
# =====================================================================================
GRASS, CLIFF, SHINGLE = G.GRASS, G.CLIFF, G.SHINGLE
A = np.array
RL_WL, RL_HW = -.14, .8
def rill_end(y):
    """1.6 m module, 1.0 m channel, 0.27 m deep; banks reach z = 0 at |y| = 0.56."""
    y = np.asarray(y, float); k = 1 - sstep(.25, .56, np.abs(y)); return -.27 * k + .012 * n2(0 * y, y, 3.1, 6410, 2) * k
RV_WL, RV_HW = -.30, 5.
def river_end(y):
    """10 m module, 9 m channel, 0.95 m deep in the middle; banks reach z = 0 at |y| = 4.6."""
    y = np.asarray(y, float); a = np.abs(y); k = 1 - sstep(3.8, 4.6, a); return -.38 * k - .30 * (1 - sstep(2.3, 3.9, a)) - .27 * (1 - sstep(.3, 2.7, a)) + .035 * n2(0 * y, y, .9, 11410, 3) * k
RILL_SEAM = [(.01, -.36, .055), (-.02, -.17, .042), (.015, .06, .065), (-.01, .27, .048), (.02, .43, .070), (0., -.50, .05)]
RIVER_SEAM = [(.02, -4.05, .16), (-.03, -3.45, .11), (.03, -2.75, .19), (0., -2.1, .10), (-.02, -1.35, .16), (.02, -.55, .12), (0., .15, .20), (-.03, .95, .11), (.02, 1.6, .17), (0., 2.35, .13), (.03, 3.0, .21), (-.02, 3.7, .12), (.01, 4.2, .15)]
def fam_seam(b, stones, endf, ends, dz=None, mp=None, moss=.25):
    """The same stones straddle both ends of every family member; each is cut on the seam plane, so the halves meet exactly."""
    for j, e in enumerate(ends):
        for i, (dx, y, r) in enumerate(stones):
            x, yy, h = (e, y, 0.) if mp is None else mp(e, y); rock(b, x + math.cos(h) * dx, yy + math.sin(h) * dx, float(endf(y)) + (0 if dz is None else dz[j]), r, key_seed("fseam", len(stones), i), heading=h, moss=moss)
def bank_mats(wl, hi=.05, seed=7, f=2.4):
    """0 pebbles below the waterline, 1 earth on the bank, 2 turf on top."""
    def fn(c, n): z = c[:, 2] + .06 * n2(c[:, 0], c[:, 1], f, seed, 2); return np.where(z > -hi, 2, np.where(z > wl - .035, 1, 0))
    return fn
def bank_colour(wl, seed=8, dz=None):
    def fn(V, N, cav, C):
        z = V[:, 2] - (0 if dz is None else dz(V)); m = np.clip(.35 + .9 * n2(V[:, 0], V[:, 1], 1.5, seed, 2), 0, 1); return np.stack([.30 * sstep(wl + .10, wl + .01, z) + .42 * sstep(wl + .005, wl - .05, z), m * sstep(wl - .03, wl + .06, z), np.clip(.40 + .35 * cav + .25 * n2(V[:, 0], V[:, 1], 3.5, seed + 1, 2), 0, 1), .5 + .35 * n2(V[:, 0], V[:, 1], .8, seed + 2, 1)], 1)
    return fn
def slope_uv(w):
    """Texture plane that follows steep banks and drops, so nothing is stretched. Equal to the plain top view at both ends (blend over w metres), so pieces still join."""
    def fn(X, Y, Z):
        a = np.cumsum(np.hypot(np.diff(Y, axis=1, prepend=Y[:, :1]), np.diff(Z, axis=1, prepend=Z[:, :1])), 1); a -= a[:, [int(np.argmin(np.abs(Y[0])))]]; x0, x1 = X[0, 0], X[-1, 0]; dx = np.diff(X, axis=0, prepend=X[:1]); e = np.cumsum(np.hypot(dx, np.diff(Z, axis=0, prepend=Z[:1])) - dx, 0)
        return X + e - e[-1:] * (X - x0) / (x1 - x0), Y + (a - Y) * sstep(0, w, X - x0) * sstep(0, w, x1 - X)
    return fn
def ground(b, x0, x1, y0, y1, step, zfn, mats, matfn=None, colour=None, bend=None, skirt=0., soil=None, uvp=None):
    q = Buf(); G.terrain(q, x0, x1, y0, y1, step, zfn, mats, matfn, colour, skirt, soil, uvp)
    if bend is not None: q.deform(bend)
    return b.merge(q)
def rock_on(b, x, y, zfn, r, seed, sink=.40, e=.05, **k):
    """River stone bedded in a steep bank: it lies flat against the slope and its lower part is buried."""
    z = z_at(zfn, x, y); n = np.array([z_at(zfn, x - e, y) - z_at(zfn, x + e, y), z_at(zfn, x, y - e) - z_at(zfn, x, y + e), 2 * e]); n /= np.linalg.norm(n); t = np.cross([0., 1., 0.], n); t /= np.linalg.norm(t); q = Buf(); rock(q, 0., 0., 0., r, seed, sink=sink, whole=True, **k); R = np.stack([t, np.cross(n, t), n], 1); q.deform(lambda V: V @ R.T + np.array([x, y, z])); b.merge(q); return x, y, z + r * n[2] * .5, r
def z_at(zfn, x, y): return float(np.ravel(zfn(np.array([float(x)]), np.array([float(y)])))[0])
def grass_line(b, seed, n, spots, zfn, H=(.08, .22), mp=None, **k):
    """Grass tufts at accepted random spots: spots(rng) -> (x, y) or None."""
    g = np.random.default_rng(seed); P = []; t = 0
    while len(P) < n and t < n * 30:
        t += 1; q = spots(g)
        if q is None: continue
        z = z_at(zfn, *q); x, y = q if mp is None else mp(*q)[:2]; P.append((x, y, z - .01))
    return tufts(b, P, seed, H=H, **k)
def reed_clump(roots, heads, g, zf, cx, cy, sc=1., h=1., rad=.24, blades_=62, stems=5, lim=None):
    """Adds one clump to the root and seed-head lists of reed_blades / reed_heads. lim = (x0, x1): stems lean inwards near a module end."""
    def fl(x, a, reach): return a if lim is None or lim[0] + .04 < x + math.cos(a) * reach < lim[1] - .04 else math.pi - a
    for j in range(int(blades_ * sc)):
        a, q = g.uniform(0, 6.283), rad * sc * math.sqrt(g.random()); x, y = cx + q * math.cos(a), cy + q * math.sin(a); x = x if lim is None else float(np.clip(x, lim[0] + .07, lim[1] - .07)); H = h * g.uniform(.65, 1.45) * (.72 + .3 * sc) * (1 - .8 * q); a += g.normal(0, .6); l = g.uniform(.05, .42) * (1 + 1.6 * q); roots.append((x, y, z_at(zf, x, y) - .02, H, fl(x, a, l * H + .02), l, g.uniform(.0045, .0095)))
    for j in range(int(stems * sc)):
        a, q = g.uniform(0, 6.283), .8 * rad * sc * math.sqrt(g.random()); x, y = cx + q * math.cos(a), cy + q * math.sin(a); x = x if lim is None else float(np.clip(x, lim[0] + .06, lim[1] - .06)); H = h * g.uniform(1.25, 1.85) * (.75 + .25 * sc); l = g.uniform(.02, .11); heads.append((x, y, H, fl(x, a, l * H + .17), l))
def reed_heads(b, heads, zf, seed, bulrush=False):
    """Flowering stems with drooping plumes, or bulrush cobs."""
    for i, (x, y, h, a, l) in enumerate(heads):
        z = z_at(zf, x, y) - .02; t = np.linspace(0, 1, 7); p = np.stack([x + math.cos(a) * l * h * t ** 2, y + math.sin(a) * l * h * t ** 2, z + h * t], 1); tube(b, p, np.linspace(.0050, .0024, 7), REED, 5, key_seed(seed, i), caps=False, grime=.3, v_rep=.1); e = p[-1]
        if bulrush: d = p[-1] - p[-2]; d = d / np.linalg.norm(d); c = e - d * .10; tube(b, c + d * np.linspace(-.075, .075, 9)[:, None], np.array([.004, .010, .0125, .013, .013, .013, .0125, .010, .003]), G.SILT if False else TIMBER, 9, key_seed(seed, "c", i), amp=.0008, freq=90, grime=1.)
        else: t = np.linspace(0, 1, 8); L = .24; pp = np.stack([e[0] + math.cos(a) * L * .55 * t ** 1.6, e[1] + math.sin(a) * L * .55 * t ** 1.6, e[2] + L * (t - .45 * t ** 2.2) - .02], 1); tube(b, pp, .003 + .015 * np.sin(np.pi * np.clip(t * .95 + .05, 0, 1)) ** 1.3, TIMBER, 7, key_seed(seed, "p", i), amp=.010, freq=60, caps=False, grime=.7)
def sheet_path(b, P, x_of, ny, seed, mats=None, act=1., foam=None, depth=.3, speed=.8, steep=.6):
    """Water that follows a long profile. P rows = (s along the flow, z, foam 0..1); x_of(S, Q) -> world (X, Y), Q = -1..1 across. Steep parts take the falling-water material."""
    P = A(P, float); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P[:, :2], axis=0).T))]; q = np.linspace(-1, 1, ny); S0 = np.repeat(P[:, :1], ny, 1); Q = np.repeat(q[None], len(P), 0); X, Y = x_of(S0, Q); nz = n2(Y * 6 + X, np.repeat(s[:, None], ny, 1) * 2.2, 1., seed, 3) * (sstep(0, .25, s) * sstep(0, .25, s[-1] - s))[:, None]; Z = np.repeat(P[:, 1:2], ny, 1) + .012 * act * nz * (P[:, 2:3] > .05)
    f = np.clip(P[:, 2:3] * (.75 + .7 * nz) + (0 if foam is None else foam(S0, Q)), 0, 1); C = np.stack([np.clip(np.full(X.shape, depth), 0, 1), f, np.full(X.shape, speed), np.full(X.shape, .5)], -1); dz, ds = np.abs(np.diff(P[:, 1])), np.abs(np.diff(P[:, 0])); mi = np.repeat((dz > steep * ds)[:, None], ny - 1, 1).astype(int)
    lat = np.r_[0., 1.]; W_ = np.hypot(X[:, -1] - X[:, 0], Y[:, -1] - Y[:, 0])[:, None]; return pfield(b, X, Y, Z, C, [WSURF, WFALL], mi, UV=np.stack([np.repeat(s[:, None], ny, 1), Q * W_ / 2], -1))
def con(*k): return list(k)
def rill_cons(p1=(4., 0., 0.), d1=(1., 0., 0.)): return [("upstream", (0, 0, 0), (-1, 0, 0)), ("downstream", tuple(p1), tuple(d1)), ("water_level", (0, 0, RL_WL), (1, 0, 0))]
def river_cons(p1=(8., 0., 0.), d1=(1., 0., 0.)): return [("upstream", (0, 0, 0), (-1, 0, 0)), ("downstream", tuple(p1), tuple(d1)), ("water_level", (0, 0, RV_WL), (1, 0, 0))]
def wres(b, pivot, wl, connections, notes, **k): return dict(buf=b, pivot=pivot, connections=connections, notes=notes, lod=WLOD, water_level=wl, **k)
def rows_hull(prof, st):
    """Convex slabs under a bed: prof = [(y0, z0, y1, z1), ...], st = stations (x, y, heading) or x values."""
    st = [(s, 0., 0.) if np.isscalar(s) else s for s in st]; lo = min(min(p[1], p[3]) for p in prof) - .25; return yz_hulls([[(a, lo), (a, za), (c, zc), (c, lo)] for a, za, c, zc in prof], st)
RILL_PROF = [(-.8, 0., -.54, 0.), (-.54, 0., -.27, -.25), (-.27, -.25, .27, -.25), (.27, -.25, .54, 0.), (.54, 0., .8, 0.)]
RIVER_PROF = [(-5., 0., -4.6, 0.), (-4.6, 0., -3.8, -.40), (-3.8, -.40, -2.0, -.72), (-2., -.72, 0., -.93), (0., -.93, 2., -.72), (2., -.72, 3.8, -.40), (3.8, -.40, 4.6, 0.), (4.6, 0., 5., 0.)]
def solid(b, *a, **k): q = Buf(); G.solid(q, *a, **k); b.merge(q); return np.concatenate(q.V)
