"""Measures the free writing field of every finished sign without words and writes frames.csv (needs bpy).

    python tools/K_wayfinding/frame_finder.py [--only 0483] [--out frames.csv] [--pictures folder]

Most signs exist twice: with words and without. What the one with words has more, on its front, shows where the writing belongs. Of all upright
rectangles that are flat, face the reader and have one material, the one that carries most of these words is the field. Only signs in GOOD go into the table: their result was looked at.
x, y, z = middle of the field from the pivot of the sign, metres; the sign faces -Y. With --pictures each field is drawn in orange on the depth picture of its sign, the words of the twin in blue."""
import argparse, csv, glob, json, os, re, sys
import bpy, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); BLANK = re.compile(r"Blank|Empty|NoWord")
GOOD = """0481 0482 0483 0485 0486 0487 0489 0491 0497 0498 0499 0983 0987 0989 0992 0993 0997 1483 1484 1485 1486 1497 1498 1499 1981 1982 1983 1988 1989 1991 1997 1998 1999
2482 2489 2491 2981 2983 2984 2987 2989 2990""".split()          # result looked at on the pictures of 2026-12-27; the others have free letters, blocks, curved or rough ground, or the field was found wrongly


def meshes(path):
    """Corners, faces and the material of each face, without hulls."""
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=path, colors_type="LINEAR"); V, F, S = [], [], []
    for o in bpy.data.objects:
        if o.type != "MESH" or o.name.startswith("UCX_"): continue
        n = len(V); V += [o.matrix_world @ v.co for v in o.data.vertices]; mt = [m.name.split(".")[0].replace("M_BM_", "") if m else "" for m in o.data.materials] or [""]
        for p in o.data.polygons: F.append([n + i for i in p.vertices]); S.append(mt[min(p.material_index, len(mt) - 1)])
    return V, F, S


def scan(path, X=None, Z=None):
    """Depth and material seen from the front."""
    V, F, S = meshes(path); B = BVHTree.FromPolygons(V, F); P = np.array([tuple(v) for v in V]); lo, hi = P.min(0), P.max(0); c = max(.004, min(.02, max(hi[0] - lo[0], hi[2] - lo[2]) / 260)); d = Vector((0, 1, 0))
    if X is None: X, Z = np.arange(lo[0] + c / 2, hi[0], c), np.arange(lo[2] + c / 2, hi[2], c)
    D = np.full((len(Z), len(X)), np.nan); K = np.full(D.shape, "", object); N = np.zeros(D.shape)
    for i, z in enumerate(Z):
        for j, x in enumerate(X):
            h, n, f, _ = B.ray_cast(Vector((x, -50., z)), d)
            if h is not None: D[i, j] = h.y; K[i, j] = S[f]; N[i, j] = -n.y
    return X, Z, D, K, N


def rectangle(M):
    """Largest rectangle of True cells: (cells, first row, end row, first column, end column)."""
    H = np.zeros(M.shape[1], int); best = (0, 0, 0, 0, 0)
    for r in range(M.shape[0]):
        H = np.where(M[r], H + 1, 0); st = []
        for c in range(len(H) + 1):
            h = H[c] if c < len(H) else 0; s = c
            while st and st[-1][1] >= h:
                s, q = st.pop()
                if q and q * (c - s) > best[0]: best = (q * (c - s), r - q + 1, r + 1, s, c)
            st.append((s, h))
    return best


def close(M):
    """Fills joints of one cell between boards."""
    A = M.copy(); A[1:-1] |= M[:-2] & M[2:]; A[:, 1:-1] |= A[:, :-2] & A[:, 2:]; return A


