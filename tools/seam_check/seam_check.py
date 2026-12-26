"""How well do two terrain modules meet?  python tools/seam_check/seam_check.py joints.json [--limit .010]
joints.json: list of {"a": [batch, number, x, y, yaw], "b": [...], "name": "...", "zmin": -.15, "mirror_b": false, "mirror_a": false}.
Points more than 12 cm away from the other outline are left out (one piece is simply deeper there) and counted. For each side the numbers give the point (x, y) of the end plane and the direction (degrees) that points OUT of the module. Both outlines are laid into the same
plane (u across, z up) and the distance from every end vertex of one to the outline of the other is measured. Read only; reports, changes nothing."""
import sys, json, glob, math, numpy as np, bpy
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; CACHE = {}
def load(batch, num):
    k = (batch, num)
    if k not in CACHE:
        f = sorted(glob.glob(str(ROOT / batch / "meshes" / f"ORRA-{num}*.fbx")))[0]; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f); V, T, n = [], [], 0
        for o in bpy.data.objects:
            if o.type != "MESH" or o.name.startswith("UCX"): continue
            o.data.calc_loop_triangles(); v = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get("co", v); M = np.array(o.matrix_world); v = v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]; e = np.empty(len(o.data.loop_triangles) * 3, int); o.data.loop_triangles.foreach_get("vertices", e); V.append(v); T.append(e.reshape(-1, 3) + n); n += len(v)
        CACHE[k] = np.concatenate(V), np.concatenate(T)
    return CACHE[k]
def outline(side, mirror=False, dz=0., tol=4e-4):
    """Edges in the end plane that belong to a face of the surface; the closing sheets that lie in the plane do not count."""
    batch, num, x, y, yaw = side; V, T = load(batch, num); a = math.radians(yaw); d = np.array([math.cos(a), math.sin(a)]); q = V[:, :2] - [x, y]; u = q @ np.array([-d[1], d[0]]); on = np.abs(q @ d) < tol; T = T[on[T].sum(1) == 2]; e = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]); e = e[on[e].all(1)]; P = np.stack([u, V[:, 2] + dz], 1)[e]
    if mirror: P[..., 0] *= -1
    return P
def dist(P, S):
    out = np.empty(len(P))
    for i in range(0, len(P), 200):
        p = P[i:i + 200]; a, b = S[:, 0], S[:, 1]; d = b - a; L = np.maximum((d ** 2).sum(1), 1e-12); t = np.clip(((p[:, None] - a) * d).sum(-1) / L, 0, 1); out[i:i + 200] = np.sqrt(((p[:, None] - (a + t[..., None] * d)) ** 2).sum(-1)).min(1)
    return out
def main():
    J = json.loads(Path(sys.argv[1]).read_text()); lim = float(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else .010; bad = 0
    for j in J:
        A = outline(j["a"], j.get("mirror_a", False), j.get("dz_a", 0.)); B = outline(j["b"], not j.get("mirror_b", False), j.get("dz_b", 0.)); z0 = j.get("zmin", -.10); r = []                    # b looks the other way, so its u axis is turned round
        if not len(A) or not len(B): print(f"{j['name']}: NO END OUTLINE ({len(A)}, {len(B)} edges)"); bad += 1; continue
        for P, Q in ((A, B), (B, A)):
            k = P[:, 0, 1] > z0
            if "u" in j: k &= (P[:, 0, 0] > j["u"][0]) & (P[:, 0, 0] < j["u"][1])
            d = dist(P[k, 0], Q); far = d > .12; n_far = int(far.sum()); P, k, d = P[k][~far], slice(None), d[~far]; i = int(np.argmax(d)); r.append((np.percentile(d, 95), d.max(), P[k, 0][i].round(2).tolist(), n_far, len(d)))
        best = min(r, key=lambda q: q[1]); ok = best[1] <= lim; bad += not ok                                                                     # hidden skirts and closing sheets of one side have no partner, so the better direction counts
        print(f"{'OK  ' if ok else 'GAP '} {j['name']}: " + "; ".join(f"{n}: 95 % within {1000 * q[0]:.1f} mm, largest {1000 * q[1]:.1f} mm at {q[2]}, {q[3]} of {q[3] + q[4]} without partner" for n, q in zip(("a to b", "b to a"), r)))
    print(f"{len(J)} joints, {bad} above {lim * 1000:.0f} mm")
if __name__ == "__main__": main()
