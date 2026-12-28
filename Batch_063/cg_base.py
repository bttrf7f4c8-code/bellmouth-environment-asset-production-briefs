"""Shared by Batch_063 (containers, open, used and repaired): barrels stave by stave, jars, amphorae, parcels, bags, salvaged parts and long tools."""
from mk_base import *
from cargo_base import mark_brand, weave_panel, strip, shackle, toggle, net_round, prof_at, torn, lug, pallet, box_rope, straw_heap, roll as cloth_roll, plate as badge, panel as side_panel, rope_grip as grip_rope
from orra_vehicle import RED as REDP
CAT = "Containers, resources and inventory props"
CV = dict(az=-116, eye=1.40, fill=.82)
RI = "M_BM_RailIron"

def tex_sand(out, n=1024):
    """Dry coarse sand, raked flat: grains, a few dark ones, soft hollows. One tile covers 1 m."""
    lo, mid, fine, grit = fbm(n, 4, 4, 4, 811), fbm(n, 22, 22, 4, 812), fbm(n, 240, 240, 2, 813), fbm(n, 420, 420, 1, 814); rgb = ramp(np.clip(.50 + .22 * lo + .16 * mid + .34 * fine, 0, 1), [(0, (.330, .285, .220)), (.4, (.470, .410, .320)), (.75, (.590, .525, .420)), (1, (.690, .625, .520))]); rgb = np.where((grit > .52)[..., None], rgb * .52, rgb); rgb = np.where((grit < -.55)[..., None], np.minimum(rgb * 1.35, .82), rgb)
    finish(out, "SandDry", 1., rgb, lo * 4 + mid * 1.6 + fine * .9 + grit * .35, .86 + .05 * lo, ao_k=.3)
SAND = register_material("M_BM_SandDry", 1., tex_sand)

def small_(zm, lens=62, fill=.84, up=.40, **k): return dict(CV, **{**small(zm, lens, fill, up), **k})
def barrel_r(R, L, bulge=.14): return lambda z: R * (1 - bulge + bulge * math.sqrt(max(0., 1 - (2 * min(1, max(0, z / L)) - 1) ** 2)) ** 1.2)
def staves(b, R, L, seed, keep, n=20, bulge=.14, w=.022, mat=OILED, z0=0., z1=None, gap=.0012, grime=.45):
    """Barrel wall built of single staves; `keep` lists the numbers that are there, stave i covers the angle (i .. i + 1) * 360 / n."""
    f = barrel_r(R, L, bulge); z1 = L if z1 is None else z1
    for i in keep:
        g = gap / R; a = np.linspace(2 * np.pi * i / n + g, 2 * np.pi * (i + 1) / n - g, 4); zs = np.linspace(z0, z1, 13); slab_grid(b, A([[((f(z) - w / 2) * math.cos(t), (f(z) - w / 2) * math.sin(t), z) for z in zs] for t in a]), w, mat, key_seed(seed, i), grime=grime, swap=True)
        if (i + 1) % n in keep: h = (gap + .004) / R; e = 2 * np.pi * (i + 1) / n; slab_grid(b, A([[((f(z) - w / 2) * math.cos(t), (f(z) - w / 2) * math.sin(t), z) for z in (z0 + .010, *zs[1:-1], z1 - .010)] for t in (e - h, e + h)]), w * .4, mat, key_seed(seed, i, "t"), grime=.9, swap=True)      # tongue in the joint, so that no daylight comes through
    return f
def hoop_arc(b, r, z, a0, a1, seed, w=.034, t=.0034, mat=IRON):
    """Iron hoop over part of the circle (angles in radians, counter-clockwise)."""
    a = np.linspace(a0, a1, max(6, int(abs(a1 - a0) / .13))); N = np.stack([np.cos(a), np.sin(a), 0 * a], 1); return sweep(b, N * (r + t / 2) + Z * z, Z, N, w, t, mat, seed, 8, 5., .7)
def sector(b, R, a0, a1, z, t, seed, mat=OILED, n=40, uvang=0.):
    """Part of a round board, top face at z."""
    P = [(0, 0)] + [(R * math.cos(t_), R * math.sin(t_)) for t_ in np.linspace(a0, a1, n)]; return slab(b, P, (A([0, 0, z]), X3), t, mat, seed, .002, uvang)