def field(blank, worded):
    X, Z, D, K, N = scan(blank); _, _, D2, K2, _ = scan(worded, X, Z); c = X[1] - X[0]; e = np.nan_to_num(D - D2, nan=0.); words = ((e > .0015) & (e < .06)) | ((np.abs(e) < .0015) & (K != K2)); best = None
    for k in sorted(set(K[N > .97])):
        for y in sorted({round(float(v) / .004) * .004 for v in D[(K == k) & (N > .97)]}):
            M = close((K == k) & (N > .97) & (np.abs(D - y) < .005)); a, r0, r1, a0, a1 = rectangle(M)
            if min(r1 - r0, a1 - a0) * c < .04: continue
            s = int(words[r0:r1, a0:a1].sum())
            if s > .02 * a and (best is None or s > best[0] * 1.02): best = (s, r0, r1, a0, a1, k)
    if best is None: return None, "the words of the twin stand on no flat part of 4 cm or more"
    s, r0, r1, a0, a1, k = best; return ((a1 - a0) * c, (r1 - r0) * c, X[0] + ((a0 + a1 - 1) / 2) * c, float(np.nanmin(D[r0:r1, a0:a1])), Z[0] + ((r0 + r1 - 1) / 2) * c, k, s / words.sum(), D, words, (r0, r1, a0, a1)), ""


def picture(q, out):
    from PIL import Image, ImageDraw
    D, words, (r0, r1, a0, a1) = q[7:]; g = np.nan_to_num((D - np.nanmin(D)) / max(1e-6, np.nanmax(D) - np.nanmin(D)), nan=1.); A = np.stack([235 - 200 * g] * 3, 2); A[words] = (60, 120, 200); I = Image.fromarray(A[::-1].astype(np.uint8)); k = max(1, int(420 / max(I.size))); I = I.resize((I.width * k, I.height * k), 0); n = len(D); ImageDraw.Draw(I).rectangle((a0 * k, (n - r1) * k, a1 * k - 1, (n - r0) * k - 1), outline=(255, 110, 20), width=3); I.save(out)


def colour(material):
    """Mean colour of the board as #rrggbb: texture times tint, from the material index of tool E."""
    from PIL import Image
    with open(os.path.join(ROOT, "tools", "E_material_library", "library", "materials.json"), encoding="utf-8") as f: m = next(m for m in json.load(f)["materials"] if m["name"] == material)
    with Image.open(os.path.join(ROOT, m["textures"]["BC"]["file"])) as I: A = np.asarray(I.convert("RGB"), float)[::4, ::4] / 255
    v = np.where(A <= .04045, A / 12.92, ((A + .055) / 1.055) ** 2.4).mean((0, 1)) * np.array((m["tint"] or {}).get("multiply_linear_rgb", (1, 1, 1))); v = np.clip(v, 0, 1); return "#%02x%02x%02x" % tuple(int(round(255 * (12.92 * x if x <= .0031308 else 1.055 * x ** (1 / 2.4) - .055))) for x in v)


def twin(files, n):
    m = re.match(r"(ORRA-\d+_[A-Za-z]+)_", n); own = [f for f in files if m and re.match(re.escape(m.group(1)) + r"[_.]", os.path.basename(f)) and not BLANK.search(os.path.basename(f)) and not re.search(r"Tile\d|Plate$|_Plate_", f)]; return own[0] if own else None


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("--only", default=""); p.add_argument("--out", default=os.path.join(HERE, "frames.csv")); p.add_argument("--pictures"); p.add_argument("--all", action="store_true", help="also the signs whose result was not good enough for the table"); a = p.parse_args(); R = []
    for b in ("Batch_016", "Batch_043", "Batch_066"):
        files = sorted(glob.glob(os.path.join(ROOT, b, "meshes", "*.fbx")))
        for f in files:
            n = os.path.basename(f)[:-4]
            if not BLANK.search(n) or a.only not in n or not (a.all or n[5:9] in GOOD): continue
            t = twin(files, n); q, why = field(f, t) if t else (None, "no twin with words")
            if not q: print("no field on %s: %s" % (n, why), flush=True); continue
            w, h, x, y, z, m, share = q[:7]; edge = min(.02, .06 * min(w, h)); R.append(dict(frame=n, batch=b, field_w_m=round(w - 2 * edge, 3), field_h_m=round(h - 2 * edge, 3), x_m=round(x, 3), y_m=round(y, 4), z_m=round(z, 3), material="M_BM_" + m, board_color=colour("M_BM_" + m))); print(n, "|", os.path.basename(t)[5:-4], R[-1]["field_w_m"], R[-1]["field_h_m"], m, round(share, 2), flush=True)
            if a.pictures: picture(q, os.path.join(a.pictures, n + ".png"))
    with open(a.out, "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, list(R[0]), lineterminator="\n"); w.writeheader(); w.writerows(R)


if __name__ == "__main__": main()
