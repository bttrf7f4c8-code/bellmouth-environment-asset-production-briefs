#!/usr/bin/env python3
"""back_spots.py: spots where a player sees the BACK of a face, measured in cm2 per spot.

    python tools/hollow_check/back_spots.py Batch_023 [name part ...] [--least 20] [--csv out.csv]
    python tools/hollow_check/back_spots.py Batch_023 WellHouse --view out.png --at 0.4 -1.1 0.6 --from 0.8 -60 30

hollow_check.py gives the share of all views of a piece, and there a small fault on a large piece disappears: a pail whose inside wall
came out through its outside was 0.17 % of a well house. This one starts from the faces. Every opaque face gets sample points; from each
point rays leave through the BACK of the face, up to 20 degrees below the horizon (the eye stays above the floor). If a ray reaches the open air, somebody can stand there and look
at a face that the engine does not draw. Hits are added up per 25 cm cell and material.

It is a list of places to LOOK AT, not of faults. Right as they are: undersides and backs that stand in the ground or against the next piece,
open pipe ends, soil and terrain sheets. For ground materials and for terrain, road and ruin pieces only views from above 37 degrees count.
Materials the manifest lists as water, masked, foliage or two-sided are left out. --view draws a spot with back faces in red:
--at is the spot in metres, --from is distance, azimuth and elevation in degrees. Read only. Needs Blender's Python (bpy) and numpy."""
import argparse, csv, json, math, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path[:0] = [os.path.join(ROOT, "tools", "leaf_lod")]; sys.dont_write_bytecode = True
import bpy
import leaf_lod as Q
from mathutils import Vector
from mathutils.bvhtree import BVHTree
THIN = ("FoliageAtlas", "GardenLeaf", "ReedBlade", "HarborWeed", "Glass", "Water", "Smoke", "Foam", "FarTree", "Paper", "Net", "Sail", "Cloth", "Canvas", "Linen")          # seen from both sides on purpose
GROUND = ("Soil", "Ballast", "Earth", "Gravel", "Pebbles", "Sand", "Silt", "Moss", "Turf", "Grass", "JointGrit", "Mud"); OPEN = ("Terrain", "shore and wet", "Roads", "surfaces", "ruins"); CELL = .25


def spots(path, two=(), low=-.34, under=False):
    """[(cm2, share of open directions, centre, material, samples)], largest first. low = sine of the lowest view; under = also below z = 0 (harbour pieces)."""
    a = Q.load(path); P = a["V"][a["L"][a["T"]]]; S = np.array(a["slots"])[a["M"]]; ok = np.array([not any(k in q for k in THIN) and q not in two for q in a["slots"]])[a["M"]]; soil = np.array([any(k in q for k in GROUND) for q in a["slots"]])[a["M"]]
    N = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]); A = np.linalg.norm(N, axis=1) / 2; N = N / (2 * A[:, None] + 1e-12); i = np.nonzero(ok & (A > 2e-6))[0]
    if not len(i): return []
    tree = BVHTree.FromPolygons(a["V"].tolist(), a["L"][a["T"]].tolist()); g = np.random.default_rng(5); far = 4 * float(np.ptp(a["V"], axis=0).max()); w = A[i]; n = int(min(6000, max(1500, w.sum() / .004))); each = w.sum() / n
    q = i[np.searchsorted(np.cumsum(w) / w.sum(), (np.arange(n) + g.random(n)) / n).clip(0, len(i) - 1)]; r = g.random((n, 2)); m = r.sum(1) > 1; r[m] = 1 - r[m]; X = P[q, 0] + (P[q, 1] - P[q, 0]) * r[:, :1] + (P[q, 2] - P[q, 0]) * r[:, 1:]; H = {}
    for x, back, f in zip(X, -N[q], q):
        if low < 0 and x[2] < .02 and not under: continue            # under the floor
        lo = max(low, .6) if soil[f] else low; o = Vector(x + back * 2e-4); free = tot = 0
        for tries in (6, 24):          # a few rays first; most faces show nothing
            for d in g.normal(size=(tries, 3)):
                d /= np.linalg.norm(d); d = d if d @ back > 0 else -d
                if d[2] < lo or d @ back < .12: continue
                tot += 1; free += (under or d[2] >= 0 or x[2] > -.6 * d[2]) and tree.ray_cast(o, Vector(d), far)[0] is None          # the eye is above the floor, at least 0.6 m away
            if not free: break
        if free < .10 * max(tot, 1) or not free: continue
        h = H.setdefault((tuple(np.floor(x / CELL).astype(int)), S[f]), [0, 0., np.zeros(3)]); h[0] += 1; h[1] += free / tot; h[2] += x
    return sorted([(h[0] * each * 1e4, h[1] / h[0], h[2] / h[0], k[1], h[0]) for k, h in H.items() if h[0] >= 2], key=lambda z: -z[0])