def sjar(b, R, H, seed, mat, fill=None, level=.72, line=None, n=44):
    """Storage jar that stacks: the ring on its lid holds the foot of the next one. Stands on z = 0, open."""
    P = [(0, .006), (R * .66, .006), (R * .70, 0), (R * .74, .002), (R * .76, .016), (R * .97, H * .20), (R, H * .34), (R, H * .66), (R * .94, H * .82), (R * .80, H * .92), (R * .79, H * .955), (R * .86, H * .975), (R * .86, H), (R * .82, H + .002), (R * .72, H * .985), (R * .71, H * .92), (R * .87, H * .81), (R * .93, H * .66), (R * .93, H * .34), (R * .88, H * .20), (R * .66, .022), (0, .020)]
    rnd(b, P, (0, 0, 0), mat, seed, n); band(b, R * 1.0005, H * .47, H * .47 + .008, .0012, seed + 1, mat=line) if line else None
    if fill: r = float(np.interp(H * level, [.022, H * .20, H * .34, H * .66, H * .81, H * .92], [R * .66, R * .88, R * .93, R * .93, R * .87, R * .71])) - .001; rnd(b, [(r, H * level - .012), (r * .96, H * level), (r * .6, H * level + .012), (r * .25, H * level + .017), (0, H * level + .018)], (0, 0, 0), fill, seed + 2, 30)
def sjar_lid(b, R, H, seed, mat, z=None, n=40):
    """Lid of a storage jar with its stacking ring; z = height of its rim."""
    z = H if z is None else z; return rnd(b, [(0, .002), (R * .68, .002), (R * .69, .004), (R * .90, .004), (R * .92, .008), (R * .90, .013), (R * .80, .015), (R * .80, .027), (R * .77, .028), (R * .75, .018), (R * .26, .022), (R * .24, .030), (R * .12, .036), (0, .037)], (0, 0, z), mat, seed, n)
def amphora(b, R, H, seed, mat=TERRA, slip=None, foot=True, n=52, broken=False):
    """Two-handled amphora with an open mouth. Handles along X."""
    P = [(0, .012), (R * .20, .012), (R * .24, 0), (R * .28, .004), (R * .26, H * .05), (R * .42, H * .14)] if foot else [(0, 0), (R * .10, .002), (R * .16, .016), (R * .20, H * .08), (R * .40, H * .17)]
    O_ = [(R * .72, H * .29), (R * .94, H * .43), (R, H * .56), (R * .95, H * .67), (R * .74, H * .755), (R * .42, H * .81), (R * .30, H * .85), (R * .275, H * .92), (R * .30, H * .955), (R * .38, H * .975), (R * .38, H), (R * .33, H + .003), (R * .24, H * .985), (R * .21, H * .92), (R * .23, H * .85), (R * .34, H * .80), (R * .68, H * .735), (R * .88, H * .66), (R * .93, H * .56), (R * .87, H * .43), (R * .62, H * .28), (0, H * .20)]
    rnd(b, P + O_, (0, 0, 0), mat, seed, n)
    for e in (-1, 1): tube(b, path(0, [(e * R * .26, 0, H * .925), (e * R * .46, 0, H * .945), (e * R * .66, 0, H * .900), (e * R * .72, 0, H * .83), (e * R * .70, 0, H * .755)], 0, 18), R * np.linspace(.072, .088, 18), mat, 10, key_seed(seed, e))
    if slip: [band(b, R * k, H * z, H * z + .010, .0010, key_seed(seed, z), mat=slip) for k, z in ((1.0005, .553),)]
def neck_z(H): return H + .003
def cord_round(b, hx, hz, c, ax, r, seed, mat=ROPE, rc=.010):
    """Cord round a box section: ax 0 runs over X, 1 over Y; hx = half width, hz = half height, c = middle."""
    P = A(rrect(hx + r * .8, hz + r * .8, rc, 4)[0]); c = A(c, float); return tube(b, A([c + (X if ax == 0 else Y) * u + Z * v for u, v in P]), r, mat, 6, seed, closed=True)
