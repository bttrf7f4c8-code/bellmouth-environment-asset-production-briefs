#!/usr/bin/env python3
"""Assembly pictures of Batch_047: the finished doors, windows and shutters in walls built with the wall code of Batch_005.     python scenes.py [name,name]      Needs bpy.

The walls, floors, paving and the plain blue windows and red doors behind shutters, grilles and carved frames are stand-ins made for the picture; they are not part of the
delivery. The meshes come from source/Batch_047.blend, moving parts sit on the points named in generator.py (PARTS). Writes previews/_assembly_<name>.png."""
import atexit, math, os, shutil, sys, tempfile
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True; QUICK = bool(os.environ.get("ORRA_QUICK"))
import numpy as np, bpy
from mathutils import Vector, Matrix, Euler
import generator as G, orra_core as core
from orra_arch_parts import Ctx, wall, surround, window, door, key_seed, PLASTER, STYLES, P_BLUE, P_RED, P_SAGE
from orra_fittings import FR, frame, bx, FL, TIMBER, LIME, GRIT
ME = {}; Z = (0, 0, 1); X = (1, 0, 0); TEX = tempfile.mkdtemp(); atexit.register(shutil.rmtree, TEX, True)      # textures of this batch, and those of the stand-in walls from Batch_005
for d in (f"{HERE}/textures", f"{os.path.dirname(HERE)}/Batch_005/textures"):
    for q in os.listdir(d): os.path.exists(f"{TEX}/{q}") or os.symlink(f"{d}/{q}", f"{TEX}/{q}")
def start(w=1280, h=720, samples=16, threads=2, ground=-.19, exposure=.25):
    bpy.ops.wm.open_mainfile(filepath=f"{HERE}/source/Batch_047.blend"); ME.clear()
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.name.startswith("ORRA-"): ME[o.name.split("_", 1)[1]] = o.data
        bpy.data.objects.remove(o)
    if QUICK: w, h, samples = 800, 450, 6
    core.setup_render(w, h, samples, threads); s = bpy.context.scene; s.view_settings.exposure = exposure; bpy.data.objects["PV_Ground"].location.z = ground; [setattr(bpy.data.objects[n], "hide_render", n != "PV_Figure") for n in ("PV_Figure", "PV_Cube1m")]; start.z = max(ground, -.15)
def angle(y): return Euler([math.radians(v) for v in y[:3]], y[3] if len(y) > 3 else "XYZ").to_matrix().to_4x4() if isinstance(y, tuple) else Matrix.Rotation(math.radians(y), 4, "Z")
def one(desc, M): o = bpy.data.objects.new("S_" + desc, ME[desc]); bpy.context.scene.collection.objects.link(o); o.matrix_world = M; return M
def put(desc, at=(0, 0, 0), yaw=0., parts=True, turn=None, skip=()):
    """One mesh with its moving parts. turn = {part or (part, number): (axis, degrees) or a vector} replaces the pose of the previews; a vector moves the part along."""
    M = one(desc, Matrix.Translation(at) @ angle(yaw)); seen = {}
    for d, p, y in (G.PARTS.get(desc, ()) if parts else ()):
        k = seen.get(d, 0); seen[d] = k + 1; q = (turn or {}).get((d, k), (turn or {}).get(d))
        if d in skip or (d, k) in skip: continue
        if q is not None and len(q) == 3: one(d, M @ Matrix.Translation(p) @ Matrix.Translation(q) @ angle(y))
        else: one(d, M @ Matrix.Translation(p) @ (Matrix.Rotation(math.radians(q[1]), 4, Vector(q[0])) if q else angle(y)))
def mesh(ctx, name): o = bpy.data.objects.new(name, core.to_mesh(name, ctx.b, TEX)); bpy.context.scene.collection.objects.link(o)
def op(x, w, h, kind="window", sill=0., rise=0., trim="none", fill=None): d = dict(type=kind, x0=x - w / 2, x1=x + w / 2, z0=sill, z1=sill + h, trim=trim, fill=fill, open=False); d.update({"arch": rise} if rise else {}); return d
def disc(x, z, d): o = op(x, d + .10, d + .10, "window", z - d / 2 - .05); o["disc"] = (x, z, d); return o
def facade(name, L, H, ops, style="plaster", v0=-.15, at=(0, 0, 0), normal=(0, -1, 0)):
    """One storey. fill = window or door puts a plain stand-in into the opening; disc() closes a square opening down to a round one."""
    ctx = Ctx(key_seed("scene", name)); fr = frame(at, normal); wall(ctx, fr, L, v0, H, style, ops, hulls=False)
    for o in ops:
        if o["trim"] != "none": surround(ctx, fr, o, o["trim"])
        if o["fill"] == "window": window(ctx, fr, o, P_BLUE)
        if o["fill"] == "door": door(ctx, fr, o, .30, P_RED)
        if "disc" in o:
            x, z, d = o["disc"]; h = d / 2 + .05; n = 48; t = np.linspace(0, 2 * math.pi, n + 1); q = np.c_[np.cos(t), np.sin(t)]; out = q * (h / np.abs(q).max(1))[:, None]; q = q * d / 2
            for i in range(n): G.prism(ctx.b, G.ccw([tuple(p) for p in np.array([q[i], out[i], out[i + 1], q[i + 1]]) + (x, z)]), (fr[0] + fr[1][:, 2] * .004, fr[1]), .30, STYLES[style][0], 5)
    mesh(ctx, "W_" + name)
