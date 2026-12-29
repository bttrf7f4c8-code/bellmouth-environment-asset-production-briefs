"""Bellmouth architecture materials: eight tileable PBR sets plus tinted instances, built on orra_core.
Original procedural work (numpy only). Used by building_generator.py and Batch_005."""
import os
import orra_core as core
from orra_core import *

PLASTER, RUBBLE, BRICK, BRICKFACE = "M_BM_LimePlaster", "M_BM_RubbleMasonry", "M_BM_BrickCoursed", "M_BM_BrickFace"
CLAY, SLATE, PAINT, COPPER, GLASS = "M_BM_ClayRoofTile", "M_BM_RoofSlate", "M_BM_PaintedTimber", "M_BM_CopperPatina", "M_BM_WindowGlass"

def capture(fn, n):
    """Run a core texture builder but keep its arrays instead of writing PNGs."""
    box = {}; old = core.finish
    core.finish = lambda out, name, size, rgb, H, rough, metal=0., **k: box.update(rgb=np.asarray(rgb, np.float32), H=np.asarray(H, np.float32), rough=np.asarray(rough, np.float32))
    try: fn(None, n)
    finally: core.finish = old
    return box

def stamp_units(n, polys, height, joint, round_px, seed, src, tint):
    """Rasterise convex units (stones or bricks, pixel coords, wrapping) over a mortar ground.
    src = captured arrays sampled with a per-unit offset; tint(r) -> rgb multiplier. Returns rgb, H, mask."""
    rgb = np.zeros((n, n, 3), np.float32); H = np.full((n, n), -9e9, np.float32); mask = np.zeros((n, n), np.float32); m = src["H"].shape[0]
    wob = fbm(n, 40, 40, 4, seed + 5) * joint * .7
    for k, p in enumerate(polys):
        r = np.random.default_rng(key_seed(seed, k)); lo, hi = np.floor(p.min(0)).astype(int) - 2, np.ceil(p.max(0)).astype(int) + 2
        xs, ys = np.arange(lo[0], hi[0]), np.arange(lo[1], hi[1]); X, Y = np.meshgrid(xs, ys); ix = np.ix_(ys % n, xs % n); d = np.full(X.shape, 9e9)
        for a, b in zip(p, np.roll(p, -1, 0)):
            e = b - a; L = np.hypot(*e)
            if L > 1e-6: d = np.minimum(d, ((X - a[0]) * -e[1] + (Y - a[1]) * e[0]) / L)
        # rounded corners: soft-min of the two nearest edges is close enough at this scale
        d = d - joint / 2 + wob[ix]; t = np.clip(d / round_px, 0, 1); h = height * np.sqrt(np.clip(1 - (1 - t) ** 2, 0, 1)) * r.uniform(.75, 1.15) + (X - X.mean()) * r.uniform(-.004, .004) * height + (Y - Y.mean()) * r.uniform(-.006, .006) * height
        o = r.integers(0, m, 2); sx = np.ix_((ys + o[0]) % m, (xs + o[1]) % m); inside = d > 0
        H[ix] = np.where(inside, h + src["H"][sx] * .9, H[ix]); rgb[ix] = np.where(inside[..., None], src["rgb"][sx] * tint(r), rgb[ix]); mask[ix] = np.where(inside, np.clip(d / 3, 0, 1), mask[ix])
    return rgb, H, mask

