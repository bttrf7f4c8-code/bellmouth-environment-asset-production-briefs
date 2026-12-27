#!/usr/bin/env python3
"""Assembly pictures of Batch_066.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The meshes come from source/Batch_066.blend and stand on the connection points of the manifest, so the pictures also show how the parts go together. Paving, plain walls,
windows and tables are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import json, math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import generator as G, orra_core as core
from wy_base import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_066.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK"); WATERMAT = []; OUT = os.environ.get("ORRA_OUT", f"{HERE}/previews")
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
def all_textures():
    """Folder of links: this batch first, then the other batches of the repository (the stand-ins use a few of their textures)."""
    import glob, tempfile
    d = tempfile.mkdtemp(prefix="orra_tex_")
    for f in sorted(glob.glob(f"{HERE}/textures/*.png")) + sorted(glob.glob(f"{HERE}/../Batch_*/textures/*.png"), reverse=True):
        q = os.path.join(d, os.path.basename(f))
        if not os.path.exists(q): os.symlink(os.path.abspath(f), q)
    return d
TEX = all_textures()
def link(name, b): o = bpy.data.objects.new(name, core.to_mesh(name, b, TEX)); bpy.context.scene.collection.objects.link(o)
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
    s.render.filepath = os.path.join(OUT, f"_assembly_{name}.png"); bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)

def wall(x0, x1, y, h, t=.45, doors=()):
    """Stand-in house wall, face at y, on a stone foot that stops at the doors (middle, width)."""
    m = bpy.data.materials.new("ScenePlaster"); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (.56, .47, .36, 1); p.inputs["Roughness"].default_value = .9; me = bpy.data.meshes.new("SceneWallFace"); me.from_pydata([(x0, y, 0), (x1, y, 0), (x1, y, h), (x0, y, h), (x0, y + t, 0), (x1, y + t, 0), (x1, y + t, h), (x0, y + t, h)], [], [(0, 1, 2, 3), (3, 2, 6, 7), (4, 7, 6, 5), (0, 3, 7, 4), (1, 5, 6, 2)]); me.materials.append(m); bpy.context.scene.collection.objects.link(bpy.data.objects.new("SceneWallFace", me))
    b = PBuf(); E = [x0] + [e for x, w in sorted(doors) for e in (x - w / 2 - .09, x + w / 2 + .09)] + [x1]; [coursed(b, (A([0, y - .03, 0]), np.stack([X, Z, -Y], 1)), a, c - a, [.28, .27], .6, 1., 11 + i, 0., depth=.10, spacing=.12) for i, (a, c) in enumerate(zip(E[::2], E[1::2]))]; link("SceneWall%g" % x0, b)
def conn(desc, name): return next(c["pos_m"] for a in MAN["assets"] if a["name"].endswith("_" + desc) for c in a["snap"]["connections"] if c["name"] == name)
def side_wall(x, y0, y1, h, sgn):
    """Stand-in house wall along Y; its face looks to sgn * X."""
    m = bpy.data.materials.get("ScenePlaster") or bpy.data.materials.new("ScenePlaster"); me = bpy.data.meshes.new("SceneSideWall"); t = -sgn * .45; me.from_pydata([(x, y0, 0), (x, y1, 0), (x, y1, h), (x, y0, h), (x + t, y0, 0), (x + t, y1, 0), (x + t, y1, h), (x + t, y0, h)], [], [(0, 1, 2, 3), (4, 5, 6, 7), (3, 2, 6, 7), (0, 3, 7, 4), (1, 5, 6, 2)]); me.materials.append(m); bpy.context.scene.collection.objects.link(bpy.data.objects.new("SceneSideWall", me))
def lamp(p, watt, r=.06, color=(1., .62, .30)): l = bpy.data.lights.new("SceneLamp", "POINT"); l.energy = watt; l.color = color; l.shadow_soft_size = r; o = bpy.data.objects.new("SceneLamp", l); o.location = p; bpy.context.scene.collection.objects.link(o)


def lights(desc, at, watt, yaw=0., only=None):
    """Point lights on the light points of a mesh."""
    a = math.radians(yaw)
    for c in next(q for q in MAN["assets"] if q["name"].endswith("_" + desc))["snap"]["connections"]:
        if c["name"].startswith("light") and (only is None or c["name"] in only): p = c["pos_m"]; lamp((at[0] + p[0] * math.cos(a) - p[1] * math.sin(a), at[1] + p[0] * math.sin(a) + p[1] * math.cos(a), at[2] + p[2]), watt, .05)
def dim(k):
    """Turn the sun and the sky down for an evening picture."""
    for o in bpy.data.objects:
        if o.type == "LIGHT" and o.data.type == "SUN": o.data.energy *= k
    for n in bpy.context.scene.world.node_tree.nodes:
        if n.type == "BACKGROUND": n.inputs["Strength"].default_value *= k


def soft(p, look, watt, size=2.4, color=(1., .86, .70)):
    """Large soft light, as if from a window or an open door."""
    l = bpy.data.lights.new("SceneSoft", "AREA"); l.energy = watt; l.size = size; l.color = color; o = bpy.data.objects.new("SceneSoft", l); o.location = p; o.rotation_euler = (Vector(look) - Vector(p)).to_track_quat("-Z", "Y").to_euler(); bpy.context.scene.collection.objects.link(o)
def boards_floor(x0, x1, y0, y1):
    """Stand-in floor of planks along X."""
    b = PBuf(); g = np.random.default_rng(5); y = y0; k = 0
    while y < y1 - .01: w = min(g.uniform(.16, .21), y1 - y); beam(b, (x0, y + w / 2, -.020), (x1, y + w / 2, -.020), w - .003, .036, TIMBER, 40 + k, r=.003, step=(.5, .06, .03), amp=.0008, grime=.5); y += w; k += 1
    link("SceneBoards", b)
def bench(x0, x1, y, z, d=.6):
    """Stand-in table top."""
    b = PBuf(); top_boards(b, x0, x1, y - d / 2, y + d / 2, z, .05, 4, 77); [beam(b, (x, y + s * (d / 2 - .06), 0), (x, y + s * (d / 2 - .06), z - .05), .07, .07, OILED, 78, up=X, **OK) for x in (x0 + .1, x1 - .1) for s in (-1, 1)]; link("SceneBench", b)


def seat(x0, x1, y0, y1, h):
    """Stand-in built-in bench."""
    b = PBuf(); block(b, (x1 - x0, y1 - y0, h - .03), ((x0 + x1) / 2, (y0 + y1) / 2, (h - .03) / 2), np.eye(3), OILED, 91, r=.004, step=(.6, .3, .3), amp=0.); block(b, (x1 - x0 + .03, y1 - y0 + .03, .03), ((x0 + x1) / 2, (y0 + y1) / 2, h - .015), np.eye(3), TIMBER, 92, r=.004, step=(.3, .3, .03), amp=.0006, grime=.4); link("SceneSeat%g" % x0, b)
def opening(x, z0, w, h, y=0., bright=1.6, yaw=0.):
    """Stand-in window (z0 > 0) or doorway: a pale or dark panel in a wooden frame on the wall face."""
    m = bpy.data.materials.new("SceneSky"); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (.03, .03, .035, 1); p.inputs["Emission Color"].default_value = (1., .80, .58, 1); p.inputs["Emission Strength"].default_value = bright
    M = Matrix.Translation((x, y, 0)) @ Matrix.Rotation(math.radians(yaw), 4, "Z"); me = bpy.data.meshes.new("SceneOpening"); me.from_pydata([(-w / 2, -.004, z0), (w / 2, -.004, z0), (w / 2, -.004, z0 + h), (-w / 2, -.004, z0 + h)], [], [(0, 1, 2, 3)]); me.materials.append(m); o = bpy.data.objects.new("SceneOpening", me); o.matrix_world = M; bpy.context.scene.collection.objects.link(o)
    b = PBuf(); k = .07; [beam(b, (s * (w / 2 + k / 2), -.012, z0 - (k if z0 else 0)), (s * (w / 2 + k / 2), -.012, z0 + h + k), k, .024, CREAM, 60 + s, up=-Y) for s in (-1, 1)]; [beam(b, (-w / 2, -.012, z), (w / 2, -.012, z), k, .024, CREAM, 63, up=-Y) for z in ([z0 - k / 2] if z0 else []) + [z0 + h + k / 2]]
    if z0: beam(b, (0, -.010, z0), (0, -.010, z0 + h), .035, .020, CREAM, 66, up=-Y); beam(b, (-w / 2, -.009, z0 + h * .62), (w / 2, -.009, z0 + h * .62), .030, .018, CREAM, 67, up=-Y)
    o = bpy.data.objects.new("SceneFrame", core.to_mesh("SceneFrame", b, TEX)); o.matrix_world = M; bpy.context.scene.collection.objects.link(o)
def pair(desc, child, cname, at, yaw=0., turn=0.):
    """A piece with its companion on the connection point `cname`."""
    put(desc, at, yaw); p = conn(desc, cname); a = math.radians(yaw); put(child, (at[0] + p[0] * math.cos(a) - p[1] * math.sin(a), at[1] + p[0] * math.sin(a) + p[1] * math.cos(a), at[2] + p[2]), yaw + turn)
def room(w, d, h=2.75, planks=True, sun=.66):
    start(samples=56); dim(sun); boards_floor(0, w, -d, 0) if planks else paving(0, w, -d, 0); wall(0, w, 0, h); side_wall(0, -d, 0, h, 1); side_wall(w, -d, 0, h, -1)
EYE = ((3.4, -6.6, 1.65), (3.4, -.9, 1.0), 20)
def borrow(batch, full):
    """One mesh of an earlier batch, for company only. Needs source/<batch>.blend of that batch."""
    key = full.split("_", 1)[1]
    if key in ME: return True
    f = f"{HERE}/../{batch}/source/{batch}.blend"
    if not os.path.exists(f): return False
    with bpy.data.libraries.load(f, link=False) as (src, dst): dst.objects = [n for n in src.objects if n == full]
    for o in dst.objects: ME[key] = o.data; bpy.data.objects.remove(o)
    for im in bpy.data.images:
        q = os.path.join(TEX, os.path.basename(im.filepath.replace("\\", "/")))
        if im.filepath and os.path.exists(q): im.filepath = q
    return key in ME
def square(x0=-4.6, x1=4.6, yw=1.7, sun=1., samples=52, h=3.6, doors=()):
    """Paved place in front of a plain house wall."""
    start(samples=samples); dim(sun); paving(x0, x1, -6.4, yw); wall(x0, x1, yw, h, doors=doors)
def hook_arm(x, y, z, l=.95):
    """Stand-in beam that comes out of the wall at y; returns the point below its end."""
    b = PBuf(); beam(b, (x, y + .05, z + .075), (x, y - l, z + .075), .09, .12, OILED, 301, **OK); beam(b, (x, y + .02, z - .50), (x, y - .52, z + .02), .06, .07, OILED, 302, **OK); link("SceneArm%g" % x, b); return (x, y - l + .10, z)
def wet(spots):
    """Stand-in puddles."""
    b = PBuf(); [stain(b, (x, y, .0008), rx, ry, 400 + i, WATER, .0014, 60) for i, (x, y, rx, ry) in enumerate(spots)]; link("ScenePuddles", b)

def table(x0, x1, y, z, d=.62, legs=True):
    """Stand-in plank table."""
    b = PBuf(); [beam(b, (x0, y + (j - 1) * d / 3, z - .020), (x1, y + (j - 1) * d / 3, z - .020), d / 3 - .004, .038, OILED, 500 + j, up=Z, **OK) for j in range(3)]; [beam(b, (x, y + e * (d / 2 - .06), 0), (x, y + e * (d / 2 - .06), z - .04), .07, .07, OILED, 510 + e, up=X, **OK) for x in (x0 + .10, x1 - .10) for e in (-1, 1)]; [beam(b, (x0 + .06, y + e * (d / 2 - .06), z - .10), (x1 - .06, y + e * (d / 2 - .06), z - .10), .03, .10, OILED, 520 + e, up=Z, **OK) for e in (-1, 1)]; link("SceneTable%g_%g" % (x0, y), b)

def hang_beam(x0, x1, y, z, posts=()):
    """Stand-in beam of an arcade, its underside at z, on square posts."""
    b = PBuf(); beam(b, (x0, y, z + .11), (x1, y, z + .11), .16, .22, OILED, 610, up=Z, **OK); [beam(b, (x, y, 0), (x, y, z), .16, .16, OILED, 611 + i, up=X, **OK) for i, x in enumerate(posts)]; link("SceneBeam", b)
def rail(x0, x1, y, h=.95):
    """Stand-in quay railing of iron pipe."""
    b = PBuf(); [rod(b, (x0, y, z), (x1, y, z), .022, GIRON, 620, 14) for z in (h, h * .5)]; [rod(b, (x, y, 0), (x, y, h), .024, GIRON, 621 + i, 14) for i, x in enumerate(np.linspace(x0, x1, max(2, int((x1 - x0) / 1.4) + 1)))]; link("SceneRail%g" % x0, b)
def field_ground(x0, x1, y0, y1, path=None):
    """Stand-in open ground: mossy earth with low waves, flat within 1.5 m of every piece, and an earth track."""
    f = lambda x, y: -.012 + .05 * np.clip((y - 2.2) / 6, 0, 1) * (np.sin(x * .7) + np.cos(y * .9 + x * .3)); bank(x0, x1, y0, y1, f, GRIT, .5)
    if path: b = PBuf(); x, y, w, d = (path[0] + path[1]) / 2, (path[2] + path[3]) / 2, path[1] - path[0], path[3] - path[2]; block(b, (w, d, .02), (x, y, -.016), np.eye(3), EARTH, 640, r=.004, step=(.5, .5, .02), amp=.004); link("SceneTrack", b)

def sheltered_lane():
    """V4: signs with their own shelter along a house wall."""
    square(-5.4, 5.4, 0., h=4.3, doors=((-1.75, 1.), (2.15, 1.5), (4.55, 1.24))); y = -.002; opening(-1.75, 0, 1.0, 2.15, 0., .045); opening(2.15, 0, 1.5, 2.2, 0., .045); put("MarketArrow_StripedAwning", (-4.35, y, 2.35)); put("LanternNumber_StoneShelf", (-2.95, y, 1.85)); put("ClinicShell_CopperHood", (-.45, y, 1.62)); put("SchoolPorch_LetterBlocks", (2.15, y, 2.36)); opening(4.55, 0, 1.24, 2.15, 0., .045); put("LibraryFanlight_GiltLetters", (4.55, y, 2.30))
    shot("sheltered_lane", (.0, -6.6, 1.70), (.0, -.1, 1.86), 21, (.55, -1.75, 0))
def sheltered_yard():
    """V4: wall pieces in a covered yard."""
    square(-5.4, 5.6, 0., h=4.0); y = -.002; put("WaterNiche_CopperDrop", (-4.15, y, 1.05)); put("CraftsShadowBox_RealTools", (-2.75, y, 1.95)); put("MapCabinet_TwoDoors", (-.95, y, 1.50)); put("FerryCase_SlidingGlass", (1.35, y, 1.50)); put("ClosureRoller_ThreeSided", (2.95, y, 1.25)); put("HallBanner_Crossbar", (4.10, y, 3.10))
    shot("sheltered_yard", (.15, -6.5, 1.66), (.15, -.1, 1.62), 21, (-2.45, -1.65, 0))
def harbor_arcade():
    """V4: hanging pieces under an arcade beam."""
    square(-3.6, 3.6, 1.7, h=3.9); hang_beam(-3.5, 3.5, -.2, 3.05, (-3.3, .55, 3.3)); put("CooperativeHanger_BrassLetters", (-1.40, -.2, 3.05)); put("BerthRoundel_PipeHung", (2.05, -.2, 3.05)); opening(-1.4, .95, 1.5, 1.2, 1.7, .5); put("VergeHurdle_WovenArc", (2.0, .95, 0))
    shot("harbor_arcade", (.1, -5.4, 1.66), (.0, -.1, 1.62), 24, (-2.65, -.95, 0))
def field_signs():
    """V4: signs with a roof of their own on open ground."""
    start(samples=52); field_ground(-9, 9, -7, 12, (-9, 9, -2.6, -1.1)); put("WelcomeBench_ShakeRoof", (-3.55, .15, 0), 6); put("CrossingNiche_GlazedBridge", (-.95, -.35, 0), 4); put("FarmPost_ThatchedHat", (.85, .25, 0), -4); put("TrailTent_ShakeSides", (2.95, .85, 0), -8); put("PlotDesk_CopperLid", (4.35, -.55, 0), -10); put("MeridianVault_AngleInstrument", (-5.75, -.25, 0), 12)
    shot("field_signs", (-.55, -7.4, 1.72), (-.55, 0, 1.22), 22, (1.75, -.75, 0))
def quay_end():
    """V5: the end of an open quay."""
    start(samples=52); paving(-7, 7, -6.4, 2.2); rail(-6.8, 6.8, 1.9); put("QuayFlag_TornEdge", (-3.3, .15, 0)); put("CooperativeSlats_IronFish", (-.55, 1.85, .95)); put("ClosureGrid_Sandbags", (2.10, -.35, 0), -6); put("ClosureGrid_NoEntry", (4.02, -.50, 0), -3); put("FerrySlates_WiredFrame", (.55, .35, 0), -4); put("BerthPileCap_FourNumbers", (-1.30, -.65, 0)); put("MarketBars_OpenArrow", (5.35, .85, 0))
    shot("quay_end", (.3, -10.6, 1.75), (.3, 0, 2.75), 24, (-2.05, -1.05, 0))
def headland():
    """V5: bare ground above the coast."""
    start(samples=52); field_ground(-9, 9, -7, 12); put("WelcomeWall_OpenLetters", (-3.55, -.15, 0), 6); put("MeridianMast_WindCups", (.95, 1.25, 0)); put("TrailTripod_SlungStone", (3.65, .15, 0), -6); put("PlotCairn_RedPennant", (-.75, -.75, 0)); put("FarmHoleStone_IronArrows", (2.05, -1.55, 0), -8); put("CrossingCutwater_LevelMarks", (5.45, -.75, 0), -12)
    shot("headland", (.45, -8.2, 1.70), (.45, 0, 1.45), 22, (-1.65, -.35, 0))
def windy_corner():
    """V5: civic signs on a square open to the wind."""
    square(-5.2, 5.2, 1.7, h=3.9, doors=((2.35, 1.2),)); put("SchoolPinwheel_BlockPost", (-3.85, .45, 0)); put("LibraryStoneBook_LeadLines", (-2.15, -.45, 0), 6); put("CraftsOpenWheel_WallBolts", (-1.10, 1.698, 2.15)); put("ReliefTable_CastCoast", (.35, -.35, 0)); put("WaterPavingMark_BronzeDrop", (-.75, -2.65, .004)); put("ClinicSpringStand_Enamel", (2.05, -.25, 0), -6); opening(2.35, 0, 1.2, 2.2, 1.7, .045); put("LaneCornerStone_LeadPlates", (4.55, .75, 0)); put("VergeChain_BronzeLeaf", (3.45, -1.65, 0), -4)
    shot("windy_corner", (.1, -6.7, 1.76), (.1, -.2, 1.12), 22, (1.10, -.65, 0))
def old_quarter():
    """V6: mended signs on old walls."""
    square(-5.2, 5.2, 0., h=4.0, doors=((-3.45, 1.3),)); y = -.002; opening(-3.45, 0, 1.3, 2.2, 0., .045); put("SchoolLetters_SixMaterials", (-3.45, y, 2.72)); put("LaneTiles_OddPair", (-2.25, y, 1.75)); put("ClinicShutter_HoursPanel", (-1.30, y, 1.45)); put("CraftsWheel_RecastSegment", (.05, y, 1.95)); put("LibraryBook_KeyedBoard", (1.45, y, 2.55), 0); put("CooperativeTransom_NewPlank", (2.95, y, 1.95)); put("BerthPlanks_Renumbered", (4.45, y, 1.55))
    shot("old_quarter", (-.3, -6.1, 1.68), (.0, -.1, 1.62), 21, (.75, -1.55, 0))
def old_square():
    """V6: a small town square kept in repair for generations."""
    square(-5.4, 5.4, 2.6, h=4.2); opening(3.0, 1.0, 1.2, 1.3, 2.6, .5); put("PatchedFlag_ScarfedPole", (-4.35, .75, 0)); put("MapStand_PatchedRoof", (-1.55, .55, 0), 4); put("FerryStand_RenewedFields", (.95, .65, 0), -3); put("MarketPost_ScarfedFoot", (2.55, .35, 0)); put("WaterDrop_PatchedCopper", (4.65, -.15, 0)); put("ClosureDoor_LeaningLeaf", (-3.05, -1.05, 0), 10)
    shot("old_square", (.0, -8.0, 1.74), (.0, 0, 1.95), 22, (3.55, -1.05, 0))
def old_road():
    """V6: the old road into the district."""
    start(samples=52); field_ground(-9, 9, -7, 12, (-9, 9, -2.8, -1.3)); put("WelcomeStele_RenewedCourse", (-3.65, .05, 0), 8); put("CrossingStone_CrampedBreak", (-1.65, -.25, 0), 4); put("FarmGatepost_NewBoards", (.05, .15, 0)); put("TrailPost_OldPaintBands", (1.65, -.35, 0)); put("MeridianPillar_BronzeCollar", (3.05, .55, 0), -6); put("PlotStone_NewNumberPlate", (4.45, -.55, 0), -8); put("VergeHoops_SplicedWillow", (-5.75, -.55, 0), 6)
    shot("old_road", (-.5, -7.2, 1.70), (-.5, 0, 1.02), 22, (5.35, -.55, 0))
SCENES = [sheltered_lane, sheltered_yard, harbor_arcade, field_signs, quay_end, headland, windy_corner, old_quarter, old_square, old_road]
for f in SCENES:
    if not PICK or f.__name__ in PICK: f()