def inside(L, H, d=2.6, z=0.):                             # floor, back wall, ceiling and ends behind the openings
    ctx = Ctx(3); bx(ctx.b, FL, .02, L - .02, .30, d, z - .2, z, GRIT, 3, r=0); bx(ctx.b, FL, .0, L, d, d + .1, z, H, PLASTER, 4, r=0); bx(ctx.b, FL, .0, L, .30, d, H - .05, H - .01, PLASTER, 5, r=0); [bx(ctx.b, FL, a, a + .05, .30, d, z, H, PLASTER, 6, r=0) for a in (.0, L - .05)]; mesh(ctx, "Inside")
def paving(x0, x1, y0, y1, holes=(), z=-.15):              # flags, open round the cellar hatches
    ctx = Ctx(9); b = ctx.b; xs = sorted({x0, x1, *[q for h in holes for q in h[:2]]}); ys = sorted({y0, y1, *[q for h in holes for q in h[2:]]})
    for a, c in zip(xs[:-1], xs[1:]):
        for d, e in zip(ys[:-1], ys[1:]):
            if any(h[0] <= (a + c) / 2 <= h[1] and h[2] <= (d + e) / 2 <= h[3] for h in holes): continue
            ny = max(1, round((e - d) / .50))
            for j in range(ny):                             # rows with broken joints
                r = np.random.default_rng(key_seed("pr", a, d, j)); q = a + np.r_[0, np.cumsum(core.split_len(c - a, .45, .85, r))] if c - a > .9 else np.array([a, c])
                for i, (u, v) in enumerate(zip(q[:-1], q[1:])): bx(b, FL, u + .003, v - .003, d + (e - d) * j / ny + .003, d + (e - d) * (j + 1) / ny - .003, z - .10, z + r.uniform(-.002, .001), LIME, key_seed("pv", a, d, i, j), r=.009, grime=.45)
    mesh(ctx, "Paving")
def shot(name, eye, look, lens=30, figure=None):
    s = bpy.context.scene; cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.data.shift_x = cam.data.shift_y = 0; cam.location = eye; cam.rotation_euler = (Vector(look) - Vector(eye)).to_track_quat("-Z", "Y").to_euler(); f = bpy.data.objects["PV_Figure"]; f.hide_render = figure is None
    if figure: f.location = (*figure, start.z)
    s.render.filepath = f"{os.environ.get('ORRA_SCENE_DIR') or HERE + '/previews'}/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)
W, D, DD = "window", "door", "double_door"
def pins(x, w, sill, z=0.): return (x - w / 2 - G.HGX, G.HGY, z + sill + G.HGZ), (x + w / 2 + G.HGX, G.HGY, z + sill + G.HGZ)
def pair(name, x, w, sill, a, z=0.):
    """A pair of shutters on both sides of an opening, both turned open by the angle a."""
    l, r = pins(x, w, sill, z); one(name + "_Left", Matrix.Translation(l) @ angle(-a)); one(name + "_Right", Matrix.Translation(r) @ angle(a))
