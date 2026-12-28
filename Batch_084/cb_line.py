"""Short mooring line between the iron mushroom bollard and the bow of the cabin boat (harbour picture). Rope code of Batch_079."""
from way_base import *
CAT = "Harbor and coastal structures"
def laid(b, P, r, seed, mat=ROPE, strands=3, lay=7., seg=8, k=None):
    P = A(P, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; n = k or max(8, int(s[-1] / (r * lay) * 13)); t = np.linspace(0, s[-1], n); Q = np.stack([np.interp(t, s, P[:, j]) for j in range(3)], 1); T = nrm_rows(np.gradient(Q, axis=0)); u = np.cross(T, Z); bad = np.linalg.norm(u, axis=1) < .2; u[bad] = np.cross(T[bad], X); u = nrm_rows(u)
    for i in range(1, n):
        if u[i] @ u[i - 1] < 0: u[i] = -u[i]
    v = np.cross(T, u)
    for j in range(strands): a = 2 * np.pi * (t / (r * lay) + j / strands); tube(b, Q + r * .50 * (np.cos(a)[:, None] * u + np.sin(a)[:, None] * v), r * .54, mat, seg, key_seed(seed, j), grime=.5)
    return b
def whip(b, c, d, L, r0, r1, seed, cord=.0042):
    """Thin cord wound tightly round a splice; radius r0 at c, r1 at c + d * L; the last turns are pulled under."""
    B_ = basis(d); d = unit(d); n = int(L / (cord * 1.75)); a = np.linspace(0, 2 * np.pi * n, n * 12 + 1); t = np.linspace(0, 1, len(a)); R_ = r0 + (r1 - r0) * t + cord * .7 + .0012 * np.sin(a * .37); R_[:3] -= A([.010, .006, .003]); R_[-3:] -= A([.003, .006, .010]); tube(b, A(c) + d * (t * L)[:, None] + B_[:, 0] * (R_ * np.cos(a))[:, None] + B_[:, 1] * (R_ * np.sin(a))[:, None], cord, ROPE, 5, seed, grime=.75)
def crom_(P, n):
    P = A(P, float); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); t = np.linspace(0, len(P) - 1 - 1e-9, n); i = t.astype(int); f = (t - i)[:, None]; a, c, d, e = Q[i], Q[i + 1], Q[i + 2], Q[i + 3]; return .5 * (2 * c + (d - a) * f + (2 * a - 5 * c + 4 * d - e) * f ** 2 + (3 * c - a - 3 * d + e) * f ** 3)
def line(seed, run, note, hull_n):
    """Eye round the neck of the bollard, spliced, then the line along run."""
    b = PBuf(); r = .024; R = .135; a = np.linspace(.42, 2 * np.pi - .42, 26); eye = np.stack([R * np.cos(a), R * np.sin(a), .195 + .018 * np.cos(a)], 1); s0 = A([.42, 0, .20]); up = np.vstack([[s0], [(.30, .016, .203)], eye, [(.30, -.016, .203)], [s0]]); laid(b, crom_(up, 90), r, seed); P = crom_(run, 140); laid(b, P, r, seed + 1); c = s0 + (P[6] - s0) * .2
    whip(b, s0 + A([-.135, 0, 0]), X, .15, r * 1.72, r * 1.22, seed + 11)
    e = P[-1]; d = unit(P[-1] - P[-4]); side = unit(np.cross(d, Z)); B2 = np.cross(side, d); a = np.linspace(.5, 2 * np.pi - .5, 22); lp = e + d * .115 - (d * np.cos(a)[:, None] * .115 - side * np.sin(a)[:, None] * .075); laid(b, crom_(np.vstack([[e - d * .03], lp, [e - d * .03]]), 60), r * .92, seed + 3)
    whip(b, e - d * .115, d, .13, r * 1.10, r * 1.62, seed + 12)
    z0 = float(b_min(b)); return res(b, hulls=[], connections=[("bollard", (0, 0, .195), (0, 0, 1)), ("boat", tuple(np.round(e + d * .115, 3)), tuple(np.round(d, 4)))], pivot="axis of the bollard at the quay surface, line towards +X", view=dict(az=-100, eye=1.3, fill=.95, ground_z=min(z0, 0.)), close=dict(at=(.35, 0, .16), dist=1.0, az=-120, pitch=26), sharp=60., notes=note + " Rope 48 mm, three strands; the eye fits the neck of ORRA-0085_TimberBollard_IronMushroom. Turn it about its origin and stretch it along X by up to 10 % to reach the cleat. No collision.")
def b_min(b): return min(v[:, 2].min() for v in b.V)
def line_short(seed):
    """From the bollard over the edge of the quay in a long low bow up to the hawse of the boat, 4.5 m away and a hand above the level of the quay."""
    t = np.linspace(0, 1, 12)[1:]; return line(seed, np.vstack([[(.42, 0, .20), (.60, 0, .155), (.78, 0, .10), (.95, 0, .055)], np.c_[1.05 + 3.35 * t, 0 * t, .030 + .10 * t - 1.55 * t * (1 - t) ** 1.15]]), "Slack mooring line, 4.4 m from the bollard to the boat: it clears the edge of the quay up to 0.95 m from the bollard and hangs in a shallow bow.", 3)
def line_down(seed):
    """From the bollard over the edge of a high quay down to the stern of the cabin boat, whose hawse lies 0.65 m below the quay."""
    t = np.linspace(0, 1, 12)[1:]; return line(seed, np.vstack([[(.42, 0, .20), (.60, 0, .150), (.76, 0, .095), (.90, 0, .030)], np.c_[1.00 + 2.95 * t, 0 * t, -.030 - .64 * t - 1.10 * t * (1 - t)]]), "Slack mooring line, 4 m from the bollard on a high quay down to a boat whose hawse lies 0.65 m lower: it clears the edge of the quay up to 0.85 m from the bollard.", 3)
ROWS = ((85, "MooringLine_Slack4m4", line_short), (85, "MooringLine_FallingAway4m", line_down))
