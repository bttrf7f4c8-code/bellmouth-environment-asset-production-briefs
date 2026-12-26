"""Shared parts for schools, clinics and halls (ORRA-0841 to 0860, ORRA-1341 to 1360)."""
from trade_base import *
from orra_market import _lathe_uv
CAT = "Education, medicine and community"
SV = dict(az=-118, eye=1.45, fill=.80)

# ------------------------------------------------------------------ from the first school set (Batch_013)
def lying_book(b, c, yaw, h, d, t, dye, seed): book(b, A(c, float) + A([0, 0, t / 2]), rot("z", yaw) @ np.stack([Z, Y, -X], 1), h, d, t, dye, seed)

def grid(nu, nv): i, j = np.meshgrid(np.arange(nu - 1), np.arange(nv - 1), indexing="ij"); a = (i * nv + j).ravel(); return np.stack([a, a + nv, a + nv + 1, a + 1], 1)

def open_book(b, c, R, w, h, seed, dye=0):
    """Open book lying on its back: c = middle of the spine underneath, local X = across the pages, Y = up the page."""
    q = PBuf(); lobox(q, [(w * 2 + .012, h + .010, .0035)], [(0, 0, .00175)], np.eye(3), LEATHER, seed, 0., .3)
    for s in (-1, 1): u = np.linspace(0, 1, 12); z = .005 + .020 * np.sin(np.clip(u * 1.25, 0, 1) * np.pi) ** .8 * (1 - .35 * u) + .006 * (1 - u); G = A([[(s * (.002 + w * k), y, zz) for y in (-h / 2, 0, h / 2)] for k, zz in zip(u, z)]); G = G if s > 0 else G[::-1]; B0 = G.copy(); B0[..., 2] = .0036; nu, nv = 12, 3; V = np.vstack([G.reshape(-1, 3), B0.reshape(-1, 3)]); F = grid(nu, nv); m = nu * nv; F2 = F[:, ::-1] + m; e = []; idx = np.arange(m).reshape(nu, nv); ring = np.r_[idx[:-1, 0], idx[-1, :-1], idx[:0:-1, -1], idx[0, :0:-1]]; e = [(ring[i], ring[i] + m, ring[(i + 1) % len(ring)] + m, ring[(i + 1) % len(ring)]) for i in range(len(ring))]; F = np.vstack([F, F2, A(e)]); uv = np.stack([(0 if s < 0 else .5) + .5 * (.04 + .92 * ((V[:, 0] - (0 if s > 0 else -w)) / w)), .5 + .5 * (.05 + .9 * (V[:, 1] / h + .5)) + V[:, 2] * .2], 1); q.add(V, F, uv[F], vcol(V, seed, .12), PAPER)
    return b.merge(q.xform(R, A(c, float)))