def court():                                               # V4: house wall round a yard, two floors
    start(ground=-.40); start.z = -.15; L = 9.6; lo = [op(1.35, 1.16, 2.24, D), op(1.35, 1.16, .44, W, 2.52), op(3.45, .94, .86, W, 1.10), disc(5.35, 2.02, .86), op(7.80, 2.20, 2.50, DD)]; up = [op(1.35, 1.04, 1.34, W, .85), op(3.45, 1.04, 1.44, W, .80, .26, "none", "window"), op(5.35, .94, 1.24, W, .85, 0, "none", "window"), op(7.80, 1.10, 1.40, W, .80, 0, "none", "window")]
    facade("ca", L, 3.2, lo); facade("cb", L, 2.7, up, v0=0, at=(0, 0, 3.2)); inside(L, 3.2); inside(L, 5.9, z=3.2); hx = 5.35; paving(-.8, L + .8, -4.2, -.012, holes=((hx - .65, hx + .65, -.78, -.10),))
    put("CourtDoor_Frame", (1.35, 0, 0)); put("FretTransom_Frame", (1.35, 0, 2.52)); put("ServingWindow_Frame", (3.45, 0, 1.10)); put("PetalWindow", (5.35, 0, 2.02)); put("BenchHatch_Box", (hx, 0, -.15)); put("GlazedSlidingDoor_Frame", (7.80, 0, 0))
    put("InwardCasement_Frame", (1.35, 0, 4.05), turn={"InwardCasement_LeafLeft": (Z, 70), "InwardCasement_LeafRight": (Z, -35)}); put("TileTroughLedge", (1.35, 0, 3.52)); pair("ArchedLouverPair", 3.45, 1.04, .80, 174, 3.2); put("PushOutLouver_Head", (5.35, 0, 4.05)); put("ClimberGrille", (7.80, 0, 4.00)); shot("court", (2.4, -9.6, 1.7), (4.75, 0, 2.75), 25, (6.55, -1.7))
def courtgate():                                           # V4: gate side of the yard with the store and the shop
    start(); L = 13.4; ops = [op(1.45, 1.96, 2.58, DD), op(4.20, 2.04, 2.64, DD), op(6.45, 1.14, 1.74, W, .80, .36), op(9.10, 2.44, 2.70, W, 0.), op(11.85, 1.24, 2.44, D, 0, .34)]; facade("cg", L, 3.5, ops); inside(L, 3.5); paving(-.8, L + .8, -4.2, -.012)
    put("NichePortal", (1.45, 0, 0)); put("CourtDoor_Frame", (1.45, .1, 0), turn={"CourtDoor_UpperLeaf": (Z, 0)}); put("SlattedYardDoor_Frame", (4.20, 0, 0), turn={"SlattedYardDoor_LeafLeft": (Z, -64)}); put("BranchLeadedWindow", (6.45, 0, .80)); put("FoldingShopWindow_Frame", (9.10, 0, 0)); put("TiledArchDoor_Frame", (11.85, 0, 0)); shot("courtgate", (5.6, -10.4, 1.65), (6.75, 0, 1.65), 25, (7.55, -1.5))
def trellis():                                             # V4: garden side with the climbing plant
    start(ground=0.); L = 6.4; ops = [op(1.9, 1.16, 2.24, D, 0, 0, "none", "door"), op(4.1, .66, 2.24, W, .55), op(5.35, .94, 1.24, W, .95, 0, "none", "window")]; facade("tr", L, 3.3, ops, v0=0.); inside(L, 3.3)
    put("TrellisFrame", (1.9, 0, 0)); put("LatticeClerestory", (4.1, 0, .55)); pair("PiercedShutter", 5.35, .94, .95, 164); shot("trellis", (1.5, -6.6, 1.6), (3.15, 0, 1.55), 28, (3.35, -1.0))
def seafront():                                            # V5: house on the water, two floors
    start(); L = 10.4; lo = [op(1.35, 1.20, 2.26, D), op(4.55, 2.44, 1.90, W, .60), op(8.45, 1.00, 1.40, W, .85)]; up = [op(1.35, 1.00, 1.40, W, .80, 0, "none", "window"), op(4.0, 1.00, 1.30, W, .85, 0, "none", "window"), op(6.05, 1.00, 1.20, W, .85), op(8.45, 1.00, 1.70, W, .60, .30, "stone")]
    facade("sf", L, 3.25, lo); facade("sg", L, 2.75, up, v0=0, at=(0, 0, 3.25)); inside(L, 3.25); inside(L, 6., z=3.25); paving(-.8, L + .8, -4.2, -.012)
    put("StormDoor_Frame", (1.35, 0, 0)); put("StormBoardShop_Window", (4.55, 0, .60), skip=("StormBoardShop_Board", "StormBoardShop_Bar")); put("StormCasement_Window", (8.45, 0, .85), turn={"StormCasement_StormSash": (X, -24)}); put("WindbreakLedge", (8.45, 0, .42)); pair("StormShutterPair", 1.35, 1.0, .80, 176, 3.25)
    for s in (-1, 1): one("StormShutterPair_WindHook", Matrix.Translation((1.35 + s * 1.20, 0, 3.25 + .80 + .30)) @ angle((0, 180 if s > 0 else 0, 0)))
    put("BasketGrille", (4.0, 0, 4.10)); put("CopperLouver_Frame", (6.05, 0, 4.10)); put("GuardedLeadedWindow", (8.45, 0, 3.85)); shot("seafront", (2.2, -10.2, 1.65), (5.1, 0, 2.85), 25, (3.0, -1.7))
