"""Pictures of a site made by terrain_maker.py: the height data with the landscape layers mixed by their masks, water, and all placed pieces.

    python tools/B_terrain_biome/terrain_view.py my_site [--only overview] [--size 1280x720] [--samples 24]

Needs bpy (Blender as a Python module). Reads the lossless height picture and the masks, not the plan: a mistake in the files shows here. Writes view_<name>.png."""
import argparse, glob, json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path[:0] = [HERE, os.path.join(ROOT, "tools", "placement"), os.path.join(ROOT, "shared")]; sys.dont_write_bytecode = True
import bpy, numpy as np
from mathutils import Matrix, Vector
import layout_view as V
import orra_core as core
import terrain_core as T


GREEN = (.82, 1.12, .66)          # only for the pictures: outside the planted patches no grass blades stand on the grass layer, and the soil between them would look like steppe


def texture(name, kind):
    f = sorted(glob.glob(os.path.join(ROOT, "Batch_*", "textures", "T_BM_%s_%s.png" % (name[5:], kind))))
    if not f: raise SystemExit("texture not found: %s %s" % (name, kind))
    im = bpy.data.images.load(f[0], check_existing=True); im.colorspace_settings.name = "sRGB" if kind == "BC" else "Non-Color"; return im


def ground_material(layers):
    """All landscape layers in one material: colour, roughness and normal picture of each layer times its weight (attributes W0, W1, W2: three layers each), as a landscape material in Unreal does."""
    m = bpy.data.materials.new("SiteGround"); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = next(n for n in N if n.type == "BSDF_PRINCIPLED"); geo = N.new("ShaderNodeNewGeometry"); sums = {}
    def maths(op, a, c, vec=True):
        n = N.new("ShaderNodeVectorMath" if vec else "ShaderNodeMath"); n.operation = op; L.new(a, n.inputs[0]); s = n.inputs["Scale"] if op == "SCALE" else n.inputs[1]
        if isinstance(c, (int, float, tuple)): s.default_value = c
        else: L.new(c, s)
        return n.outputs[0]
    for i, (q, e) in enumerate(layers.items()):
        if i % 3 == 0: at = N.new("ShaderNodeAttribute"); at.attribute_name = "W%d" % (i // 3); sp = N.new("ShaderNodeSeparateXYZ"); L.new(at.outputs["Vector"], sp.inputs[0])
        w = sp.outputs[i % 3]; uv = maths("SCALE", geo.outputs["Position"], 1 / e["tile_m"])
        for k in ("BC", "N", "ORM"):
            t = N.new("ShaderNodeTexImage"); t.image = texture(e["material"], k); L.new(uv, t.inputs["Vector"]); v = maths("SCALE", maths("MULTIPLY", t.outputs["Color"], GREEN) if (q, k) == ("grass", "BC") else t.outputs["Color"], w); sums[k] = maths("ADD", sums[k], v) if k in sums else v
    big = N.new("ShaderNodeTexNoise"); big.inputs["Scale"].default_value = .045; big.inputs["Detail"].default_value = 5; L.new(geo.outputs["Position"], big.inputs["Vector"]); r = N.new("ShaderNodeMapRange"); r.inputs["From Min"].default_value, r.inputs["From Max"].default_value, r.inputs["To Min"].default_value, r.inputs["To Max"].default_value = .3, .7, .78, 1.18; L.new(big.outputs["Fac"], r.inputs["Value"])          # large soft patches, so that the tiles do not show from afar
    wet = N.new("ShaderNodeAttribute"); wet.attribute_name = "Wet"; dark = N.new("ShaderNodeMapRange"); dark.inputs["To Min"].default_value, dark.inputs["To Max"].default_value = 1., .62; L.new(wet.outputs["Fac"], dark.inputs["Value"])
    L.new(maths("SCALE", maths("SCALE", sums["BC"], r.outputs["Result"]), dark.outputs["Result"]), b.inputs["Base Color"]); s = N.new("ShaderNodeSeparateXYZ"); L.new(sums["ORM"], s.inputs[0]); L.new(maths("MULTIPLY", s.outputs[1], dark.outputs["Result"], False), b.inputs["Roughness"]); nm = N.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = .8; L.new(sums["N"], nm.inputs["Color"]); L.new(nm.outputs["Normal"], b.inputs["Normal"]); return m


def land(folder, D):
    """The height picture as a mesh, and beyond the edge of the site a skirt of plain grass so that the picture does not end there."""
    read = lambda f: T.read_png(os.path.join(folder, f))[::-1]; H = read(D["height"]["file"]).astype(float); Z = (H - 32768) * D["unreal"]["landscape_scale"][2] / 12800.; ny, nx = Z.shape; st = D["sample_m"]; X, Y = np.meshgrid(D["x_m"][0] + np.arange(nx) * st, D["y_m"][0] + np.arange(ny) * st)
    used = {q: e for q, e in D["layers"].items() if e["used"]}; W = [read(D["masks"]["layer_" + q]["file"]) / 255. for q in used]; wet = read(D["masks"]["wetness"]["file"]) / 255.
    i = np.arange(nx * ny).reshape(ny, nx); F = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4); P = np.stack([X, Y, Z], -1).reshape(-1, 3); C = [w.reshape(-1) for w in W] + [wet.reshape(-1)]
    ring = np.concatenate([i[0, :-1:8], i[:-1:8, -1], i[-1, :0:-8], i[:0:-8, 0]]); n = len(ring); prev = ring; mid = P[ring, 2].mean(); out = P[ring, :2] / np.abs(P[ring, :2] - [X.mean(), Y.mean()]).max(1)[:, None]
    for far in (30, 90, 220, 500, 1100, 2400): k = np.arange(n) + len(P); t = T.smooth(far / 900.); z = P[ring, 2] * (1 - t) + t * (mid if D["sea_m"] is None else np.where(P[ring, 2] < D["sea_m"], D["sea_m"] - 6, np.maximum(mid, D["sea_m"] + 6))) + min(6., far / 40.) * T.fractal(P[ring, 0] + out[:, 0] * far, P[ring, 1] + out[:, 1] * far, 220., 9, 3); P = np.concatenate([P, np.column_stack([P[ring, :2] + out * far, z])]); g = T.smooth(min(1., far / 220.)); plain = [float(q == "grass") for q in used] + [.1]; C = [np.concatenate([c, c[ring] * (1 - g) + v * g]) for c, v in zip(C, plain)]; F = np.concatenate([F, np.stack([prev, k, np.roll(k, -1), np.roll(prev, -1)], -1)]); prev = k
    me = bpy.data.meshes.new("Site"); me.vertices.add(len(P)); me.vertices.foreach_set("co", P.astype(np.float32).ravel()); me.loops.add(len(F) * 4); me.loops.foreach_set("vertex_index", F.astype(np.int32).ravel()); me.polygons.add(len(F)); me.polygons.foreach_set("loop_start", np.arange(0, len(F) * 4, 4, dtype=np.int32)); me.polygons.foreach_set("use_smooth", np.ones(len(F), bool)); me.update()
    while (len(C) - 1) % 3: C.insert(-1, np.zeros(len(P)))
    for k in range((len(C) - 1) // 3): me.attributes.new("W%d" % k, "FLOAT_VECTOR", "POINT").data.foreach_set("vector", np.stack(C[3 * k:3 * k + 3], -1).astype(np.float32).ravel())
    me.attributes.new("Wet", "FLOAT", "POINT").data.foreach_set("value", C[-1].astype(np.float32)); me.materials.append(ground_material(used)); o = bpy.data.objects.new("Site", me); bpy.context.scene.collection.objects.link(o); return lambda x, y: float(T.sample(Z, D["x_m"][0], D["y_m"][0], st, np.array([x]), np.array([y]))[0])


def rivers(W):
    m = V.water()
    for r in W["rivers"]:
        L = np.array([(p["x_m"], p["y_m"], p["level_m"], p["width_m"]) for p in r["points"]]); u = np.gradient(L[:, :2], axis=0); u /= np.sqrt((u ** 2).sum(1))[:, None]; k = np.linspace(-.72, .72, 7); A = np.stack([np.column_stack([L[:, 0] - u[:, 1] * L[:, 3] * v, L[:, 1] + u[:, 0] * L[:, 3] * v, L[:, 2] - .02]) for v in k], 1)          # wider than the water: the banks cut it
        for e, s in ((0, -1), (-1, 1)):
            if e and r.get("into"): continue                                      # a side stream ends in the other one
            q = A[e].copy(); q[:, :2] += s * u[e] * 900; A = np.concatenate([q[None], A] if e == 0 else [A, q[None]])
        n, c = A.shape[:2]; i = np.arange(n * c).reshape(n, c); F = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4)[:, ::-1]; me = bpy.data.meshes.new(r["name"]); me.from_pydata(A.reshape(-1, 3).tolist(), [], F.tolist()); me.materials.append(m); bpy.context.scene.collection.objects.link(bpy.data.objects.new(r["name"], me))
    if W["sea_m"] is not None: V.flat([(-2600, -2600), (2600, -2600), (2600, 2600), (-2600, 2600)], W["sea_m"], m)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("folder"); p.add_argument("--only"); p.add_argument("--size", default="1280x720"); p.add_argument("--samples", type=int, default=24); p.add_argument("--threads", type=int, default=2); p.add_argument("--exposure", type=float, default=.35); a = p.parse_args()
    J = lambda n: json.load(open(os.path.join(a.folder, n), encoding="utf-8")); L, D, W = J("layout.json"), J("terrain.json"), J("water.json"); bpy.ops.wm.read_factory_settings(use_empty=True); ME = V.meshes(L["placements"], a.folder); w, h = (int(v) for v in a.size.split("x")); core.setup_render(w, h, a.samples, a.threads); s = bpy.context.scene; s.render.use_simplify = True; s.cycles.texture_limit_render = "512"
    for n in ("PV_Ground", "PV_Cube1m"): bpy.data.objects[n].hide_render = True
    for r in L["placements"]: o = bpy.data.objects.new("P%05d" % r["id"], ME[r["asset"]]); s.collection.objects.link(o); o.matrix_world = Matrix.Translation((r["x_m"], r["y_m"], r["z_m"])) @ Matrix.Rotation(math.radians(r["yaw_deg"]), 4, "Z") @ Matrix.Rotation(-math.radians(r["pitch_deg"]), 4, "Y") @ Matrix.Rotation(math.radians(r["roll_deg"]), 4, "X") @ Matrix.Scale(r["scale"], 4)
    ground = land(a.folder, D); rivers(W); V.daylight_glass(); cam, f = bpy.data.objects["PV_Cam"], bpy.data.objects["PV_Figure"]; cam.data.shift_x = cam.data.shift_y = 0; cam.data.clip_start, cam.data.clip_end = .05, 6000
    for q in L["view"]["cameras"]:
        if a.only and q["name"] != a.only: continue
        cam.location = q["eye"]; cam.data.lens = q.get("lens", 28); cam.rotation_euler = (Vector(q["look"]) - Vector(q["eye"])).to_track_quat("-Z", "Y").to_euler(); f.hide_render = "figure" not in q; s.view_settings.exposure = a.exposure + q.get("exposure", 0.)
        if "figure" in q: f.location = q["figure"]
        s.render.filepath = os.path.join(os.path.abspath(a.folder), "view_%s.png" % q["name"]); bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("picture", q["name"], flush=True)


if __name__ == "__main__": main()