def parcel(b, W, H, T, seed, mat=WRAPP, cords=(0., 0.), seal=False, bow=True, cmat=ROPE, amp=.0016):
    """Flat wrapped parcel lying on z = 0, W along X, H along Y; the ends are folded over, one cord each way."""
    s = lambda *k: key_seed(seed, *k); block(b, (W, H, T), (0, 0, T / 2), mat=mat, seed=s("b"), r=min(.010, T * .3), step=.045, amp=amp, grime=.25)
    for e in (-1, 1): w = min(H * .46, W * .30); slab(b, ccw([(e * (W / 2 - .003), -H / 2 + .006), (e * (W / 2 - .003), H / 2 - .006), (e * (W / 2 - w * .75), 0)]), (A([0, 0, T + .0010]), X3), .0012, mat, s("f", e), .0004)
    if cords is not None: r = .0019; cord_round(b, W / 2, T / 2, (0, cords[1], T / 2), 0, r, s("c0"), cmat); cord_round(b, H / 2, T / 2, (cords[0], 0, T / 2), 1, r, s("c1"), cmat); tie_bow(b, (cords[0], cords[1], T + .0045), X, Z, s("bw"), cmat, .55, .0035, .05) if bow else None
    if seal: lathe(b, [(0, 0), (.014, 0), (.0155, .0016), (.012, .0036), (.009, .0026), (0, .0026)], (cords[0] - W * .22 if cords else 0, H * .16, T + .0018), Z, 20, REDP, s("sl"), closed=False)
def bagform(b, a, c, H, seed, mat, top=1.1, t=.0034, p=3.4, rows=None, n=56, sag=0., wob=.004, lean=(0., 0.)):
    """Soft open bag: super-elliptic section, closed bottom, real inside. rows = (scale, height share)."""
    rows = rows or [(.03, .006), (.60, 0.), (.90, .006), (.99, .05), (1.03, .25), (1.02, .55), (1 + (top - 1) * .6, .82), (top, 1.)]; S_ = superell(a, c, p, n); S_ = np.vstack([S_, S_[:1]]); k, z = A(rows).T; q = np.linspace(0, 1, 23); u = np.r_[0, np.cumsum(np.hypot(np.diff(k) * a, np.diff(z) * H))]; u /= u[-1]; ks, zs = np.interp(q, u, k), np.interp(q, u, z) * H; ph = np.random.default_rng(seed).uniform(0, 6, 3)
    G = A([[(x * kk + lean[0] * zz + wob * math.sin(5 * th + ph[0] + 9 * zz) * zz / H, y * kk + lean[1] * zz + wob * math.sin(4 * th + ph[1] - 11 * zz) * zz / H, zz - sag * (zz / H) ** 2 * (.5 + .5 * math.sin(2 * th + ph[2]))) for kk, zz in zip(ks, zs)] for (x, y), th in zip(S_, np.linspace(0, 2 * np.pi, n + 1))]); G[-1] = G[0]; slab_grid(b, G, t, mat, seed, grime=.45); return G
def spring(b, c, d, R, L, turns, seed, r=.0026, mat=STEELW):
    t = np.linspace(0, turns * 2 * np.pi, turns * 14); q = PBuf(); tube(q, np.stack([R * np.cos(t), R * np.sin(t), L * t / t[-1]], 1), r, mat, 6, seed); return b.merge(q.xform(basis(unit(d)), A(c, float)))
def elbow(b, p, d0, d1, r, seed, mat=BROWNCOP, L=.045):
    d0, d1 = unit(d0), unit(d1); p = A(p, float); k = L / .045; tube(b, path(0, [p + d0 * L, p + d0 * .020 * k, p + (d0 + d1) * .006 * k, p + d1 * .020 * k, p + d1 * L], 0, 16), r, mat, 14, seed); [lathe(b, [(r * .74, 0), (r * 1.30, 0), (r * 1.30, .014 * k), (r * .74, .014 * k)], p + d * .036 * k, d, 20, mat, seed) for d in (d0, d1)]