def boathouse():                                           # V5: boat sheds with the sliding door, the hauled shutter and the hatch
    start(ground=-.40); start.z = -.15; L = 12.0; ops = [op(1.35, 1.10, 2.36, D, 0, .50), op(3.45, .80, .90, W, 1.00), op(5.75, 1.30, 2.30, D), op(9.45, .70, 2.20, W, .60), disc(11.05, 1.65, .64)]; facade("bh", L, 3.5, ops, "rubble"); inside(L, 3.5); hx, hy = 8.55, -2.05; paving(-.8, L + .8, -4.4, -.012, holes=((hx - .82, hx + .82, hy - .66, hy + .66),))
    put("SprayArchDoor_Frame", (1.35, 0, 0), turn={"SprayArchDoor_Leaf": (Z, -40)}); put("HauledShutter_Window", (3.45, 0, 1.0)); put("ClinkerSlider_Track", (5.75, 0, 0), turn={"ClinkerSlider_Leaf": (.60, 0, 0)}); put("FinnedClerestory", (9.45, 0, .60)); put("DeadlightWindow_Ring", (11.05, 0, 1.65)); put("BattenedHatch_Coaming", (hx, hy, -.15), skip=(("BattenedHatch_Cover", 1),)); shot("boathouse", (3.4, -9.6, 2.1), (6.0, 0, 1.35), 25, (4.5, -1.3))
def quaygate():                                            # V5: flood boards in the gate and in the worn portal
    start(); L = 12.6; ops = [op(1.95, 2.30, 2.80, DD), op(5.15, 1.96, 2.62, DD), op(8.10, 1.16, 2.24, D, 0, 0, "none", "door"), op(10.75, 1.00, 1.30, W, .90, 0, "none", "window"), op(5.15, 1.20, .46, W, 3.0)]; facade("qg", L, 3.9, ops, "rubble"); inside(L, 3.9); paving(-.8, L + .8, -4.2, -.012)
    put("SeaGateDoors_Frame", (1.95, 0, 0), skip=(("SeaGateDoors_FloodBoard", 2),)); put("SaltWornPortal", (5.15, 0, 0)); put("HoodedTransom_Frame", (5.15, 0, 3.0)); put("RopeCarvedFrame", (8.10, 0, 0)); l, r = pins(10.75, 1.0, .90); one("BarredShutter_Left", Matrix.Translation(l)); one("BarredShutter_Right", Matrix.Translation(r)); one("BarredShutter_Bar", Matrix.Translation(l) @ Matrix.Translation(G.PARTS["BarredShutter_Left"][1][1])); shot("quaygate", (4.6, -10.0, 1.65), (6.2, 0, 1.75), 25, (6.65, -1.4))
def oldhouse():                                            # V6: mended house, two floors
    start(); L = 10.6; lo = [op(1.35, 1.12, 2.24, D, 0, 0, "stone"), op(1.35, 1.20, .46, W, 2.62), op(3.75, .90, 1.30, W, .65), op(6.15, 1.16, 2.24, D, 0, 0, "none", "door"), op(8.85, 1.00, 1.30, W, .90, 0, "none", "window")]; up = [op(1.35, 1.04, 1.34, W, .85), op(3.75, 1.00, 1.30, W, .85, 0, "none", "window"), op(6.15, 1.00, 1.30, W, .85), op(8.85, 1.00, 1.40, W, .80, 0, "none", "window")]
    facade("oh", L, 3.3, lo); facade("oi", L, 2.7, up, v0=0, at=(0, 0, 3.3)); inside(L, 3.3); inside(L, 6., z=3.3); paving(-.8, L + .8, -4.2, -.012)
    put("PatchedPlankDoor_Frame", (1.35, 0, 0)); put("RehungTransom_Frame", (1.35, 0, 2.62)); put("ResizedKitchenWindow_Frame", (3.75, 0, 1.05)); put("SplicedCarvedFrame", (6.15, 0, 0)); put("CollaredGrille", (8.85, 0, .90)); put("MendedCasement_Frame", (1.35, 0, 4.15)); put("StrappedLedge", (1.35, 0, 3.66)); pair("OddShutterPair", 3.75, 1.0, .85, 176, 3.3); put("MendedBlind_Frame", (6.15, 0, 4.15)); pair("SplintedShutterPair", 8.85, 1.0, .80, 170, 3.3); shot("oldhouse", (3.0, -10.2, 1.65), (5.3, 0, 2.85), 25, (4.75, -1.7))
