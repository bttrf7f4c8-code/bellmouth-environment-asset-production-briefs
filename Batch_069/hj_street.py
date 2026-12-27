"""Bends for the quay street ORRA-1602 of Batch_011 and a wedge for the flag path ORRA-0102."""
from hc_base import *
import street_parts as SP
R1 = SP.R1; JOINT, QC, qd = SP.JOINT, SP.QC, SP.qd
def cut(p, o, n):
    """Part of a convex polygon on the side of o that n points to."""
    p = np.asarray(p, float); d = (p - o) @ np.asarray(n, float); out = []
    for i in range(len(p)):
        j = (i + 1) % len(p)
        if d[i] >= 0: out.append(p[i])
        if (d[i] > 1e-9) != (d[j] > 1e-9) and abs(d[i] - d[j]) > 1e-12: out.append(p[i] + (p[j] - p[i]) * d[i] / (d[i] - d[j]))
    out = [q for k, q in enumerate(out) if np.linalg.norm(q - out[k - 1]) > .004]
    return np.array(out) if len(out) > 2 and abs(poly_area(np.array(out))) > .006 else None
def bend(seed, deg=90):
    """Corner of the 4 m quay street. deg > 0 turns left, towards the channel."""
    b = Buf(); s = key_seed(seed, deg); f = math.radians(deg); left = deg > 0; R = rot("z", f)[:2, :2]; W = 2.; P = np.array([0, W if left else -W]); a = -P; E = P + R @ -P; tn = abs(math.tan(f / 2)); M = np.array([2 * W * tn, a[1]]); B_ = P + R @ (a - P); d2 = R @ (1., 0); y1 = W - QC; mit = unit(M - P); nm = np.array([-mit[1], mit[0]]) * (-1 if left else 1); nm = nm if nm @ (np.array([0., 0]) - P + (-1, 0)) > 0 else -nm
    polys = []; n = int(math.ceil(M[0] / .5 - 1e-6))
    for arm in (0, 1):
        for i in range(n):
            y = -W
            for j, l in enumerate(split_len(2 * W - QC, .52, .98, np.random.default_rng(key_seed(s, arm, i)))):
                q = rect(i * .5, i * .5 + .5, y, y + l) if arm == 0 else rect(-i * .5 - .5, -i * .5, y, y + l); y += l; q = np.asarray(q, float); q = q if arm == 0 else q @ R.T + E; q = cut(q, P, nm if arm == 0 else -nm)
                if q is None: continue
                if left: e = q.mean(0) - P; e = unit(e); q = cut(q, P + e * QC, e)
                if q is not None: polys.append((q, key_seed(s, arm, i, j)))
    core.set_detail(.6); R1.lay_slabs(b, polys, thick=.05, joint=.010, moss=.12, wet=.14, rr=.010, chips=.008, amp=.0024); core.set_detail(1.)
    K = np.array([P, a, M, B_]); K = K if poly_area(K) > 0 else K[::-1]; prism(b, K, (V(0, 0, -.017), I3), .15, JOINT, 7, grime=.5, moss=.3, wet=.1) if left else None; hulls = []
    dip = lambda t: qd(np.clip(t, 0, 1))
    if left:                                                                     # the channel turns on the spot
        from hj_quay import arcstone
        for k in range(max(1, abs(deg) // 45)): g = Buf(); a0 = -math.pi / 2 + k * math.pi / 4; arcstone(g, P, .004, QC, a0, a0 + math.pi / 4, -.12, 0., key_seed(s, "c", k), gap=.005, fine=.05, r=.008, amp=.002, chips=.006, grime=.45); b.merge(g.deform(lambda V_: np.c_[V_[:, :2], V_[:, 2] + dip(1 - np.hypot(V_[:, 0] - P[0], V_[:, 1] - P[1]) / QC) * np.clip((V_[:, 2] + .12) / .12, 0, 1)]))
        hulls.append([(x, y, z) for z in (-.17, 0.) for x, y in K]); wetf = lambda V_: 1 - np.hypot(V_[:, 0] - P[0], V_[:, 1] - P[1]) / QC
    else:                                                                       # the channel runs round the outside
        from hj_quay import quadstone
        h = (2 * W - QC) * tn; H = 2 * W * tn; Ki = np.array([P, (0, y1), (h, y1), R @ (0., y1) + E]); Ki = Ki if poly_area(Ki) > 0 else Ki[::-1]; prism(b, Ki, (V(0, 0, -.017), I3), .15, JOINT, 7, grime=.5, moss=.3, wet=.1); prism(b, ccw(np.array([(0, y1), (0, W - .003), (H - .003 * tn, W - .003), R @ (0., W - .003) + E, R @ (0., y1) + E, (h, y1)])), (V(0, 0, -.060), I3), .108, JOINT, 7, grime=.9, wet=.5)
        for arm in (0, 1):
            c = np.linspace(0, H, max(2, int(round(H / .52))) + 1)
            for k, (u, v) in enumerate(zip(c[:-1], c[1:])):
                last = k == len(c) - 2; Q = np.array([(u, y1), (h if last else v, y1), (H if last else v, W), (u, W)])
                g = Buf(); quadstone(g, Q, -.12, 0., key_seed(s, "o", arm, k), gap=.007, fine=.09, r=.008, amp=.002, chips=.006, grime=.45); g.deform(lambda V_: np.c_[V_[:, :2], V_[:, 2] + dip((V_[:, 1] - y1) / QC) * np.clip((V_[:, 2] + .12) / .12, 0, 1)])
                if arm: g.xform(np.diag([-1., 1, 1])); g.xform(rot("z", f), (*E, 0))
                b.merge(g)
            m = y1 + QC / 2; loc = lambda x, y: (x, y) if arm == 0 else tuple(R @ (-x, y) + E); X_ = lambda y: (y + W) * tn
            for ya, yb, za, zb in ((y1, m, -.004, float(qd(.5))), (m, W, float(qd(.5)), float(qd(1.)))): hulls.append([(*loc(x, y), z) for y, zt in ((ya, za), (yb, zb)) for x in (0, X_(y)) for z in (-.17, zt)])
        hulls.insert(0, [(x, y, z) for z in (-.17, 0.) for x, y in Ki]); arm_y = lambda V_: np.where((V_[:, :2] - P) @ nm > 0, V_[:, 1], ((V_[:, :2] - E) @ R)[:, 1]); wetf = lambda V_: (arm_y(V_) - y1) / QC
    b.paint(lambda V_, C: C + np.stack([.6 * sstep(-.012, -.028, V_[:, 2]) * (wetf(V_) > .03) * (V_[:, 2] > -.06), .15 * (wetf(V_) > .33) * (V_[:, 2] > -.06), 0 * V_[:, 0], 0 * V_[:, 0]], 1)); SP.calm(b); r3 = lambda v: tuple(round(float(q), 5) + 0. for q in v)
    return dict(buf=b, hulls=hulls, module=None, pivot="start joint on the centre line, z = 0 at the walking surface; the open channel lies on the left (+Y)", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", r3((*E, 0)), r3((*d2, 0)))], view=dict(az=35 if left else -60, eye=3.2, ground_z=-.05, fill=1.05), close=dict(at=(*(P * .8 + M * .2), 0) if left else (M[0] * .9, 1.6, 0), az=165, pitch=36, dist=2.2), sharp=52.,
        notes=f"Bend of {abs(deg)} degrees to the {'left' if left else 'right'} for the quay street ORRA-1602 of Batch_011 (4 m wide, channel on the left side). " + ("The channel lies on the inside of the bend: use it where the houses stand in the corner, at an outer corner of the quay. " if left else "The channel runs round the outside: use it at an inner corner of the quay. ") + f"Start and end lie on the centre line; the next piece is turned by {deg:+d} degrees in Blender axes ({-deg:+d} in Unreal). The flags of both arms meet on the mitre line, cut stones only there.")

def flag_wedge(seed):
    """Wedge of 45 degrees for the 2 m path; its open sides carry the border stones of ORRA-0102."""
    b = Buf(); f = math.pi / 4; R = rot("z", f)[:2, :2]; W = 1.; P = np.array([0, W]); E = P + R @ -P; H = 2 * W * math.tan(f / 2); M = np.array([H, -W]); mit = unit(M - P); nm = np.array([mit[1], -mit[0]]); nm = nm if nm @ (-1., 0) > 0 else -nm; polys = []
    for arm in (0, 1):
        for q, sid in R1.slab_layout(2., 102, 0):
            q = np.asarray(q, float) + ((1, 0) if arm == 0 else (-1, 0)); q = q if arm == 0 else q @ R.T + E; q = cut(q, P, nm if arm == 0 else -nm)
            if q is None or (arm == 0 and q[:, 0].max() < .01) or (arm == 1 and ((q - E) @ R)[:, 0].min() > -.01): continue
            polys.append((q, sid))
    R1.lay_slabs(b, polys); K = np.array([P, -P, M, P + R @ (-2 * P)]); K = K if poly_area(K) > 0 else K[::-1]; prism(b, K, (V(0, 0, -.018), I3), .08, GRIT, 7, moss=.4, grime=.45, wet=.2); d2 = R @ (1., 0)
    r3 = lambda v: tuple(round(float(q), 5) + 0. for q in v); e = [(0, -W, 0), (0, -1, 0)], [(*(E + R @ (0., -W)), 0), (*(R @ (0., -1.)), 0)]
    return dict(buf=b, clips=[((0, 0, 0), (-1, 0, 0), False), ((*E, 0), (*d2, 0), False), (e[0][0], e[0][1], False), (tuple(e[1][0]), tuple(e[1][1]), False)], hulls=[[(x, y, z) for z in (-.12, 0.) for x, y in K]], module=None, pivot="start joint on the centre line, z = 0 at the walking surface", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", r3((*E, 0)), r3((*d2, 0)))], view=dict(az=-60, eye=2.4, ground_z=-.03, fill=1.0), close=dict(at=(.4, 0, 0), dist=1.6),
        notes="Wedge of 45 degrees for the flag path ORRA-0102: closes the open triangle where two runs of 2 m tiles meet at an angle. Turns left as built; for a turn to the right enter it from its `end` side. Both open sides carry the same border stones as the tiles. Two wedges make a right angle, eight a ring round a well or tree.")