def tex_rubble(out, n=2048, size=4.0):
    """Coursed random rubble limestone in lime mortar, 4 m tile."""
    src = capture(core.tex_limestone, 1024); src["H"] = src["H"] * .7; S = n / size; r = np.random.default_rng(301)
    hs = split_len(size, .15, .27, r); zs = np.r_[0, np.cumsum(hs)]; line = lambda k, x: (zs[k] + .022 * float(tn[k % len(hs), int(x / size * 1024) % 1024])) * S
    tn = np.stack([np.interp(np.arange(1024), np.linspace(0, 1024, 17), np.r_[v, v[:1]]) for v in np.random.default_rng(302).uniform(-1, 1, (len(hs), 16))])
    zs[-1] = size; polys = []
    for k in range(len(hs)):
        ls = split_len(size, .22, .52, r); x = r.uniform(0, .3); off = r.uniform(-.03, .03, len(ls) + 1); off[-1] = off[0]; xs = x + np.r_[0, np.cumsum(ls)]
        for i in range(len(ls)):
            a, b = xs[i], xs[i + 1]; top = lambda q: (line(k + 1, q) if k + 1 < len(hs) else line(0, q) + n)
            polys.append(np.array([(a * S, line(k, a)), (b * S, line(k, b)), ((b + off[i + 1]) * S, top(b)), ((a + off[i]) * S, top(a))]))
    tint = lambda q: np.array([1, 1, 1], np.float32) * q.uniform(.91, 1.06) * np.array([1 + q.uniform(-.015, .03), 1, 1 - q.uniform(-.01, .04)])
    rgb, H, mk = stamp_units(n, polys, 13., .017 * S, .035 * S, 303, src, tint)
    mid, fine = fbm(n, 30, 30, 5, 304), fbm(n, 300, 300, 2, 305); mh = 2.5 + mid * 2.2 + fine * 1.0
    mort = ramp(np.clip(.5 + .5 * mid + .4 * fine, 0, 1), [(0, (.355, .345, .32)), (1, (.545, .53, .495))]); m = np.clip(mk, 0, 1); H = np.where(mk > 0, np.maximum(H, mh - 1), mh); rgb = mix(mort, rgb, m)
    edge = np.clip((blur(H, 8) - H) / 5, 0, 1); rgb = mix(rgb, col(.215, .205, .18), edge * .55)
    finish(out, "RubbleMasonry", size, rgb[::-1], H[::-1], (.86 + .06 * mid)[::-1], ao_k=.7, ao_px=(3, 10, 24))

def _brick_src(n, seed=311):
    lo, mid, fine = fbm(n, 5, 5, 5, seed), fbm(n, 26, 26, 5, seed + 1, .58), fbm(n, 170, 170, 2, seed + 2); F1, _, I = worley(n, 120, seed + 3); pit = sstep(.36, .1, warp(F1, fine * .004, mid * .004)) * (I > .8)
    H = mid * 1.0 + fine * .35 - pit * 1.1; t = np.clip(.5 + .5 * mid + .35 * lo + .2 * fine, 0, 1)
    rgb = ramp(t, [(0, (.195, .135, .120)), (.45, (.295, .192, .163)), (.8, (.375, .252, .208)), (1, (.45, .325, .27))]); rgb = mix(rgb, col(.15, .12, .12), sstep(.05, .5, fbm(n, 9, 9, 4, seed + 4)) * .55); rgb = mix(rgb, col(.13, .09, .08), pit * .6)
    return dict(rgb=rgb, H=H, rough=.82 + .08 * mid)

def tex_brickface(out, n=1024): s = _brick_src(n); finish(out, "BrickFace", 1.0, s["rgb"], s["H"], s["rough"])

def tex_brick(out, n=2048, size=2.0):
    """Dark fired brick: 26 courses x 9 stretchers in 2 m, a header course every fifth row."""
    src = _brick_src(1024); S = n / size; nc = 26; ch = n / nc; polys = []; r = np.random.default_rng(321)
    for k in range(nc):
        m = 18 if k % 5 == 2 else 9; w = n / m; o = (k % 2) * w / 2 + r.uniform(-2, 2)
        for i in range(m): polys.append(rect(o + i * w, o + (i + 1) * w, k * ch, (k + 1) * ch) + r.uniform(-1.6, 1.6, (4, 2)))
    tint = lambda q: np.array([1, 1, 1], np.float32) * q.uniform(.86, 1.10) * np.array([1, 1 + q.uniform(-.03, .04), 1 + q.uniform(-.04, .05)])
    rgb, H, mk = stamp_units(n, polys, 5.0, .010 * S, .006 * S, 322, src, tint); mid, fine = fbm(n, 24, 24, 5, 323), fbm(n, 300, 300, 2, 324); mh = .6 + mid * 1.1 + fine * .7
    mort = ramp(np.clip(.5 + .5 * mid + .4 * fine, 0, 1), [(0, (.31, .305, .29)), (1, (.485, .475, .45))]); H = np.where(mk > 0, np.maximum(H, mh - .5), mh); rgb = mix(mort, rgb, np.clip(mk, 0, 1))
    eff = sstep(.12, .5, fbm(n, 5, 7, 5, 325)); rgb = mix(rgb, col(.60, .575, .54), eff * .22)                     # salt efflorescence
    finish(out, "BrickCoursed", size, rgb[::-1], H[::-1], (.84 + .06 * mid)[::-1], ao_k=.8, ao_px=(2, 6, 14))

