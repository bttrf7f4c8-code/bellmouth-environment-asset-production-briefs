"""Shared parts of Batch_077: near pieces of the concept pictures.

Land pieces: z = 0 is the ground, the finished floor or the point they hang from; whoever uses the piece stands at -Y (Unreal: +Y).
Boats and boat gear: +X is the bow, z = 0 is the water line."""
import math
import numpy as np
import orra_core as core
from np_deckgear import *
from orra_core import key_seed, noise3, box_hull, TILE_M, register_material
from orra_props import disc_hull, bar_hull, gear
from orra_flora import (cloud, ellipsoid, grow, radii, relax, wood, surface_roots, root_flare, limb, leaves, sprigs, needles, spikes, blades, arc, nrm, UP, LEAF2, LEAF4, LEAF_LONG, LEAF8, CELL, ATLAS, BARK_OAK, BARK_PALE)
from civ_base import quadwall, weave, rim, lant, dial, curl
from kit_tint import tint_instance
EMBER = register_material("M_BM_EmberGlow", 1., kind="emissive", color=(1., .27, .05))
CORK = tint_instance(BARK_PALE, "Cork", (.86, .62, .42))
LILAC = tint_instance(ATLAS, "WisteriaLilac", (1.62, 1.52, 2.05)); core.MAT_KIND[LILAC] = "foliage"      # petals: the same leaf atlas, lighter
def tex_bark_fig(out, n=1024):
    """Smooth silver-grey bark of a fig tree, 0.8 m: faint folds along the limb (U), pale breathing pores, grey-green lichen film."""
    lo, mid, fine = fbm(n, 4, 4, 5, 7451), fbm(n, 22, 14, 5, 7452), fbm(n, 170, 170, 2, 7453); fold = fbm(n, 5, 34, 4, 7454); f1, _, cid = worley(n, 40, 7455); pore = sstep(.16, .07, f1) * (cid > .35); crack = sstep(.045, .0, np.abs(fbm(n, 4, 13, 4, 7456))) * sstep(.05, .35, lo); O = np.ones((n, n, 3), np.float32); t = np.clip(.52 + .26 * lo + .20 * mid + .10 * fold + .07 * fine, 0, 1)
    rgb = ramp(t, [(0, (.330, .315, .285)), (.45, (.480, .465, .425)), (.8, (.590, .575, .530)), (1, (.670, .655, .610))]); rgb = mix(rgb, col(.660, .610, .520) * O, .55 * pore); rgb = mix(rgb, col(.430, .470, .370) * O, .42 * sstep(.12, .50, fbm(n, 6, 6, 5, 7457))); rgb = mix(rgb, col(.250, .225, .195) * O, .55 * crack); finish(out, "BarkFig", .8, rgb, 1.1 * fold + .7 * mid + .3 * fine + .5 * pore - 1.2 * crack, .80 + .06 * mid, 0., ao_px=(3, 10))
BARK_FIG = register_material("M_BM_BarkFig", .8, tex_bark_fig)          # smooth grey bark, same texture as in Batch_074
_gm = core.get_material
def get_material(name, texdir):
    """Pictures only: embers glow weaker and redder than a lamp."""
    import bpy
    new = name not in bpy.data.materials; m = _gm(name, texdir)
    if new and name == EMBER: p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Emission Color"].default_value = (1., .13, .01, 1); p.inputs["Emission Strength"].default_value = .30
    if new and name == LILAC:                                                       # light that comes through a petal stays lilac
        for n in m.node_tree.nodes:
            if n.type == "MIX" and tuple(round(v, 2) for v in n.inputs[7].default_value)[:3] == (2.3, 2.1, .9): n.inputs[7].default_value = (1.25, 1.10, 1.30, 1)
    return m
core.get_material = get_material