def oldyard():                                             # V6: mended store and workshop
    start(ground=-.40); start.z = -.15; L = 13.6; ops = [op(1.75, 2.00, 2.50, DD), op(4.05, .74, 2.10, W, .55), op(6.30, 2.00, 2.50, DD), op(11.7, 2.00, 2.62, DD)]; facade("oy", L, 3.6, ops, "rubble"); inside(L, 3.6); hx, hy = 9.35, -1.9; paving(-.8, L + .8, -4.4, -.012, holes=((hx - .70, hx + .70, hy - .60, hy + .60),))
    put("MendedWarehouseDoor_Frame", (1.75, 0, 0), turn={"MendedWarehouseDoor_LeafLeft": (Z, -58)}); put("SplintedClerestory", (4.05, 0, .55)); put("HalfRebuiltSlider_Track", (6.30, 0, 0)); put("PiecedPortal", (11.7, 0, 0)); put("ReboardedHatch_Kerb", (hx, hy, -.15)); shot("oldyard", (4.2, -10.6, 2.1), (6.7, 0, 1.4), 25, (5.0, -1.6))
def oldshop():                                             # V6: mended shop front
    start(); L = 9.8; ops = [op(1.75, 2.44, 1.90, W, .55), op(4.30, 1.20, 2.40, D, 0, .26, "stone"), op(6.55, 1.10, 1.70, W, .75, .36), disc(8.55, 1.75, .80)]; facade("os", L, 3.4, ops); inside(L, 3.4); paving(-.8, L + .8, -4.2, -.012)
    put("ReglazedDisplay", (1.75, 0, .55)); put("RestoredArchDoor_Frame", (4.30, 0, 0), turn={"RestoredArchDoor_Leaf": (Z, 26)}); put("MixedLeadedWindow", (6.55, 0, .75)); put("SegmentedRoundWindow", (8.55, 0, 1.75)); shot("oldshop", (3.9, -8.8, 1.6), (4.9, 0, 1.55), 27, (5.45, -1.2))
def roofs():                                               # storm glass, mended glass on a lean-to; the lantern on a flat roof
    start(ground=0.); a = 24.; L = 6.; facade("rf", L, 3.3, [op(1.5, 1.12, 2.20, D, 0, 0, "stone", "door"), op(4.3, 1.00, 1.30, W, .9, 0, "stone", "window")], "brick", v0=0.); ctx = Ctx(5); b = ctx.b; c, s_ = math.cos(math.radians(a)), math.sin(math.radians(a)); zt, y1 = 2.85, -.02; y0 = y1 - 2 * c; z0 = zt - 2 * s_
    for x in (0., 2., 4., 6.): bx(b, FL, x - .045, x + .045, y0 + .02, y0 + .11, 0, z0 - .13, TIMBER, 3, "w", r=.006)
    bx(b, FL, -.045, 6.045, y0 + .01, y0 + .12, z0 - .13, z0 - .02, TIMBER, 4, "u", r=.006); bx(b, FL, -.045, 6.045, -.09, -.001, zt - .20, zt - .09, TIMBER, 5, "u", r=.006)
    for x in range(7): G.beam(b, (x, y0 + .06, z0 - .035), (x, -.03, zt - .035), .05, .07, TIMBER, 20 + x)
    lx, ly = 3.0, 2.0; [bx(b, FL, x0, x1, q0, q1, 3.12, 3.30, LIME, 6, r=.004) for x0, x1, q0, q1 in ((0, lx - .55, .0, 4.0), (lx + .55, L, .0, 4.0), (lx - .55, lx + .55, .0, ly - .55), (lx - .55, lx + .55, ly + .55, 4.0))]; mesh(ctx, "Posts")
    for k in range(6): put("StormGlassPanel" if k % 3 != 1 else "MixedGlassPanel", (k + .5, y0, z0), (a, 0, 0))
    put("RoofLantern_Body", (lx, ly, 3.30)); shot("roofs", (-2.6, -6.6, 4.3), (2.7, -.1, 2.55), 28, (4.9, -3.0))
SCENES = dict(court=court, courtgate=courtgate, trellis=trellis, seafront=seafront, boathouse=boathouse, quaygate=quaygate, oldhouse=oldhouse, oldyard=oldyard, oldshop=oldshop, roofs=roofs)
if __name__ == "__main__":
    for n in PICK or SCENES: SCENES[n]()