def view(path, out, at, dist, az, el, size=(760, 520)):
    """Picture of one spot: front faces grey, back faces glowing red."""
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=path); s = bpy.context.scene; m = bpy.data.materials.new("Back"); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; N.clear()
    g, a, e, x, u = (N.new(k) for k in ("ShaderNodeNewGeometry", "ShaderNodeBsdfDiffuse", "ShaderNodeEmission", "ShaderNodeMixShader", "ShaderNodeOutputMaterial")); a.inputs[0].default_value = (.5, .5, .5, 1); e.inputs[0].default_value = (1, 0, 0, 1); L.new(g.outputs["Backfacing"], x.inputs[0]); L.new(a.outputs[0], x.inputs[1]); L.new(e.outputs[0], x.inputs[2]); L.new(x.outputs[0], u.inputs[0])
    for q in bpy.data.objects:
        if q.type != "MESH" or q.name.startswith("UCX"): q.hide_render = True
        else:
            for i in range(len(q.data.materials)): q.data.materials[i] = m
    w = bpy.data.worlds.new("W"); s.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.6, .64, .72, 1); c = Vector(at); a_, e_ = math.radians(az), math.radians(el)
    k = bpy.data.cameras.new("C"); K = bpy.data.objects.new("C", k); k.lens = 40; k.clip_start = .01; K.location = c + Vector((math.cos(e_) * math.cos(a_), math.cos(e_) * math.sin(a_), math.sin(e_))) * dist; K.rotation_euler = (c - K.location).to_track_quat("-Z", "Y").to_euler(); l = bpy.data.lights.new("S", "SUN"); l.energy = 2.5; o = bpy.data.objects.new("S", l); o.rotation_euler = (.9, .2, a_ + 2.2)
    for q in (K, o): s.collection.objects.link(q)
    s.camera = K; s.render.engine = "CYCLES"; s.cycles.samples = 12; s.cycles.use_denoising = False; s.render.threads_mode = "FIXED"; s.render.threads = 2; s.render.resolution_x, s.render.resolution_y = size; s.render.filepath = os.path.abspath(out); bpy.ops.render.render(write_still=True)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("batch"); p.add_argument("names", nargs="*"); p.add_argument("--least", type=float, default=20., help="cm2 per spot"); p.add_argument("--csv"); p.add_argument("--view"); p.add_argument("--at", type=float, nargs=3); p.add_argument("--from", dest="eye", type=float, nargs=3, default=(1., -60., 25.)); a = p.parse_args()
    folder = a.batch if os.path.isdir(a.batch) else os.path.join(ROOT, a.batch); M = json.load(open(os.path.join(folder, "manifest.json"), encoding="utf-8")); two = {q["name"] for q in M["materials"] if q.get("kind") in ("water", "masked", "foliage")} | set(M.get("two_sided", ())); todo = [q for q in M["assets"] if not a.names or any(k in q["name"] for k in a.names)]; rows = []
    if a.view:
        if not a.at or len(todo) != 1: p.error("--view needs --at x y z and exactly one piece")
        return view(os.path.join(folder, "meshes", todo[0]["name"] + ".fbx"), a.view, a.at, *a.eye)
    for q in todo:
        if q.get("faces_inward"): continue
        for c, share, x, mat, n in spots(os.path.join(folder, "meshes", q["name"] + ".fbx"), two, .6 if any(k in q["category"] for k in OPEN) else -.34, "Harbor" in q["category"]):
            if c >= a.least: rows.append((q["name"], round(c), round(share, 2), *(round(float(v), 2) for v in x), mat))
        r = [v for v in rows if v[0] == q["name"]]; print("%-52s %s" % (q["name"], "nothing" if not r else "%d spots, %d cm2, largest %d at %s %s" % (len(r), sum(v[1] for v in r), r[0][1], list(r[0][3:6]), r[0][6])), flush=True)
    print("%s: %d pieces, %d with spots of %g cm2 or more" % (os.path.basename(os.path.normpath(folder)), len(todo), len({v[0] for v in rows}), a.least))
    if a.csv:
        with open(a.csv, "w", newline="", encoding="utf-8") as f: w = csv.writer(f); w.writerow("name cm2 open_share x_m y_m z_m material".split()); w.writerows(rows)


if __name__ == "__main__": main()