def stop_valve(b, p, R3, seed, s=1., wmat=REDP):
    """Brass stop valve with a painted hand wheel, body along X, spindle up."""
    q = PBuf(); rnd(q, [(.012, -.046), (.021, -.046), (.021, -.030), (.0155, -.027), (.0155, .027), (.021, .030), (.021, .046), (.012, .046)], (0, 0, 0), BRASS, seed, 24, axis=X); rnd(q, [(0, 0), (.0165, 0), (.0165, .020), (.0110, .026), (.0110, .040), (.0150, .041), (.0150, .052), (.0060, .055), (.0050, .082), (0, .082)], (0, 0, .004), BRASS, seed + 1, 22); wheel(q, (0, 0, .080), Z, .034, seed + 2, 5, wmat, .0042, .009); return b.merge(q.xform(A(R3, float) * s, p))
def chimney(b, p, seed, s=1.):
    """Glass chimney of an oil lamp."""
    o = [(.026, 0), (.027, .02), (.034, .06), (.036, .085), (.027, .122), (.021, .16), (.0215, .200)]; return lathe(b, [(r * s, z * s) for r, z in o] + [((r - .0016) * s, z * s) for r, z in o[::-1]], p, Z, 26, GLASS, seed)
def tin(b, p, r, H, seed, mat=GREEN, lid=BRASS, lab=True):
    """Round sheet tin with a press lid."""
    rnd(b, [(0, 0), (r, 0), (r + .001, .002), (r + .001, .005), (r, .007), (r, H - .020), (0, H - .020)], p, mat, seed, 30); rnd(b, [(0, -.004), (r - .001, -.004), (r + .0016, -.002), (r + .0016, .019), (r, .021), (r * .9, .021), (r * .88, .0195), (0, .0195)], A(p, float) + Z * (H - .020), lid, seed + 1, 30); band(b, r + .0002, H * .28, H * .62, .0006, seed + 2, p, mat=PAPER) if lab else None
def coil_flat(b, c, R, r, turns, seed, mat=ROPE, M=np.eye(3), layers=2):
    """Neat coil of rope without a loose tail; axis = third column of M."""
    q = PBuf(); [loop(q, (0, 0, (k - (turns - 1) / 2) * r * 1.86), R + j * r * 1.8, r, Z, mat, key_seed(seed, k, j), 30, 6) for k in range(turns) for j in range(layers)]; [wrap(q, ((R + r * .9 * (layers - 1)) * math.cos(a), (R + r * .9 * (layers - 1)) * math.sin(a), 0), (-math.sin(a), math.cos(a), 0), max(turns, layers) * r * .98, r * .55, 5, r * 1.15, key_seed(seed, a), mat) for a in (.6, 2.7, 4.8)]; return b.merge(q.xform(M, A(c, float)))
def broom(q, seed, L=1.25, W=.32, mat=OILED, br=STRAW):
    """Broom along +X, bristles at the far end."""
    s = lambda *k: key_seed(seed, *k); bar(q, (0, 0, 0), (L, 0, 0), .0135, s("h"), mat, 9, .004, .05); beam(q, (L, -W / 2, 0), (L, W / 2, 0), .045, .050, mat, s("k"), up=X, **UW); g = np.random.default_rng(seed)
    for i in range(int(W / .021)):
        for j in (-1, 0, 1): y = -W / 2 + .014 + .021 * i; p = A([L + .024, y, j * .013]); limb(q, [p, p + A([.055, g.normal(0, .004), j * .006 + g.normal(0, .003)]), p + A([.105, g.normal(0, .010) + y * .10, j * .013 + g.normal(0, .006)])], [.0085, .0098, .0105], br, s("b", i, j), seg=5)
def spade(q, seed, L=.92, kind="spade", mat=OILED, hmat=STEELW):
    """Spade or shovel along +X, blade at the far end, grip at the near end."""
    s = lambda *k: key_seed(seed, *k); bar(q, (.03, 0, 0), (L, 0, 0), .0155, s("h"), mat, 9, .003, .05); beam(q, (.018, -.055, 0), (.018, .055, 0), .032, .030, mat, s("g"), up=X, **UW); w = .100 if kind == "spade" else .125; l = .27; us = np.linspace(-1, 1, 9); vs = np.linspace(0, 1, 9)
    half = lambda v: w * ((.80 + .20 * v) if kind == "spade" else (.78 + .30 * math.sin(math.pi * min(1, v * .72)) if v < .7 else 1.05 * math.sqrt(max(.03, 1 - ((v - .7) / .305) ** 2)))); G = A([[(L - .02 + l * v, u * half(v), .012 + .018 * u * u * (1 if kind == "spade" else 1.7) - .010 * (1 - v)) for u in us] for v in vs]); sheet(q, G, LEAD, s("bl"), .0028); lathe(q, [(.0165, 0), (.0195, 0), (.0215, .16), (.0165, .16)], (L - .15, 0, 0), X, 16, LEAD, s("so"))
