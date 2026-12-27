"""Finds long wooden parts whose grain runs across them, in the finished FBX files (rods, poles, handles, battens, beams).
    python tools/grain_check/grain_fbx.py Batch_0NN [--only name|number,...] [--ratio 4] [--area 40]
Every body that hangs together is taken by itself. If it is at least --ratio times longer than thick and made of wood, the direction of U in the texture
(the grain) must follow its long axis. Faces at the two ends do not count. --area: smallest wood surface of a body in cm2. Read only; exit code 1 if something was found."""
import argparse, glob, os, re, sys
import numpy as np
WOOD = re.compile(r"Timber|Wood|Plank|Bark|Silver|Bleach|Pine|Oak", re.I); NOT = re.compile(r"EndGrain|Shingle|Soot|Bark(Pale|Fissured|Plated)", re.I)

def components(n, T):
    lab = np.arange(n)
    while True:
        m = lab[T].min(1); new = lab.copy()
        for i in range(3): np.minimum.at(new, T[:, i], m)
        new = new[new]
        if (new == lab).all(): return lab
        lab = new

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("batch"); ap.add_argument("--only", default=""); ap.add_argument("--ratio", type=float, default=4.); ap.add_argument("--area", type=float, default=40.); a = ap.parse_args(); import bpy
    root = a.batch if os.path.isdir(a.batch) else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", a.batch); fs = sorted(glob.glob(os.path.join(root, "meshes", "ORRA-*.fbx"))); w = [x for x in a.only.split(",") if x]; fs = [f for f in fs if not w or any(x in os.path.basename(f) for x in w)]; bad = 0
    for f in fs:
        bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f); name = os.path.splitext(os.path.basename(f))[0]
        for ob in bpy.data.objects:
            if ob.type != "MESH" or ob.name.startswith(("UCX_", "UBX_", "UCP_", "USP_")): continue
            me = ob.data; me.calc_loop_triangles(); wood = np.array([bool(WOOD.search(m.name)) and not NOT.search(m.name) if m else False for m in me.materials] or [False])
            if not wood.any(): continue
            nt = len(me.loop_triangles); M = np.array(ob.matrix_world); v = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", v); V = v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]; t = np.empty(nt * 3, int); me.loop_triangles.foreach_get("vertices", t); T = t.reshape(-1, 3); l = np.empty(nt * 3, int); me.loop_triangles.foreach_get("loops", l); uv = np.empty(len(me.loops) * 2); me.uv_layers[0].data.foreach_get("uv", uv); U = uv.reshape(-1, 2)[l].reshape(-1, 3, 2); mi = np.empty(nt, int); me.loop_triangles.foreach_get("material_index", mi)
            _, inv = np.unique(np.round(V, 5), axis=0, return_inverse=True); W = inv.reshape(-1)[T]; lab = components(inv.max() + 1, W)[W[:, 0]]; ok = wood[mi]; lab, P, U, mt = lab[ok], V[T[ok]], U[ok], mi[ok]
            e1, e2 = P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]; n = np.cross(e1, e2); ar = np.linalg.norm(n, axis=1) / 2; n /= np.maximum(ar * 2, 1e-15)[:, None]; d1, d2 = U[:, 1] - U[:, 0], U[:, 2] - U[:, 0]; det = d1[:, 0] * d2[:, 1] - d1[:, 1] * d2[:, 0]; tg = (e1 * d2[:, 1:] - e2 * d1[:, 1:]) * np.sign(det)[:, None]; tg /= np.maximum(np.linalg.norm(tg, axis=1), 1e-15)[:, None]; good = np.abs(det) > 1e-14
            o = np.argsort(lab, kind="stable"); L = lab[o]; st = np.flatnonzero(np.r_[True, L[1:] != L[:-1]]) if len(L) else []; en = np.r_[st[1:], len(L)] if len(L) else []; hits = []
            for s, q in zip(st, en):
                g = o[s:q]; A = ar[g].sum()
                if A * 1e4 < a.area or len(g) < 8: continue
                p = P[g].reshape(-1, 3); c = p.mean(0); X = np.linalg.eigh(np.cov((p - c).T))[1][:, ::-1]; ext = np.ptp((p - c) @ X, axis=0)
                if ext[0] < a.ratio * max(ext[1], 1e-6): continue
                side = good[g] & (np.abs(n[g] @ X[:, 0]) < .6)
                if ar[g][side].sum() < .3 * A: continue
                k = (np.abs(tg[g][side] @ X[:, 0]) * ar[g][side]).sum() / ar[g][side].sum()
                if k < .55: hits.append((ext[0], ext[1], k, c, me.materials[np.bincount(mt[g]).argmax()].name))
            if hits:
                bad += 1; hits.sort(key=lambda h: -h[0] * h[1]); print(f"{name}: {len(hits)} parts | " + " | ".join(f"{h[0]:.2f} x {h[1]:.3f} m at {np.round(h[3], 2).tolist()} {h[4].replace('M_BM_', '')} {h[2]:.2f}" for h in hits[:3]), flush=True)
    print(f"{os.path.basename(os.path.normpath(root))}: {len(fs)} files, {bad} with grain across a long part"); sys.exit(1 if bad else 0)
if __name__ == "__main__": main()
