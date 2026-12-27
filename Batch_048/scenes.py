#!/usr/bin/env python3
"""Assembly pictures of Batch_048.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The meshes come from source/Batch_048.blend and stand on the connection points of the manifest, so the pictures also show how the parts go together. The ground, water, rock and
plain street slabs are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import json, math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Euler, Matrix, Vector
import generator as G, orra_core as core
from way_more import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_048.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK"); WATERMAT = []
def start(water=None, w=1280, h=720, samples=24, threads=2):
    bpy.ops.wm.open_mainfile(filepath=SRC); ME.clear()
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.name.startswith("ORRA-"): ME[o.name.split("_", 1)[1]] = o.data
        bpy.data.objects.remove(o)
    core.setup_render(*((960, 540, 8, threads) if QUICK else (w, h, samples // 2 + 4, threads))); bpy.context.scene.view_settings.exposure = .35; bpy.data.objects["PV_Ground"].hide_render = True; bpy.data.objects["PV_Cube1m"].hide_render = True
    m = bpy.data.materials.new("SceneWater"); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (.020, .034, .036, 1); p.inputs["Roughness"].default_value = .07; t = m.node_tree.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = 1.3; t.inputs["Detail"].default_value = 4; c = m.node_tree.nodes.new("ShaderNodeTexCoord"); u = m.node_tree.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value = .22; u.inputs["Distance"].default_value = .12
    l = m.node_tree.links; l.new(c.outputs["Object"], t.inputs["Vector"]); l.new(t.outputs[0], u.inputs["Height"]); l.new(u.outputs["Normal"], p.inputs["Normal"]); WATERMAT.clear(); WATERMAT.append(m)
    if water is not None: plane("SceneWater", (-160, 160, -200, 60), water, m)
def plane(name, r, z, mat): me = bpy.data.meshes.new(name); me.from_pydata([(r[0], r[2], z), (r[1], r[2], z), (r[1], r[3], z), (r[0], r[3], z)], [], [(0, 1, 2, 3)]); me.materials.append(mat); bpy.context.scene.collection.objects.link(bpy.data.objects.new(name, me))
def link(name, b): o = bpy.data.objects.new(name, core.to_mesh(name, b, f"{HERE}/textures")); bpy.context.scene.collection.objects.link(o)
HOLES = []; MAN = json.load(open(f"{HERE}/manifest.json"))
def paving(x0, x1, y0, y1, z=-.012, mat=LIME, d=.62):
    """Stand-in street floor of flat slabs, left open where HOLES (x0, x1, y0, y1) hold track."""
    b = PBuf(); y = y0; j = 0
    while y < y1 - .01:
        e = min(d, y1 - y); x = x0
        for l in split_len(x1 - x0, .8, 1.6, np.random.default_rng(7100 + j)):
            if not any(h[0] < x + l - .02 and h[1] > x + .02 and h[2] < y + e - .02 and h[3] > y + .02 for h in HOLES): block(b, (l - .010, e - .010, .10), (x + l / 2, y + e / 2, z - .05 - .002 * (j % 3)), mat=mat, seed=j * 91 + abs(int(x * 7)), r=.008, step=.3, amp=.002, grime=.6)
            x += l
        y += e; j += 1
    link("ScenePaving%g_%g" % (x0, y0), b)
def put(desc, at=(0, 0, 0), yaw=0., pitch=0., mirror=False, parts=True):
    M = Matrix.Translation(at) @ Matrix.Rotation(math.radians(yaw), 4, "Z") @ Matrix.Rotation(math.radians(pitch), 4, "Y") @ (Matrix.Scale(-1, 4, (1, 0, 0)) if mirror else Matrix.Identity(4)); o = bpy.data.objects.new("S_" + desc, ME[desc]); bpy.context.scene.collection.objects.link(o); o.matrix_world = M
    for d, p, y in (getattr(G, "PARTS", {}).get(desc, ()) if parts else ()): c = bpy.data.objects.new("S_" + d, ME[d]); bpy.context.scene.collection.objects.link(c); c.matrix_world = M @ Matrix.Translation(p) @ Euler([math.radians(q) for q in y]).to_matrix().to_4x4()
def shot(name, eye, look, lens=30, figure=None, sun=None):
    s = bpy.context.scene
    if sun: bpy.data.objects["PV_Sun"].rotation_euler = Vector(sun).to_track_quat("-Z", "Y").to_euler()          # direction of the light, for scenes that face away from the usual one
    cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.data.shift_x = cam.data.shift_y = 0; cam.data.clip_end = 600; cam.location = eye; cam.rotation_euler = (Vector(look) - Vector(eye)).to_track_quat("-Z", "Y").to_euler(); f = bpy.data.objects["PV_Figure"]; f.hide_render = figure is None
    if figure: f.location = figure
    s.render.filepath = f"{HERE}/previews/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)
def conn(desc, name): return next(c["pos_m"] for a in MAN["assets"] if a["name"].endswith("_" + desc) for c in a["snap"]["connections"] if c["name"] == name)

def rock(b, x0, x1, y0, y1, zt, zb, seed, n=26):
    """Stand-in cliff of rough blocks between two levels."""
    g = np.random.default_rng(seed)
    for i in range(n): s = g.uniform(1.0, 2.6, 3) * [1, 1, .8]; block(b, tuple(s), (g.uniform(x0, x1), g.uniform(y0, y1), g.uniform(zb, zt) - s[2] * .4), rot("z", g.uniform(0, 3)) @ rot("x", g.uniform(-.3, .3)), LIME, key_seed(seed, i), r=.12, step=.30, amp=.09, freq=2.2, chips=.05, moss=.4, grime=.5)
def shore(fn, r, step=.6, mat=None):
    """Stand-in ground with patches of moss and grass colour."""
    b = core.Buf(); core.field(b, *r, step, fn, mat or core.EARTH, lambda X_, Y_, Z_: np.stack([.1 + 0 * X_, .9 * np.clip(.55 + noise3(np.stack([X_.ravel() * .6, Y_.ravel() * .6, 0 * X_.ravel()], 1), 17).reshape(X_.shape), 0, 1), .3 + 0 * X_, .5 + 0 * X_], -1)); link("SceneBank", b)
def kerbs(xs, y, yaw=0):
    """Kerb run; every second piece is mirrored so that the odd stones do not repeat every 2 m."""
    for k, x in enumerate(xs): put("KerbRun_OddStones2m", (x + (0 if k % 2 == 0 else 2 if yaw == 0 else -2), y, 0), yaw, mirror=k % 2 == 1)
def on(p, yaw, q):
    """Point q of a piece that stands at p and is turned by yaw."""
    a = math.radians(yaw); return (p[0] + q[0] * math.cos(a) - q[1] * math.sin(a), p[1] + q[0] * math.sin(a) + q[1] * math.cos(a), p[2] + q[2])
def row(desc, n, p=(0, 0, 0), yaw=0., d=None):
    """n copies in a run; d = step (x, y, z) in the axes of the piece, taken from the module if left out."""
    d = d or next(a["snap"]["module_m"] for a in MAN["assets"] if a["name"].endswith("_" + desc))
    for i in range(n): put(desc, on(p, yaw, [q * i for q in (d[0], 0, d[2])]), yaw)
    return on(p, yaw, [q * n for q in (d[0], 0, d[2])])
def hill():
    """The bend road set climbing past terraces."""
    start(samples=36); p, a = row("SlopeRoad_Foot2m", 1, (-2, 0, 0), d=(2, 0, .08)), 0.; put("CobbleRoad_TrenchAndPatch", (-4, 0, 0)); row("SeaRoad_DiagonalGutter", 1, (-10, 0, 0))
    for k in range(3): put("BendRoad_R6_Left", p, a); put("KerbCurve_RisingInner", on(p, a, (0, 2, 0)), a); q = on(p, a, (4.0, -.928, .2513)); put("KerbCurve_RisingOuter", q, a + 210); p, a = on(p, a, conn("BendRoad_R6_Left", "end")), a + 30
    def g(X_, Y_):                                                                                  # stand-in ground: follows the climb round the middle of the bend at (0, 6)
        t, r = np.arctan2(X_, 6 - Y_), np.hypot(X_, Y_ - 6); h = np.where(t >= 0, np.minimum(t, 2.4) * .48, 1.152 * sstep(1.4, 2.8, -t)); s = sstep(.2, 3.6, r); h = h * s + .57 * (1 - s); d = np.where((X_ < 0) & (Y_ < 6), np.abs(Y_), np.where(X_ >= 0, np.abs(r - 6), 9)); road = sstep(2.02, 2.14, d)
        return h + .08 * np.clip((X_ + 2) / 2, 0, 1) - .16 + .25 * road + 2.42 * sstep(11.45, 11.6, r) * (t > 0) * sstep(.05, .20, t) * sstep(2.0, 1.4, t) + .05 * noise3(np.stack([X_.ravel() * .7, Y_.ravel() * .7, 0 * X_.ravel()], 1), 5).reshape(X_.shape) * road
    shore(g, (-24, 26, -14, 26), .14); st = 2 * math.asin(2 / 9.4)
    for k in range(4): t = .16 + k * st; put("TerraceWall_ThreeBeds", (9.4 * math.sin(t), 6 - 9.4 * math.cos(t), .02 + .48 * t), math.degrees(t + st / 2) + 180, mirror=True)
    kerbs([-8, -6, -4, -2], -2., 180); kerbs([-10, -8, -6, -4], 2.); put("KerbRun_OddStones2m", (0, -2., .08), 180, 2.29); put("KerbRun_OddStones2m", (-2, 2., 0), 0, -2.29)
    shot("hill", (-6.6, -1.0, 1.75), (4.4, 2.75, .9), 25, (3.2, .9, .27), (.62, -.42, -.42))
def harbour():
    """Harbour wall with the water stair, sea wall, tide causeway and splash walk."""
    start(water=-.35, samples=36); row("HarbourWall_Plain2m", 3, (-6, 0, 0)); put("HarbourWall_WaterStair", (0, 0, 0)); row("HarbourWall_Plain2m", 4, (4, 0, 0)); put("Outfall_TideFlap", (13.7, .3, -.1)); shore(lambda X_, Y_: 3.0 - 1.25 * sstep(12., 12.6, X_) * sstep(4., 1.5, Y_) - 3.6 * sstep(1.3, .9, Y_) - .35 * sstep(-1.5, -5, Y_) + 0 * X_, (-26, 34, -8, 22), .5, GRIT)
    p = row("SplashWalk_LongSlats", 5, (-9, -5.4, .55)); put("TideCauseway_ThreeMouths", (3.4, -5.4, .62)); row("SeaWall_CurledCoping", 5, (15.4, .3, -.3)); put("SeaWall_EndPier", (25.4, .3, -.3)); shot("harbour", (19.0, -8.6, 2.7), (6.6, -1.2, .75), 24, (7.0, -5.3, .62))
def gorge():
    """Three ways over a cut in the hill: the hanging bridge on a slope, the bridge with uneven feet and the iron middle."""
    start(water=-4.2, samples=36); put("SlopeBridge_RungDeck", (0, 0, 0)); put("RampantBridge_Steps", (1.5, 8, .2)); put("Hairpin_Bastion", (-3.6, -4.8, .0), 180)
    g = lambda X_, Y_: -.06 - 5.6 * sstep(-.3, 2.2, X_ + .5 * np.sin(Y_ * .5)) * sstep(9.4, 7.0, X_ + .4 * np.sin(Y_ * .6)) + 1.8 * sstep(6., 9.2, X_) + .10 * noise3(np.stack([X_.ravel() * .8, Y_.ravel() * .8, 0 * X_.ravel()], 1), 31).reshape(X_.shape) * sstep(0, 3, np.abs(Y_)); shore(g, (-24, 34, -26, 34), .5)
    b = PBuf(); rock(b, .2, 2.0, -6, 14, -.9, -4.4, 5, 22); rock(b, 7.6, 9.4, -6, 14, .2, -4.4, 8, 26); link("SceneRocks", b); shot("gorge", (-3.6, -7.2, 2.3), (4.6, 1.6, .3), 25, (4.6, .0, .3))
def stair():
    """Gate and bays of the covered hill stair next to the forked stair."""
    start(samples=36); put("HillGate_SteppedRoofs", (0, 0, 0)); p = conn("HillGate_SteppedRoofs", "bays"); row("HillGate_Bay", 5, tuple(p)); g = lambda X_, Y_: np.where(np.abs(Y_) < 1.9, np.clip((X_ - .7) * .4444, 0, 3.2) - .32 * (X_ > .7) - .06, np.where((Y_ < -1.9) & (Y_ > -10.4), 3.08 * sstep(3.1, 3.25, X_), np.clip((X_ - .7) * .4444, 0, 3.2)) - .06); shore(g, (-16, 26, -20, 24), .15)
    row("TerraceWall_TiePlates", 2, (2.0, -2.2, 0), -90); put("TerraceWall_RakingShore", (1.98, -5.0, 0), -90); put("CobbleRoad_LooseSetts", (-.6, 3.0, -.03), 20); paving(-14, -.02, -14, 14); shot("stair", (-6.2, 3.8, 1.75), (2.4, -1.0, 1.7), 25, (-1.3, .3, 0), (.62, .40, -.42))
def mended():
    """A street that was opened and patched, with a propped wall and the mended stair."""
    start(samples=36); put("SeaRoad_DiagonalGutter", (-4, 0, 0)); put("WetCrossing_DryTable", (0, 0, 0)); put("CobbleRoad_TrenchAndPatch", (6, 0, 0)); put("SettCrossing_FilledRails", (8, 0, 0)); put("CobbleRoad_TrenchAndPatch", (14, 0, 0), 180); put("CurbCut_PlatedRamp", (4.4, 2.0, 0))
    kerbs([-3.6, -1.6, .4, 2.4, 6.8, 8.8, 10.8, 12.8, 14.8], 2.16); kerbs(range(-2, 18, 2), -2.16, 180); HOLES.clear()
    paving(-14, 4.39, 2.17, 3.19, .12); paving(6.81, 24, 2.17, 3.19, .12); paving(-14, -.01, 3.21, 5.19, .12); paving(12.01, 24, 3.21, 5.19, .12); paving(-14, 24, -6, -2.17, .12); paving(.2, 3.8, 4.7, 5.25, .12, d=.55)
    [put("FlagPath_CrampedFlags", (x, 4.2, .12), y) for x, y in ((1., 0), (3., 180), (5., 90), (7., 0), (9., 180), (11., 90))]; row("TerraceWall_TiePlates", 2, (4., 5.25, .1)); put("TerraceWall_TiePlates", (4.0, 10.3, .1), -90); put("StairLanding_TimberFlight", (2.0, 5.3, .12), 90); put("TerraceWall_RakingShore", (10.2, 5.2, .1))
    put("CobbleRoad_LooseSetts", (8.6, 3.6, .12), 30); put("FlagPath_SpareFlags", (4.7, 4.5, .12), 170); put("Boardwalk_BoardStack", (11.6, 3.4, .12), 4)
    shore(lambda X_, Y_: -.16 + 1.42 * (Y_ > 9.3) * (X_ < 4) + 3.3 * sstep(6.45, 6.6, Y_) * ((X_ > 5.0) & (X_ < 11.9)), (-16, 30, -16, 24), .25, GRIT); shot("mended", (-1.6, -1.9, 1.75), (6.2, 3.3, .75), 25, (6.2, 3.7, .12))
def stream():
    """Path pieces at a stream: iron middle, boarded mud, brushwood bank, mended low wall and the propped rope bridge."""
    start(water=-1.72, samples=36); put("Footbridge_IronMiddle", (0, 0, 0)); [put("EarthPath_BoardedMud" if i == 0 else "EarthPath_FascineBank", (-1. - 2 * i if i == 0 else -2 - 2 * i, 0, .02)) for i in range(4)]; put("RopeDeck_ProppedSpan", (-1.2, 9.4, .55)); row("LowWall_BrickBreach", 4, (-9.4, 1.5, -.04))
    g = lambda X_, Y_: -.08 - 2.2 * sstep(.4, 1.4, X_ + .4 * np.sin(Y_ * .5)) * sstep(5.8, 4.7, X_ + .4 * np.sin(Y_ * .4)) + .06 * noise3(np.stack([X_.ravel() * .8, Y_.ravel() * .8, 0 * X_.ravel()], 1), 31).reshape(X_.shape) + .63 * sstep(1.72, 1.84, Y_) * (X_ < 1) * np.maximum(sstep(-1.45, -1.60, X_), sstep(3., 5., Y_)) + .63 * sstep(4.6, 6.4, X_) * sstep(3., 5., Y_) + .10 * sstep(-3.3, -3.0, X_) * sstep(-.6, -1., X_) * sstep(-1.0, -1.2, Y_); shore(g, (-24, 34, -26, 34), .16); b = PBuf(); rock(b, .6, 1.4, -10, -3, -1.0, -2.0, 5, 9); rock(b, 5.2, 6.2, -10, -3, -1.0, -2.0, 9, 9); link("SceneRocks", b); shot("stream", (-5.0, -4.7, 1.75), (2.7, 1.0, -.35), 25, (3.0, .1, 0))
if __name__ == "__main__":
    for f in (hill, harbour, gorge, stair, mended, stream):
        if not PICK or f.__name__ in PICK: f()