def note(b, O, w, h, quad, seed, curl=.010, tilt=0., pin=True):
    """Pinned sheet on a wall that faces -Y: O = middle of its top edge. quad 0-3 picks one of the four drawn sheets, 4 = blank edge of the picture."""
    q = PBuf(); u, v = np.linspace(-.5, .5, 5), np.linspace(0, 1, 7); G = A([[(x * w, -.0016 - curl * k ** 3 * (.6 + .8 * abs(x)), -k * h) for k in v[::-1]] for x in u]); sheet(q, G, PAPER, seed, .0006); qx, qy = (quad % 2) * .5, (quad // 2) * .5; _lathe_uv(q, lambda Q: np.stack([qx + .02 + .46 * (Q[..., 0] / w + .5), 1 - (qy + .02 + .46 * np.clip(-Q[..., 2] / h, 0, 1)) + Q[..., 1] * .1], -1)); b.merge(q.xform(rot("y", tilt), A(O, float)))
    if pin: rnd(b, [(0, 0), (.0035, 0), (.0062, .003), (.004, .0065), (0, .0075)], A(O, float) + rot("y", tilt) @ A([0, -.0015, -.012]), BRASS, seed, 10, axis=-Y)

def rolled(b, c, W, seed, mat, turns=4, t=.007, core_r=.022, axis=X, tail=.06):
    """Roll of cloth on a wooden core: real spiral, a short loose tail in front."""
    q = PBuf(); a = np.linspace(0, turns * 2 * np.pi, turns * 22); r = core_r + .002 + t / 2 + (t + .0006) * a / (2 * np.pi); R = r[-1] + t / 2; y, z = r * np.sin(a - a[-1] + np.pi), r * np.cos(a - a[-1] + np.pi); k = np.linspace(0, 1, 6)[1:]; Q = np.concatenate([np.stack([y, z], 1), np.stack([y[-1] - tail * k, z[-1] + 0 * k], 1)[:len(k) if tail > 0 else 0]]); xs = np.linspace(-W / 2, W / 2, 5); G = A([[(x + .003 * math.sin(i * .5), p[0], p[1] + R + .0005) for i, p in enumerate(Q)] for x in xs]); sheet(q, G, mat, seed, t * .88); rod(q, (-W / 2 - .03, 0, R + .0005), (W / 2 + .03, 0, R + .0005), core_r, OILED, seed, 18); Rm = np.stack([unit(axis), np.cross(Z, unit(axis)), Z], 1); b.merge(q.xform(Rm, A(c, float))); return R

def bell(b, c, R, seed, mat=BRASS):
    """Open bell hanging from c: crown, waist, flared lip, clapper."""
    q = PBuf(); rnd(q, [(0, 0), (R * .30, -R * .02), (R * .52, -R * .14), (R * .60, -R * .40), (R * .66, -R * .95), (R * .80, -R * 1.35), (R, -R * 1.62), (R * 1.01, -R * 1.68), (R * .95, -R * 1.69), (R * .72, -R * 1.34), (R * .58, -R * .95), (R * .52, -R * .42), (R * .44, -R * .20), (0, -R * .12)][::-1], (0, 0, 0), mat, seed, 36); [band(q, R * r - .001, z * R, z * R + .005, .003, seed, n=36, mat=mat) for r, z in ((.605, -.46), (.70, -1.08))]; rod(q, (0, 0, -R * .1), (0, 0, -R * 1.35), .006, IRON, seed, 9); blob(q, (0, 0, -R * 1.45), (R * .16,) * 3, IRON, seed, 2, .03); loop(q, (0, 0, R * .16), R * .17, R * .055, Y, mat, seed, 20, 7); return b.merge(q.xform(t=A(c, float)))

def globe_ball(b, c, R, seed, nu=48, nv=24):
    q = PBuf(); u, v = np.linspace(0, 1, nu + 1), np.linspace(0, 1, nv + 1); V = A([(R * math.cos((k - .5) * np.pi) * math.cos((i - .5) * 2 * np.pi), R * math.cos((k - .5) * np.pi) * math.sin((i - .5) * 2 * np.pi), R * math.sin((k - .5) * np.pi)) for i in u for k in v]); V = V.reshape(nu + 1, nv + 1, 3); I = np.arange((nu + 1) * (nv + 1)).reshape(nu + 1, nv + 1); id_ = I.copy(); id_[-1] = id_[0]; id_[:, 0] = I[0, 0]; id_[:, -1] = I[0, -1]; F, U = [], []
    for i in range(nu):
        for k in range(nv):
            a = [(i, k), (i + 1, k), (i + 1, k + 1), (i, k + 1)]
            if k == 0: a = [(i, 0), (i + 1, 1), (i, 1)]; t = [(u[i] + .5 / nu, 0), (u[i + 1], v[1]), (u[i], v[1])]
            elif k == nv - 1: a = a[:2] + [(i, k + 1)]; t = [(u[i], v[k]), (u[i + 1], v[k]), (u[i] + .5 / nu, 1)]
            else: t = [(u[x], v[y]) for x, y in a]
            f = [id_[x, y] for x, y in a]; F.append(f + [-1] * (4 - len(f))); U.append(t + [t[0]] * (4 - len(t)))
    F = A(F); used, inv = np.unique(F[F >= 0], return_inverse=True); G = np.full(F.shape, -1); G[F >= 0] = inv; P = V.reshape(-1, 3)[used]; q.add(P, G, A(U, float), vcol(P, seed, .08), GLOBE); return b.merge(q.xform(t=A(c, float)))

def towel(b, c, w, l0, l1, seed, mat=CANVAS, r=.012, axis=Y, out=X):
    """Cloth over a rail through c along `axis`; it hangs l0 on the `out` side and l1 behind."""
    c, e, o = A(c, float), A(axis, float), A(out, float); g = np.random.default_rng(seed); ph = g.uniform(0, 6); q = [(-1, -l1 * k) for k in (1, .7, .35, .08)] + [(math.cos(t), r * math.sin(t)) for t in np.linspace(np.pi, 0, 7)] + [(1, -l0 * k) for k in (.08, .35, .7, 1)]; u = np.linspace(-.5, .5, 13); G = A([[c + e * (x * w * (1 - .04 * min(1, abs(z) / l0))) + o * (s * (r + .001) + s * .006 * min(1, max(0, -z) / .1) * (1 + math.sin(x * 21 + ph + z * 5))) + Z * z for s, z in q] for x in u]); nrm_ = np.cross(G[1, 5] - G[0, 5], G[0, 6] - G[0, 5]); G = G if nrm_[2] > 0 else G[::-1]; return sheet(b, G, mat, seed, .0032)