def fewer(b, table):
    """Puts small areas of one material on a similar one that the piece already has: {old: new}. The texture keeps its size in metres."""
    for old, new in table.items():
        if old not in b.mats: continue
        if new not in b.mats: b.mats.append(new)
        i, j = b.mats.index(old), b.mats.index(new); k = TILE_M[old] / TILE_M[new]
        for q, m in enumerate(b.M):
            hit = m == i
            if hit.any(): b.U[q] = np.where(hit[:, None, None], b.U[q] * k, b.U[q]); b.M[q] = np.where(hit, j, m)
    left = sorted({int(x) for m in b.M for x in np.unique(m)}); pos = np.zeros(len(b.mats), int); pos[left] = np.arange(len(left)); b.M = [pos[m] for m in b.M]; b.mats = [b.mats[o] for o in left]; return b

def last_as(b, mat):
    """The part added last gets another material."""
    if mat not in b.mats: b.mats.append(mat)
    b.M[-1] = np.full_like(b.M[-1], b.mats.index(mat)); return b
def net_on(b, fn, nu, nv, seed, r=.0010, mat=ROPE, sub=2, knot=1.9, border=None, seg=3):
    """Knotted net with diamond meshes on the surface fn(u, v): nu x nv half meshes. Every knot is a thickening where two cords cross."""
    lines = [[(i, j0 + k * s) for k, i in enumerate(range(nu + 1)) if 0 <= j0 + k * s <= nv] for s in (1, -1) for j0 in range(-nu if s > 0 else 0, nv + 1 if s > 0 else nv + nu + 1) if j0 % 2 == 0]
    for n, L in enumerate(lines):
        if len(L) < 2: continue
        t = np.linspace(0, len(L) - 1, (len(L) - 1) * sub + 1); L = A(L, float); q = np.stack([np.interp(t, np.arange(len(L)), L[:, k]) for k in (0, 1)], 1); tube(b, A([fn(u / nu, v / nv) for u, v in q]), np.where(np.abs(t - np.round(t)) < 1e-6, r * knot, r), mat, seg, key_seed(seed, n))
    for e in border or (): tube(b, A([fn(*e(t)) for t in np.linspace(0, 1, 90)]), r * 2.2, mat, 5, key_seed(seed, "b", str(e(0))))
    return b
def laid(b, P, r, seed, mat=ROPE, strands=3, lay=7., seg=7, k=None):
    """Thick laid rope: strands that wind round each other along the line P. lay = length of one turn in rope radii."""
    P = A(P, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; n = k or max(8, int(s[-1] / (r * lay) * 9)); t = np.linspace(0, s[-1], n); Q = np.stack([np.interp(t, s, P[:, j]) for j in range(3)], 1); T = nrm_rows(np.gradient(Q, axis=0)); u = np.cross(T, Z); bad = np.linalg.norm(u, axis=1) < .2; u[bad] = np.cross(T[bad], X); u = nrm_rows(u)
    for i in range(1, n):
        if u[i] @ u[i - 1] < 0: u[i] = -u[i]
    v = np.cross(T, u)
    for j in range(strands): a = 2 * np.pi * (t / (r * lay) + j / strands); tube(b, Q + r * .50 * (np.cos(a)[:, None] * u + np.sin(a)[:, None] * v), r * .54, mat, seg, key_seed(seed, j), grime=.5)
    return b
def wall_box(p0, p1, z0, z1, t):
    """Collision block for a straight wall between two ground points; t = thickness to the left of p0 -> p1."""
    p0, p1 = A(p0, float)[:2], A(p1, float)[:2]; d = (p1 - p0) / np.linalg.norm(p1 - p0); n = A([-d[1], d[0]]); return [(*q, z) for q in (p0, p1, p1 + n * t, p0 + n * t) for z in (z0, z1)]
def cork(b, c, axis, R, L, seed):
    """Cork float with round shoulders and a hole for the line."""
    a = np.linspace(0, np.pi / 2, 5); e = R * .55; P = [(R * .16, -L / 2)] + [(R - e + e * math.sin(q), -L / 2 + e - e * math.cos(q)) for q in a] + [(R - e + e * math.cos(q), L / 2 - e + e * math.sin(q)) for q in a] + [(R * .16, L / 2)]; return lathe(b, P, c, axis, 20, CORK, seed, closed=False, grime=.5, rfn=lambda th, r: r * (1 + .025 * np.sin(th * 3 + seed % 7) + .012 * np.sin(th * 7)))