def oar(q, seed, L=1.5, mat=OILED):
    """Short oar or paddle along +X, blade at the far end."""
    s = lambda *k: key_seed(seed, *k); bar(q, (0, 0, 0), (L * .72, 0, 0), .0165, s("h"), mat, 10, .003, .04); P = [(L * .70, -.014), (L * .76, -.055), (L * .90, -.070), (L * .99, -.060), (L, -.030), (L, .030), (L * .99, .060), (L * .90, .070), (L * .76, .055), (L * .70, .014)]; slab(q, P, (A([0, 0, .009]), X3), .018, mat, s("b"), .005)
def boathook(q, seed, L=1.55, mat=OILED):
    """Boat hook along +X with a brass head."""
    s = lambda *k: key_seed(seed, *k); bar(q, (0, 0, 0), (L, 0, 0), .0145, s("h"), mat, 9, .003, .05); rnd(q, [(0, 0), (.0165, 0), (.0165, .070), (.010, .090), (.0085, .150), (.004, .170), (0, .172)], (L - .05, 0, 0), BRASS, s("t"), 18, axis=X); tube(q, path(0, [(L + .035, 0, 0), (L + .070, .012, 0), (L + .078, .040, 0), (L + .050, .062, 0), (L + .012, .058, 0)], 0, 16), np.linspace(.0085, .0035, 16), BRASS, 9, s("k"))
def bundle_label(b, p, seed, L=.052, d=(0, 0, -1), o=(0, -1, 0), mat=PAPER): return tag(b, p, seed, L, L * .56, d, o, mat)
def lid_board(b, W, D, seed, mat=PINE, n=3, t=.014, K=PK, batten=True):
    """Flat crate lid of n boards along X with two battens, lower face at z = 0, middle at the origin."""
    [beam(b, (-W / 2, -D / 2 + (i + .5) * D / n, t / 2), (W / 2, -D / 2 + (i + .5) * D / n, t / 2), D / n - .003, t, mat, key_seed(seed, i), up=Z, **K) for i in range(n)]
    if batten: [(beam(b, (x, -D / 2 + .015, t + .008), (x, D / 2 - .015, t + .008), .046, .016, mat, key_seed(seed, "b", x), up=Z, **K), nails(b, [(x, -D / 2 + (i + .5) * D / n, t + .0162) for i in range(n)], Z, .0042, key_seed(seed, "n", x))) for x in (-W / 2 + .09, W / 2 - .09)]
    return b
def sea_shell(b, c, R, seed, M=np.eye(3), mat=CREAM, turns=3.6, rise=1.5):
    """Spiral shell: a tube that grows along a rising spiral, tip up, mouth open at the bottom. R = radius of the last turn."""
    t = np.linspace(0, turns * 2 * np.pi, int(turns * 26)); k = np.exp(.30 * (t - t[-1]) / 1.55); q = PBuf(); r = R * .52 * k; m = R * .56 * k; z = R * rise * (1 - k) + R * .50; a = np.linspace(0, 2 * np.pi, 13); P = np.stack([m * np.cos(t), m * np.sin(t), z], 1); N = np.stack([np.cos(t), np.sin(t), 0 * t], 1)
    G = P[:, None] + r[:, None, None] * (N[:, None] * np.cos(a)[None, :, None] + Z[None, None] * np.sin(a)[None, :, None] * 1.12) * (1 + .035 * np.sin(7 * t))[:, None, None]; slab_grid(q, G[:, ::-1], R * .022, mat, seed, grime=.3); return b.merge(q.xform(M, A(c, float)))