def tex_plaster(out, n=2048, size=4.0):
    lo, mid, fine = fbm(n, 3, 3, 6, 331), fbm(n, 12, 12, 6, 332, .55), fbm(n, 260, 260, 3, 333); sw = warp(fbm(n, 7, 16, 5, 334), mid * .05, lo * .05)
    ck = 1 - np.abs(warp(fbm(n, 4, 5, 6, 335, .56), mid * .03, lo * .04)); crack = sstep(.991, .999, ck) * sstep(.10, .42, lo); pin = worley(n, 260, 336); pits = sstep(.32, .1, pin[0]) * (pin[2] > .9)
    H = lo * 5 + mid * 2.2 + sw * 2.0 + fine * .35 - crack * 1.6 - pits * .8; t = np.clip(.55 + .30 * lo + .22 * mid + .18 * sw, 0, 1)
    rgb = ramp(t, [(0, (.50, .495, .47)), (.4, (.63, .625, .595)), (.75, (.71, .705, .675)), (1, (.77, .765, .735))]); rgb *= (1 + fine * .05)[..., None]
    thin = sstep(.10, .5, fbm(n, 6, 6, 6, 337, .6)); rgb = mix(rgb, col(.50, .48, .435), thin * .40)               # limewash worn thin over sandy render
    rgb = mix(rgb, col(.29, .275, .25), np.clip(crack * .45 + pits * .35, 0, 1)); finish(out, "LimePlaster", size, rgb, H, .88 + .05 * mid - .03 * thin, ao_k=.6, ao_px=(4, 14))

def tex_clay(out, n=1024):
    lo, mid, fine = fbm(n, 4, 4, 5, 341), fbm(n, 18, 18, 5, 342, .58), fbm(n, 180, 180, 2, 343); H = mid * .9 + fine * .3 + lo * .5; t = np.clip(.5 + .4 * lo + .45 * mid, 0, 1)
    rgb = ramp(t, [(0, (.27, .175, .145)), (.4, (.385, .25, .20)), (.75, (.475, .325, .26)), (1, (.55, .41, .335))]); rgb *= (1 + fine * .12)[..., None]
    li = sstep(.13, .33, warp(fbm(n, 12, 12, 6, 344, .62), fine * .004, mid * .006)); rgb = mix(rgb, mix(np.broadcast_to(col(.49, .50, .455), rgb.shape), col(.25, .255, .225), sstep(-.1, .2, fbm(n, 6, 6, 3, 345))), li * .50)
    finish(out, "ClayRoofTile", 1.0, rgb, H, .82 + .08 * mid)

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

def tex_copper(out, n=1024):
    """Calm oxidised green. U runs down the slope: long, soft rain streaks; bare brown metal only in thin worn lines (6 % of the area)."""
    lo, mid, fine = fbm(n, 2, 3, 4, 371), fbm(n, 6, 14, 5, 372, .55), fbm(n, 170, 170, 2, 373); wv = lo * .012
    st, th = warp(fbm(n, 1, 22, 4, 374, .6), 0 * wv, wv), warp(fbm(n, 2, 70, 3, 375, .6), 0 * wv, wv)                       # broad and thin streaks
    t = np.clip(.52 + .14 * lo + .30 * st + .16 * th + .06 * mid, 0, 1); pa = ramp(t, [(0, (.265, .355, .325)), (.5, (.365, .465, .425)), (1, (.480, .580, .535))])
    w = th * .6 + st * .3 + fbm(n, 3, 40, 4, 376) * .7; a, b = np.quantile(w, (.94, .985)); g = np.clip((w - a) / (b - a), 0, 1) * .75; cu = ramp(np.clip(.5 + .5 * mid, 0, 1), [(0, (.265, .215, .165)), (1, (.375, .290, .215))])
    finish(out, "CopperPatina", 1.0, mix(pa, cu, g) * (1 + fine * .03)[..., None], mid * .15 + th * .10 + fine * .08 - g * .08, .74 - .26 * g + .05 * st + .03 * fine, g * .8, ao_px=(2, 6))

for _m, _t, _f in ((PLASTER, 4., tex_plaster), (RUBBLE, 4., tex_rubble), (BRICK, 2., tex_brick), (BRICKFACE, 1., tex_brickface), (CLAY, 1., tex_clay), (SLATE, 1., tex_slate), (PAINT, 1., tex_paint), (COPPER, 1., tex_copper)): register_material(_m, _t, _f)
register_material(GLASS, 1., kind="glass", color=(.30, .36, .36))

