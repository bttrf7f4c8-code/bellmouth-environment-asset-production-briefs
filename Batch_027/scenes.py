#!/usr/bin/env python3
"""Assembly pictures of Batch_027.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The meshes come from source/Batch_027.blend and stand on the connection points of the manifest, so the pictures also show how the parts go together. Paving, plain walls and
the ground are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import json, math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import generator as G, orra_core as core
from way_base import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_027.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK"); WATERMAT = []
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
def bank(x0, x1, y0, y1, fn, mat=GRIT, step=.5):
    """Stand-in ground."""
    b = core.Buf(); core.field(b, x0, x1, y0, y1, step, fn, mat); link("SceneBank", b)
def put(desc, at=(0, 0, 0), yaw=0., pitch=0., mirror=False, parts=True):
    M = Matrix.Translation(at) @ Matrix.Rotation(math.radians(yaw), 4, "Z") @ Matrix.Rotation(math.radians(pitch), 4, "Y") @ (Matrix.Scale(-1, 4, (1, 0, 0)) if mirror else Matrix.Identity(4)); o = bpy.data.objects.new("S_" + desc, ME[desc]); bpy.context.scene.collection.objects.link(o); o.matrix_world = M
    for d, p, y in (getattr(G, "PARTS", {}).get(desc, ()) if parts else ()): c = bpy.data.objects.new("S_" + d, ME[d]); bpy.context.scene.collection.objects.link(c); c.matrix_world = M @ Matrix.Translation(p) @ Matrix.Rotation(math.radians(y), 4, "Z")
def shot(name, eye, look, lens=30, figure=None):
    s = bpy.context.scene; cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.data.shift_x = cam.data.shift_y = 0; cam.data.clip_end = 600; cam.location = eye; cam.rotation_euler = (Vector(look) - Vector(eye)).to_track_quat("-Z", "Y").to_euler(); f = bpy.data.objects["PV_Figure"]; f.hide_render = figure is None
    if figure: f.location = figure
    s.render.filepath = f"{HERE}/previews/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)
def conn(desc, name): return next(c["pos_m"] for a in MAN["assets"] if a["name"].endswith("_" + desc) for c in a["snap"]["connections"] if c["name"] == name)

def rock(b, x0, x1, y0, y1, zt, zb, seed, n=26):
    """Stand-in cliff of rough blocks between two levels."""
    g = np.random.default_rng(seed)
    for i in range(n): s = g.uniform(1.0, 2.6, 3) * [1, 1, .8]; block(b, tuple(s), (g.uniform(x0, x1), g.uniform(y0, y1), g.uniform(zb, zt) - s[2] * .4), rot("z", g.uniform(0, 3)) @ rot("x", g.uniform(-.3, .3)), LIME, key_seed(seed, i), r=.12, step=.30, amp=.09, freq=2.2, chips=.05, moss=.4, grime=.5)
def shore(fn, r, step=.6, mat=None): bank(*r, fn, mat or core.EARTH, step)
def river():
    """The stone bridge with its piers, flood arches and clamped pipe."""
    start(water=-5., samples=36); put("StoneBridge_FloodArch_RoundDoor", (0, 0, 0), 180); put("StoneBridge_RiverPier", (0, 0, 0)); put("StoneBridge_RiverSpan9m", (2, 0, 0)); put("StoneBridge_RiverPier", (11, 0, 0)); put("StoneBridge_FloodArch_RoundDoor", (13, 0, 0)); put("StoneBridge_ClampedPipe", (11 - 2.36, 0, 0))
    f = lambda X_, Y_: -5.45 + 3.6 * sstep(15.5, 21, X_ + .5 * np.sin(Y_ * .35)) + 3.6 * sstep(-2.5, -8, X_ + .5 * np.sin(Y_ * .3)) + .10 * noise3(np.stack([X_.ravel() * .8, Y_.ravel() * .8, 0 * X_.ravel()], 1), 31).reshape(X_.shape); shore(f, (-30, 45, -26, 40)); b = PBuf(); rock(b, 15, 21, -8, -4, -4.6, -5.2, 5, 9); rock(b, -9, -3.5, -9, -4, -4.4, -5.2, 9, 9); link("SceneRocks", b); shot("river", (2.2, -17.5, -3.35), (7.6, 0, -2.0), 24, (6.2, -1.2, 0))
def strata(b, x, y0, y1, z0, z1, side, seed):
    """Stand-in cliff: beds of limestone, one above the other. side = +1 looks to +X."""
    g = np.random.default_rng(seed); z = z0; k = 0
    while z > z1:
        h = g.uniform(.45, 1.15); y = y0 + g.uniform(-1., 0); set_ = side * (.16 * k + g.uniform(-.25, .25))
        while y < y1: l = g.uniform(1.6, 3.6); block(b, (3.0, l + .02, h + .02), (x + set_ - side * 1.5 + g.uniform(-.14, .14), y + l / 2, z - h / 2), mat=LIME, seed=key_seed(seed, k, round(y, 2)), r=.06, step=.30, amp=.05, freq=2, chips=.05, moss=.25, grime=.5); y += l
        z -= h; k += 1

def gorge():
    """The pipe bridge from the path, as in the concept picture."""
    start(water=-15., samples=36); X_ = [0, 8, 9.6, 17.6, 25.6, 33.6]; [put(d, (x, 0, 0)) for d, x in zip(("PipeBridge_Approach_Anchors", "PipeBridge_Tower", "PipeBridge_Span_1of3", "PipeBridge_Span_2of3", "PipeBridge_Span_3of3", "PipeBridge_Tower"), X_)]
    f = lambda X__, Y_: -.45 - 16. * sstep(8.6, 12.5, X__ + .6 * np.sin(Y_ * .4)) * sstep(34.8, 30.8, X__ + .6 * np.sin(Y_ * .5 + 1)); shore(f, (-14, 70, -40, 40), .7); b = PBuf(); strata(b, 10.2, -16, 16, -.75, -11, 1, 3); strata(b, 32.9, -18, 24, -.75, -13, -1, 4); link("SceneRocks", b); shot("gorge", (3.6, -7.6, 2.5), (18, .6, .9), 24, (13.2, -.2, 0))
def deck():
    """On the deck of the pipe bridge."""
    start(water=-15., samples=36); X_ = [0, 8, 9.6, 17.6, 25.6, 33.6]; [put(d, (x, 0, 0)) for d, x in zip(("PipeBridge_Approach_Anchors", "PipeBridge_Tower", "PipeBridge_Span_1of3", "PipeBridge_Span_2of3", "PipeBridge_Span_3of3", "PipeBridge_Tower"), X_)]
    f = lambda X__, Y_: -.45 - 16. * sstep(8.6, 12.5, X__) * sstep(34.8, 30.8, X__); shore(f, (-14, 70, -40, 40), .7); shot("deck", (6.6, -.75, 1.68), (20, 1.0, .85), 26, (17.6, -.1, 0))
def covered():
    """Covered cart bridge with three bays, service road and garden walls in front."""
    start(water=-3.2, samples=36); put("CoveredCartBridge_StoneGate"); [put("CoveredCartBridge_LatticeBay3m", (2.45 + 3 * i, 0, 0)) for i in range(4)]; put("CoveredCartBridge_StoneGate", (2.45 * 2 + 12, 0, 0), 180); [put("FlagRoad_CartTracks", (-.36 - 4 * (i + 1), 0, 0)) for i in range(3)]
    f = lambda X_, Y_: -.10 - 3.6 * sstep(1.6, 4.4, X_ + .4 * np.sin(Y_ * .6)) * sstep(15.4, 12.6, X_ + .4 * np.sin(Y_ * .5)); shore(f, (-20, 40, -24, 30), .5); [put("DryWall_LeaningCoping", (-2.6 - 2 * (i + 1), 2.5, -.08)) for i in range(4)]; shot("covered", (-9.2, -8.4, 1.9), (4.2, .2, 1.7), 24, (-3.2, -.6, 0))
def terrace():
    """High terrace wall, stepped street, landing and promenade wall."""
    start(samples=36); shore(lambda X_, Y_: -.06 + 0 * X_, (-30, 30, -20, 9), 1., GRIT); [put("TerraceWall_BlindArch", (x, 4, 0)) for x in (-12, -8, 4, 8)]; put("StairLanding_LampPillars", (0., 0, 0), 90); [put("PromenadeWall_PierAndRails", (x, -1.8, 0)) for x in (-11.4, -8.4, -5.4)]; [put("GravelRoad_GrassCentre", (x, -4.4, 0)) for x in (-12, -8, -4, 0, 4, 8)]; shot("terrace", (-8.6, -9.8, 1.8), (.6, 2.6, 1.9), 24, (1.2, -1.4, 0))
def garden():
    """The small path pieces around a ditch."""
    start(water=-1.05, samples=36); f = lambda X_, Y_: -.045 - 1.25 * sstep(-.7, .1, X_) * sstep(6.1, 5.3, X_); shore(f, (-16, 20, -12, 14), .4, core.EARTH); put("ClapperBridge_ThreeSlabs", (0, 0, 0)); [put("GravelWalk_BoardEdge", (-2 * (i + 1), 0, 0)) for i in range(4)]; put("CoveredWalk_Entrance", (-1.0, 5.2, 0)); [put("CoveredWalk_Bay2m", (.8 + 2 * i, 5.2, 0)) for i in range(2)]; put("CoveredWalk_Entrance", (6.6, 5.2, 0), 180); [put("GrassPath_TroddenLine", (-3 - 2 * i, 5.2, 0)) for i in range(3)]; [put("DryWall_LeaningCoping", (-8 + 2 * i, 2.0, 0)) for i in range(3)]; put("PlankWalk_OneRail", (1.8, -3.2, -.1)); put("PlankWalk_OneRail", (3.8, -3.2, -.1)); shot("garden", (-6.8, -5.2, 1.75), (1.6, 1.6, .55), 24, (3.0, .1, -.02))
if __name__ == "__main__":
    for f in (river, gorge, deck, covered, terrace, garden):
        if not PICK or f.__name__ in PICK: f()
