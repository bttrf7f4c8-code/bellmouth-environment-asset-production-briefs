"""New poses, ages and builds for the animals of Batch_017.

A new body is sculpted from its own joints. To colour it, every point of its surface is taken back to the matching place on the neutral animal (`Repose`), so the coat, feathers and
scales of a species stay the same whatever the animal does. Lengths along and across each limb are matched separately: a cub gets the same markings on shorter legs."""
import functools, math
import numpy as np
import orra_core as core
from orra_core import *
from orra_flora import *
from orra_props import *
from orra_props import unit
from orra_plants import path
from orra_creatures import *
from orra_animals import *

A = np.array
def frame3(T, ref):
    """Right-handed frame (columns) with the first axis along T and the second as close to ref as possible."""
    T = unit(A(T, float)); r = A(ref, float); r = r if abs(T @ unit(r)) < .97 else A([0, 0, 1.]) if abs(T[2]) < .9 else A([1., 0, 0]); y = unit(r - T * (T @ r)); return np.stack([T, y, np.cross(T, y)], 1)
def aim(pitch=0., yaw=0., roll=0.):
    """Head frame in degrees: pitch > 0 = nose down, yaw > 0 = to the left. Columns: nose, left, up."""
    p, y, r = np.radians([pitch, yaw, roll]); M = np.stack([A([math.cos(p), 0, -math.sin(p)]), A([0, 1., 0]), A([math.sin(p), 0, math.cos(p)])], 1); Rx = A([[1, 0, 0], [0, math.cos(r), -math.sin(r)], [0, math.sin(r), math.cos(r)]]); return rot("z", y) @ M @ Rx
class Head:
    """Place, direction and proportions of a head. muz = (x0, f): everything in front of x0 becomes f times as long; ear = (z0, f): everything above z0 becomes f times as tall."""
    def __init__(s, O, M=None, k=1., muz=None, ear=None, O0=(0, 0, 0), M0=None): s.O, s.M, s.k, s.muz, s.ear, s.O0, s.M0 = A(O, float), np.eye(3) if M is None else M, k, muz, ear, A(O0, float), np.eye(3) if M0 is None else M0
    def warp(s, p):
        p = np.array(p, float)
        if s.muz: x0, f = s.muz; p[..., 0] = np.where(p[..., 0] > x0, x0 + (p[..., 0] - x0) * f, p[..., 0])
        if s.ear: z0, f = s.ear; p[..., 2] = np.where(p[..., 2] > z0, z0 + (p[..., 2] - z0) * f, p[..., 2])
        return p
    def __call__(s, *p): return s.O + s.k * (s.warp(p if len(p) == 3 else p[0]) @ s.M.T)
    def dir(s, *d): return s.M @ A(d, float)
    def back(s, P):
        p = (P - s.O) @ s.M / s.k
        if s.muz: x0, f = s.muz; p[:, 0] = np.where(p[:, 0] > x0, x0 + (p[:, 0] - x0) / f, p[:, 0])
        if s.ear: z0, f = s.ear; p[:, 2] = np.where(p[:, 2] > z0, z0 + (p[:, 2] - z0) / f, p[:, 2])
        return p
class Repose:
    """Collects matching limbs of the new and of the neutral animal. at(P, N) gives the neutral place and normal; fwd(D) turns directions of the neutral animal into the new pose."""
    def __init__(s, sharp=7): s.q, s.sharp, s.key = [], sharp, None
    def chain(s, new, old, rn, ro, ref=(0, 1., 0), ref0=(0, 1., 0), gain=1.):
        new, old = A(new, float), A(old, float); rn, ro = np.broadcast_to(A(rn, float), (len(new),)), np.broadcast_to(A(ro, float), (len(old),))
        for i in range(len(new) - 1): s.q.append(("seg", new[i], new[i + 1], old[i], old[i + 1], rn[i:i + 2], ro[i:i + 2], frame3(new[i + 1] - new[i], ref), frame3(old[i + 1] - old[i], ref0), gain))
        return s
    def head(s, h, a, b, r, gain=1.25): s.q.append(("head", h, A(a, float), A(b, float), r, gain)); return s
    def rigid(s, O, M, k, O0, a, b, r, gain=1.): return s.head(Head(O, M, k, O0=O0), a, b, r, gain)
    def at(s, P, N):
        P = np.asarray(P, float); key = (len(P), float(P[0].sum()), float(P[-1].sum()), float(P[len(P) // 2].sum()))
        if key == s.key: return s.res
        W = np.zeros(len(P)); Q = np.zeros_like(P); B = np.zeros((len(P), 3, 3))
        for q in s.q:
            if q[0] == "seg": _, a, b, a0, b0, rn, ro, Rn, Ro, g = q; d = b - a; t = np.clip((P - a) @ d / (d @ d), 0, 1); off = P - a - t[:, None] * d; r = rn[0] + (rn[1] - rn[0]) * t; k = (ro[0] + (ro[1] - ro[0]) * t) / r; p = a0 + t[:, None] * (b0 - a0) + k[:, None] * (off @ (Rn @ Ro.T)); D = np.linalg.norm(off, axis=1) / r; M = Rn @ Ro.T
            else: _, h, a, b, r, g = q; l = h.back(P); d = b - a; t = np.clip((l - a) @ d / max(d @ d, 1e-12), 0, 1); D = np.linalg.norm(l - a - t[:, None] * d, axis=1) / r; p = h.O0 + l @ h.M0.T; M = h.M @ h.M0.T
            w = (g / np.maximum(D, .12)) ** s.sharp; W += w; Q += w[:, None] * p; B += w[:, None, None] * M
        Q /= W[:, None]; B /= W[:, None, None]; N0 = nrm(np.einsum("nij,ni->nj", B, np.asarray(N, float))); s.key, s.res, s.B = key, (Q, N0), B; return s.res
    def fwd(s, D): return np.einsum("nij,nj->ni", s.B, D)
    def paint(s, fn, extra=None):
        """Painter of the neutral animal, used on the new body. extra(P, N, Q, c, h, r, st, cl) may change the result."""
        def go(P, N, st, cl): Q, N0 = s.at(P, N); c, h, r = fn(Q, N0, st, cl); return extra(P, N, Q, c, h, r, st, cl) if extra else (c, h, r)
        return go
    def flow(s, fn): return lambda P, N: s.fwd(fn(*s.at(P, N)))
    def place(s, fn):
        """Mask or length that is written for the neutral animal."""
        return lambda P: fn(s.at(P, np.zeros_like(P) + Z)[0])
def step(P, d, sel=None):
    """Joints moved by d (one leg a step ahead of the other); sel = factors per joint."""
    P = A(P, float); k = np.ones(len(P)) if sel is None else A(sel, float); return P + k[:, None] * A(d, float)
def side(P, e): return A(P, float) * A([1, e, 1.])