# ---- tinted instances: same texture files, one colour parameter -------------------------------------------------
TINTS = {}                    # instance name -> (base material, linear RGB multiplier, masked by ORM.b)
def tint_instance(base, suffix, rgb, masked):
    nm = f"{base}_{suffix}"; TINTS[nm] = (base, rgb, masked); TILE_M[nm] = TILE_M[base]; core.MAT_KIND[nm] = "surface"; core.MAT_COLOR[nm] = rgb; TEXTURE_BUILDERS[nm.replace("M_BM_", "", 1)] = TEXTURE_BUILDERS[base.replace("M_BM_", "", 1)]; return nm
P_BLUE, P_RED, P_SAGE, P_CREAM = (tint_instance(PAINT, s, c, True) for s, c in (("HarborBlue", (.115, .20, .27)), ("OxideRed", (.255, .082, .058)), ("SageGreen", (.20, .27, .17)), ("Cream", (.80, .72, .55))))
W_OCHRE, W_ROSE, W_GREY = (tint_instance(PLASTER, s, c, False) for s, c in (("Ochre", (.90, .72, .50)), ("Rose", (.86, .64, .56)), ("SeaGrey", (.68, .77, .79))))

COPPER_DARK = tint_instance(COPPER, "Downpipe", (.44, .31, .235), False)            # gutters and downpipes: same maps, darker and browner
# ---- replaced parts: same maps, fresher colour (used by the repaired versions)
TIMBER_NEW = tint_instance(TIMBER, "Replaced", (1.62, 1.34, .98), False); LIME_NEW = tint_instance(LIME, "Replaced", (1.20, 1.14, 1.04), False); BRICK_NEW = tint_instance(BRICKFACE, "Replaced", (1.32, .98, .82), False)
CLAY_NEW = tint_instance(CLAY, "Replaced", (1.28, .98, .82), False); PLASTER_NEW = tint_instance(PLASTER, "Fresh", (1.06, 1.05, 1.02), False); TARRED = tint_instance(TIMBER, "Tarred", (.26, .24, .23), False)
P_GREEN = tint_instance(PAINT, "DeepGreen", (.070, .135, .092), True)          # louvred shutters of the concept pictures
SLATE_NEW = tint_instance(SLATE, "Replaced", (1.45, 1.42, 1.38), False)
_tf, _gm = core.tex_files, core.get_material
def _tex_files(mat): return _tf(TINTS[mat][0] if mat in TINTS else mat)
def _get_material(name, texdir):
    ex = bpy.data.materials.get(name)
    if ex: return ex
    m = _gm(name, texdir); base, rgb, masked = TINTS.get(name, (name, (1, 1, 1), False)); nt = m.node_tree
    if name in TINTS and m.get("orra_tinted"): return m          # two modules may know the same tint: it is applied once
    if base == PAINT:                                     # ORM.b is a tint mask here, never metallic
        P = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
        for l in list(P.inputs["Metallic"].links): mask = l.from_socket; nt.links.remove(l)
        P.inputs["Metallic"].default_value = 0.
    if name in TINTS:
        m["orra_tinted"] = True
        bc = next(n for n in nt.nodes if n.type == "TEX_IMAGE" and n.image.name.startswith("T_BM_" + base[5:] + "_BC")); mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs[0].default_value = 1.; mx.inputs[7].default_value = (*rgb, 1); to = [l.to_socket for l in bc.outputs[0].links]
        for s in to: nt.links.new(mx.outputs[2], s)
        nt.links.new(bc.outputs[0], mx.inputs[6])
        if masked: nt.links.new(mask, mx.inputs[0])
    return m
core.tex_files, core.get_material = _tex_files, _get_material
ARCH_TEXTURES = dict(LimePlaster=tex_plaster, RubbleMasonry=tex_rubble, BrickCoursed=tex_brick, BrickFace=tex_brickface, ClayRoofTile=tex_clay, RoofSlate=tex_slate, PaintedTimber=tex_paint, CopperPatina=tex_copper)

