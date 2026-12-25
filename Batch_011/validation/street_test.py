#!/usr/bin/env python3
"""Lays examples/uphill_street.json with street_fitter.py, checks every joint for holes and (with --render) makes the street and quay pictures.

    python validation/street_test.py [--render]        writes validation/street_report.json and previews/_assembly_*.png
"""
import json, math, os, shutil, sys, tempfile
b = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, b); sys.dont_write_bytecode = True; render = "--render" in sys.argv; out = tempfile.mkdtemp()
sys.argv = ["street_fitter.py", b + "/examples/uphill_street.json", "--out", out, "--walk-left", "1.2", "--walk-right", "1.2", "--dry-run"]
import street_fitter as F, street_parts as P, orra_core as C; from orra_core import *
world, seen, segs = F.main(); rep = json.load(open(out + "/report.json")); shutil.rmtree(out)
# the same street laid with the ready-made square-ended pieces: how far do kerb tops open or close at a pitch change?
rep["square_ends"] = {f"{d} degrees": dict(road_mm=0., kerb_top_mm=round(2 * P.KT * 1000 * math.tan(math.radians(d / 2)), 1)) for d in (1, 3, 5)}
json.dump(rep, open(b + "/validation/street_report.json", "w"), indent=1)
if render:
    sc = bpy.context.scene; me = {nm: m for nm, m in seen.values()}; fl = lambda v: Vector((float(v[0]), -float(v[1]), float(v[2])))
    for o in list(sc.objects): o.hide_render = True
    C.setup_render(1280, 720, 24, 2); G = bpy.data.objects["PV_Ground"]; G.hide_render = True; bpy.data.objects["PV_Cube1m"].hide_render = True
    def place(mesh, loc, X_, Y_, Z_): q = bpy.data.objects.new("I", mesh); M = Matrix((fl(X_), fl(-Y_), fl(Z_))).transposed().to_4x4(); M.translation = fl(loc) / 100; q.matrix_world = M; sc.collection.objects.link(q); return q
    I = [place(me[nm], loc, *ax) for _, _, loc, ax, nm in world]
    # ground beside the street, only for the picture
    R = [w for w in world if w[1] == "road"]; xs = [w[2][0] / 100 for w in R]; zs = [w[2][2] / 100 for w in R]; s = segs[-1]; xs.append(xs[-1] + s["L"]); zs.append(zs[-1]); xs = np.r_[-60, xs, xs[-1] + 60]; zs = np.r_[zs[0], zs, zs[-1]]
    q = Buf(); [field(q, 0, 1, y0, y1, 1., lambda X, Y: 0 * X, EARTH, xs=xs, ys=np.array(ys)) for y0, y1, ys in ((0, 1, [-60, -3.6]), (0, 1, [3.6, 60]))]; q.deform(lambda V: np.c_[V[:, :2], np.interp(V[:, 0], xs, zs) + .02]); 
    g = bpy.data.objects.new("side", to_mesh("side", q, b + "/textures")); sc.collection.objects.link(g); g.data.materials.clear(); g.data.materials.append(G.data.materials[0])
    prof = lambda x: float(np.interp(x, xs, zs)); fig = bpy.data.objects["PV_Figure"]; fig.hide_render = False; fig.location = (6.5, 2.9, prof(6.5) + .07)
    def shot(p, t, l, fn): c = bpy.data.objects["PV_Cam"]; c.data.lens = l; c.location = p; c.rotation_euler = (Vector(t) - Vector(p)).to_track_quat("-Z", "Y").to_euler(); sc.render.filepath = f"{b}/previews/{fn}.png"; bpy.ops.render.render(write_still=True)
    X1 = xs[-2]; shot((X1 + 3.5, -5.2, prof(X1) + 2.4), (8.0, .4, prof(8) + .3), 32, "_assembly_uphill_street"); shot((13.6, -.6, prof(13.6) + 1.6), (11.2, 2.6, prof(11.2)), 26, "_assembly_uphill_crossing"); shot((9.6, -.2, prof(9.6) + 1.15), (7.8, 2.3, prof(7.8)), 30, "_assembly_uphill_grate")
    # quay: six 1 m pieces and an edge with a side inlet standing in for the one in the level
    for o in I + [g]: o.hide_render = True
    N = [P.quay_street(key_seed("ORRA-1602", d), **k) for d, k in (("QuayStreet_1m_A", {}), ("QuayStreet_1m_B", dict(var=1)), ("QuayStreet_Grate1m", dict(var=2, grate=True)))]; M = [to_mesh(f"Q{i}", d["buf"], b + "/textures") for i, d in enumerate(N)]
    for i, k in enumerate((0, 1, 0, 2, 0, 1)): o = bpy.data.objects.new("Q", M[k]); o.location = (i, 0, 0); sc.collection.objects.link(o)
    q = Buf(); [prism(q, [(x0, -.2), (x1, -.2), (x1, .11), (x0, .11)], (np.array([0, 2.006, 0]), np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)), .25, GRIT) for x0, x1 in ((-4, 1.55), (2.05, 10))]; prism(q, rect(-4, 10, 2.25, 9), (np.array([0, 0, .11]), np.eye(3)), .3, GRIT); prism(q, rect(-4, 10, -9, -2.0), (np.array([0, 0, -.002]), np.eye(3)), .3, GRIT); [prism(q, rect(x0, x1, -2, 2), (np.array([0, 0, -.002]), np.eye(3)), .3, GRIT) for x0, x1 in ((-4, 0), (6, 10))]
    e = bpy.data.objects.new("edge", to_mesh("edge", q, b + "/textures")); sc.collection.objects.link(e); e.data.materials.clear(); e.data.materials.append(G.data.materials[0]); fig.location = (4.6, 3.1, .11); shot((-.9, .1, 1.7), (2.6, 1.75, 0), 28, "_assembly_quay")
