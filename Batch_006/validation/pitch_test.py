#!/usr/bin/env python3
"""Sloped street test: lays 14 m of street by pivot and pitch only, sends rays down every centimetre along eight lines and looks for holes.

    python validation/pitch_test.py [--render]      writes validation/pitch_report.json (and previews/_assembly_*.png)
"""
import sys, os, json, tempfile; b = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = tempfile.mkdtemp(); render = "--render" in sys.argv; sys.path.insert(0, b); sys.dont_write_bytecode = True; sys.argv = ["generator.py", "--skip-textures", "--no-fbx", "--out", out + "/build", "--only", "2101,2102,2103,1609,1610,1611"]
import generator as G; from orra_core import *; import orra_core as C
import shutil; os.makedirs(out + "/build/textures", exist_ok=True); [shutil.copy(f"{b}/textures/{f}", out + "/build/textures/") for f in os.listdir(b + "/textures")]
O = G.main(); [setattr(o, "hide_render", True) for o in bpy.data.objects]; P = [0, 0, 2, 4, 6, 7, 7, 7, 7, 5, 3, 1, 0, 0]; N = lambda s: next(o for k, o in O.items() if k.endswith(s)); I = []
def put(o, M): q = bpy.data.objects.new("I_" + o.name, o.data); q.matrix_world = M; bpy.context.scene.collection.objects.link(q); I.append(q); return q
x = z = 0.; J = []
road = lambda k: "CrossingRoad_Edge1m" if k in (5, 8) else "CrossingRoad_Walk1m" if k in (6, 7) else "PitchRoad_1m_" + "ABC"[k % 3]
kd = lambda k: {5: "CrossingRamp_FlareL", 6: "CrossingRamp_Mid1m", 7: "CrossingRamp_Mid1m", 8: "CrossingRamp_FlareR", 3: "KerbDrain_Grate1m", 11: "KerbDrain_Grate1m"}.get(k, "KerbDrain_1m_" + "AB"[k % 2])
for k, a in enumerate(P):
    t = math.radians(a); M = Matrix.Translation((x, 0, z)) @ Matrix.Rotation(-t, 4, "Y"); E = M @ Matrix.Translation((1, 0, 0)); T = Matrix.Translation; Z = Matrix.Rotation(math.pi, 4, "Z")
    put(N(road(k)), E @ Z if k == 8 else M); put(N(kd(k)), M @ T((0, 2, 0))); m = {5: "CrossingRamp_FlareR", 8: "CrossingRamp_FlareL"}.get(k, kd(k)); put(N(m), E @ T((0, -2, 0)) @ Z)
    if k not in (5, 6, 7, 8): put(N("PitchPave_1m_" + "AB"[k % 2]), M @ T((0, 2.5, .12))); put(N("PitchPave_1m_" + "AB"[(k + 1) % 2]), E @ T((0, -2.5, .12)) @ Z)
    e = E @ Vector((0, 0, 0)); x, z = e.x, e.z
bpy.context.view_layer.update(); D = bpy.context.evaluated_depsgraph_get(); from mathutils.bvhtree import BVHTree
V, F = [], []
for q in I: n = len(V); M = q.matrix_world; V += [M @ v.co for v in q.data.vertices]; F += [[i + n for i in p.vertices] for p in q.data.polygons]
B = BVHTree.FromPolygons(V, F); xs = np.arange(.0237, x - .02, .01); H = lambda X, y: (lambda h: h[0].z if h[0] else np.nan)(B.ray_cast(Vector((X, y, 9)), Vector((0, 0, -1)), 20)); holes = {}; worst = {}
xj = np.cumsum([math.cos(math.radians(a)) for a in P])
prof = lambda X: float(np.interp(X, np.r_[0, xj], np.r_[0, np.cumsum([math.sin(math.radians(a)) for a in P])]))
for nm, y in (("road centre", .03), ("road left", 1.7), ("road right", -1.7), ("gutter left", 2.17), ("kerb left", 2.42), ("pavement left", 3.4), ("kerb right", -2.42), ("pavement right", -3.4)):
    h = np.array([H(X, y) for X in xs]); d = h - np.array([prof(X) for X in xs]); holes[nm] = int(np.isnan(h).sum()); nj = np.min(np.abs(xs[:, None] - xj[None]), 1) < .03; worst[nm] = (round(float(np.nanmin(d)), 3), round(float(np.nanmax(d)), 3), "lowest within 3 cm of a joint", round(float(np.nanmin(d[nj])), 3))
tris = 0
for q in I: q.data.calc_loop_triangles(); tris += len(q.data.loop_triangles)
rep = dict(pieces=len(I), pitch_degrees=P, length_m=round(x, 3), rise_m=round(z, 3), largest_change_between_pieces_deg=max(abs(p - q) for p, q in zip(P, P[1:])), triangles=tris, samples_per_line=len(xs), lines={k: dict(holes=holes[k], lowest_m=worst[k][0], highest_m=worst[k][1], lowest_near_a_joint_m=worst[k][3]) for k in holes}, result="PASS" if not any(holes.values()) else "FAIL", note="heights are measured against the pitched road line; a hole = a ray that meets nothing")
json.dump(rep, open(f"{b}/validation/pitch_report.json", "w"), indent=1); print("RESULT", rep["result"], rep["pieces"], "pieces", rep["length_m"], "m", tris, "tris", holes)
if render:
    f = C.setup_render; f(1280, 720, 20, 1); s = bpy.context.scene; [setattr(o, "hide_render", o.type == "MESH" and not o.name.startswith("I_")) for o in s.objects]
    n = 60; Xs = np.r_[-30, np.linspace(0, x, n), x + 30]; ys = np.array([-40, -4.45, 4.45, 40.]); X, Y = np.meshgrid(Xs, ys, indexing="ij"); Zz = np.array([prof(np.clip(q, 0, x)) for q in Xs])[:, None] - .02 + 0 * Y; i = np.arange(X.size).reshape(X.shape); g = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1); g = g[:, [0, 2]].reshape(-1, 4); me = bpy.data.meshes.new("gr"); me.from_pydata(np.stack([X, Y, Zz], -1).reshape(-1, 3).tolist(), [], g.tolist()); me.materials.append(bpy.data.materials["PV_Grey"]); o = bpy.data.objects.new("I_ground", me); s.collection.objects.link(o)
    fig = bpy.data.objects["PV_Figure"]; fig.hide_render = False; fig.location = (6.0, 3.3, prof(6.) + .12)
    def shot(p, t, l, fn): c = bpy.data.objects["PV_Cam"]; c.data.lens = l; c.location = p; c.rotation_euler = (Vector(t) - Vector(p)).to_track_quat("-Z", "Y").to_euler(); s.render.filepath = f"{b}/previews/{fn}.png"; bpy.ops.render.render(write_still=True)
    shot((-3.2, -3.6, 2.3), (6.5, .6, .35), 28, "_assembly_sloped_street"); shot((4.0, .2, prof(4) + 1.5), (6.6, 2.7, prof(6.6)), 26, "_assembly_crossing_ramp")