# ---- architectural preview: level eye-height camera with lens shift, so verticals stay vertical -----------------
def arch_preview(objs, path, az=-62., eye=1.65, lens=26, ground_z=None, fill=1.0, refs=True, exposure=.25, slope=None, **k):
    """Whole asset fitted exactly into the frame from human eye height; a 1.75 m figure and a 1 m cube stand beside it."""
    bpy.context.view_layer.update(); s = bpy.context.scene; s.view_settings.exposure = exposure; show = {o.name for o in objs}; P = []
    for o in objs: q = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get("co", q); M = np.array(o.matrix_world); P.append(q.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3])
    P = np.vstack(P); lo, hi = P.min(0), P.max(0); gz = lo[2] if ground_z is None else ground_z; c = (lo + hi) / 2; a = math.radians(az); d = np.array([math.cos(a), math.sin(a)]); side = np.array([-d[1], d[0]])
    for o in s.objects:
        if o.type == "MESH": o.hide_render = not (o.name in show or o.name == "PV_Ground" or (refs and o.name in ("PV_Figure", "PV_Cube1m")))
    X = P[P[:, 2] > gz - .05]; X = X if len(X) else P; w = np.abs((X[:, :2] - c[:2]) @ side).max(); near = ((X[:, :2] - c[:2]) @ d).max(); f, cu = bpy.data.objects["PV_Figure"], bpy.data.objects["PV_Cube1m"]
    sg = 1 if k.get("ref_side", 1) > 0 else -1; base = c[:2] + d * near * .15; f.location = (*(base + side * sg * (w + .45)), gz); cu.location = (*(base + side * sg * (w + 1.35)), gz); cu.rotation_euler = (0, 0, a)
    pts = None if not slope else [(slope[0], slope[1]), (slope[2], slope[3])] if np.isscalar(slope[0]) else [tuple(q) for q in slope]; cr = k.get("cross"); ox, oy = objs[0].matrix_world.translation[:2]; rise = lambda x: cr[2] * float(np.clip((x - cr[0]) / (cr[1] - cr[0]), 0, 1)) if cr else 0.; gr = lambda y, x=0.: float(np.interp(y - oy, *zip(*pts))) + rise(x - ox) if pts else gz; cz = gr(c[1] + d[1] * (near + 3)) + eye          # on a slope the viewer stands on the ground, not under it
    if refs: X = np.vstack([X, [(*q, gr(q[1]) + t) for q, t in ((base + side * sg * (w + 1.95), 1.), (base + side * sg * (w + .45), 1.8))]])
    asp = s.render.resolution_y / s.render.resolution_x; th = 18 / lens; l, dp, h = (X[:, :2] - c[:2]) @ side, (X[:, :2] - c[:2]) @ d, X[:, 2] - cz; dist = near + .8
    while True:
        q = dist - dp; u, v = l / q, h / q
        if q.min() > .5 and np.ptp(u) <= 1.86 * th and np.ptp(v) <= 1.72 * th * asp: break
        dist *= 1.02
    dist = near + (dist - near) * fill; q = dist - dp; u, v = l / q, h / q; cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.location = (*(c[:2] + d * dist), cz); cam.rotation_euler = (math.pi / 2, 0, a + math.pi / 2); cam.data.shift_x = float((u.max() + u.min()) / 2 / (2 * th)); cam.data.shift_y = float((v.max() + v.min()) / 2 / (2 * th)); bpy.data.objects["PV_Ground"].location = (c[0], c[1], gz)
    sl = bpy.data.objects.get("PV_Slope")
    if sl: bpy.data.objects.remove(sl)
    if slope:                                             # (y0, z0, y1, z1) or a list of (y, z): level street, rising site, level yard behind; cross = (x0, x1, rise) along the street
        me = bpy.data.meshes.new("PV_Slope"); Y = [(-200., pts[0][1]), *pts, (200., pts[-1][1])]; Xg = [-200., cr[0], cr[1], 200.] if cr else [-200., 200.]; m_ = len(Y); me.from_pydata([(x, y, z + rise(x)) for x in Xg for y, z in Y], [], [(i + j * m_, i + (j + 1) * m_, i + 1 + (j + 1) * m_, i + 1 + j * m_) for j in range(len(Xg) - 1) for i in range(m_ - 1)]); me.materials.append(bpy.data.objects["PV_Ground"].data.materials[0]); sl = bpy.data.objects.new("PV_Slope", me); s.collection.objects.link(sl); sl.location = (ox, oy, 0); bpy.data.objects["PV_Ground"].hide_render = True          # the ground belongs to the piece: in a full run the pieces stand far apart
        for o in (f, cu): o.location.z = gr(o.location.y, o.location.x)
    bpy.context.view_layer.update(); s.render.filepath = path; bpy.ops.render.render(write_still=True); cam.data.shift_x = cam.data.shift_y = 0
core.frame_preview = arch_preview
