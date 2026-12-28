"""hollow_check.py: finds places where one can look into a mesh from outside (missing or turned faces).

python tools/hollow_check/hollow_check.py Batch_0NN [name part ...] [--limit .3] [--view out.jpg]
python tools/hollow_check/hollow_check.py path/to/piece.fbx [...] --view out.jpg

Each FBX is read back and looked at from 48 directions above the horizon. A view ray that meets the back of a face first has
found a hole, an open end or a face that is turned round. The share of such rays is printed with the places and materials.
--view writes a picture of the pieces that are over the limit, five views each, back faces in red. Read only.
Needs Blender's Python (bpy), numpy and, for --view, Pillow."""
import argparse, collections, glob, math, os, sys
import bpy, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

ONE_SIDED = ("FoliageAtlas", "GardenLeaf", "ReedBlade", "HarborWeed", "PaneGlass", "HarborGlass", "WaterFilm", "WaterSurface", "WaterfallSheet", "FallingWater")          # drawn from both sides or flat by design


def load(path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=path)
    ob = next(o for o in bpy.data.objects if o.type == "MESH" and not o.name.startswith("UCX"))
    me, M = ob.data, ob.matrix_world
    mats = [m.name for m in me.materials]
    return [M @ v.co for v in me.vertices], [(tuple(p.vertices), mats[p.material_index]) for p in me.polygons]


def twins(V, faces):
    """Faces that lie back to back with another face on the same corners (a sheet with a front on both sides). Whichever of the two a ray meets, the eye sees the front of one."""
    ids = {}; key = [ids.setdefault((round(v[0] * 1e5), round(v[1] * 1e5), round(v[2] * 1e5)), len(ids)) for v in V]; seen = collections.defaultdict(list)
    for i, (f, _) in enumerate(faces):
        q = [key[k] for k in f]; m = q.index(min(q)); q = tuple(q[m:] + q[:m]); seen[q].append(i)
    out = set()
    for q, i in seen.items():
        if (q[0],) + q[:0:-1] in seen: out.update(i)
    return out


def share(V, faces, n=60, views=48):
    """Share of surface hits that show a back face, and where."""
    faces = [f for f in faces if not any(k in f[1] for k in ONE_SIDED)]
    if not faces: return 0., collections.Counter()
    both = twins(V, faces); tree = BVHTree.FromPolygons(V, [f[0] for f in faces]); A = np.array(V); lo, hi = A.min(0), A.max(0)
    c = Vector((lo + hi) / 2); R = float(np.linalg.norm(hi - lo)) / 2; hit = back = 0; where = collections.Counter()
    for k in range(views):
        az, el = k * 2.399963, math.radians(4 + (k % 8) * 9)
        d = Vector((math.cos(az) * math.cos(el), math.sin(az) * math.cos(el), math.sin(el))); r = d.cross(Vector((0, 0, 1))).normalized(); u = r.cross(d)
        for i in np.linspace(-1, 1, n):
            for j in np.linspace(-1, 1, n):
                p, normal, index, _ = tree.ray_cast(c + d * R * 2 + r * R * i + u * R * j, -d)
                if p is None or p.z < lo[2] + .02: continue
                hit += 1
                if normal.dot(d) < -.05 and index not in both: back += 1; where[(round(p.x, 1), round(p.y, 1), round(p.z, 1), faces[index][1])] += 1
    return back / max(hit, 1), where


def picture(V, faces, W=230):
    from PIL import Image
    both = twins(V, faces); tree = BVHTree.FromPolygons(V, [f[0] for f in faces]); A = np.array(V); lo, hi = A.min(0), A.max(0); c = Vector((lo + hi) / 2); R = float(np.linalg.norm(hi - lo)) / 2
    keys = {m: (i * 37) % 50 for i, m in enumerate(sorted({f[1] for f in faces}))}; out = Image.new("RGB", (W * 5, W), (235, 232, 226))
    for k, (az, el) in enumerate(((-60, 22), (30, 22), (120, 22), (210, 22), (-60, 70))):
        a, e = math.radians(az), math.radians(el); d = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))); r = Vector((0, 0, 1)).cross(d).normalized(); u = d.cross(r)
        light = (d * .6 + u * .7 - r * .4).normalized(); P = A - np.array(c); w = max(np.abs(P @ np.array(r)).max(), np.abs(P @ np.array(u)).max()) * 1.03; I = np.full((W, W, 3), (235, 232, 226), np.uint8)
        for i in range(W):
            for j in range(W):
                p, normal, index, _ = tree.ray_cast(c + d * R * 3 + r * w * ((i + .5) / W * 2 - 1) + u * w * (1 - (j + .5) / W * 2), -d)
                if p is None: continue
                s = .35 + .65 * abs(normal.dot(light)); g = keys[faces[index][1]]
                I[j, i] = (int(235 * s), 30, 30) if normal.dot(d) < -.02 and index not in both else (int((175 + g) * s), int(185 * s), int((205 - g) * s))
        out.paste(Image.fromarray(I), (k * W, 0))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", nargs="+"); ap.add_argument("--limit", type=float, default=.3, help="per cent of the visible surface (default .3)"); ap.add_argument("--view")
    a = ap.parse_args(); names = [w for w in a.what if not w.endswith(".fbx") and not os.path.isdir(w)]; files = [w for w in a.what if w.endswith(".fbx")]
    for d in (w for w in a.what if os.path.isdir(w)): files += sorted(f for f in glob.glob(os.path.join(d, "meshes", "ORRA-*.fbx")) if not names or any(n in f for n in names))
    if not files: sys.exit("no FBX files found")
    over = []
    for f in files:
        V, faces = load(f); s, where = share(V, faces); name = os.path.basename(f)[:-4]; bad = 100 * s > a.limit
        print(f"{'LOOK' if bad else 'ok  '} {100 * s:6.2f} %  {name}", "; ".join(f"{m} at {x:g}, {y:g}, {z:g}" for (x, y, z, m), _ in where.most_common(3)) if bad else "", flush=True)
        if bad: over.append((name, V, faces))
    print(f"{len(files)} pieces, {len(over)} over {a.limit:g} %")
    if a.view and over:
        from PIL import Image, ImageDraw
        sheet = Image.new("RGB", (1150, 244 * len(over)), (235, 232, 226)); D = ImageDraw.Draw(sheet)
        for i, (name, V, faces) in enumerate(over): sheet.paste(picture(V, faces), (0, 244 * i + 14)); D.text((3, 244 * i + 1), name, fill=(160, 0, 0))
        sheet.save(a.view, quality=88); print("picture:", a.view)


if __name__ == "__main__": main()
