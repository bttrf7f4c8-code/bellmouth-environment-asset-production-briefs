"""The kitchen of the concept picture: ochre plaster walls, the wall with the wide opening between dark posts, dark floor boards, tall folding glass doors.

Rooms: z = 0 is the floor. The door wall has its outer face at y = 0 and the room at +Y; the folding doors and the balcony use the same line."""
from np_base import *
import orra_core as core
from orra_core import beam, tube, prism, box_hull, split_len, fbm, warp, worley, sstep, ramp, mix, col, finish
from sf_base import P_GREEN
from orra_props import slab_grid, lobox, nails
from orra_fittings import res, PANE
CAT = "Modular construction kit"
A = np.array
def tex_ochre(out, n=2048, size=3.0):
    """Old limewash over a hand-trowelled wall, 3 m: warm ochre in clouds, paler where hands and brooms have worn it, darker water marks, hair cracks."""
    lo, mid, fine = fbm(n, 3, 3, 6, 8901), fbm(n, 9, 9, 6, 8902, .55), fbm(n, 240, 240, 3, 8903); sw = warp(fbm(n, 6, 22, 5, 8904), mid * .06, lo * .06); sw2 = warp(fbm(n, 26, 9, 5, 8905), lo * .05, mid * .05)
    ck = 1 - np.abs(warp(fbm(n, 4, 5, 6, 8906, .56), mid * .03, lo * .04)); crack = sstep(.990, .999, ck) * sstep(.05, .40, lo); pin = worley(n, 230, 8907); pq = np.clip((pin[2] - .86) / .14, 0, 1); pits = sstep(.36 * pq, .10 * pq, pin[0]) * (pq > 0) * sstep(-.25, .30, mid)
    H = lo * 6 + mid * 2.6 + sw * 2.6 + sw2 * 1.6 + fine * .40 - crack * 1.8 - pits * .9; t = np.clip(.52 + .34 * lo + .26 * mid + .16 * sw + .10 * sw2, 0, 1)
    rgb = ramp(t, [(0, (.440, .355, .255)), (.35, (.545, .455, .335)), (.7, (.640, .550, .420)), (1, (.715, .635, .505))]); rgb *= (1 + fine * .05)[..., None]
    worn = sstep(.18, .55, fbm(n, 5, 5, 6, 8908, .6)); rgb = mix(rgb, col(.700, .645, .540), worn * .38); damp = warp(fbm(n, 4, 4, 5, 8909, .6), mid * .08, lo * .08); ring = sstep(.05, .0, np.abs(damp - .30)) * sstep(-.1, .3, mid); rgb = mix(rgb, col(.330, .250, .165), np.clip(ring * .30 + sstep(.30, .62, damp) * .16, 0, 1))
    rgb = mix(rgb, col(.235, .165, .100), np.clip(crack * .55 + pits * .20, 0, 1)); finish(out, "OchreLimewash", size, rgb, H, .86 + .06 * mid - .05 * worn, ao_k=.6, ao_px=(4, 14))
OCHRE = register_material("M_BM_OchreLimewash", 3., tex_ochre); PLAST = "M_BM_LimePlaster"
DARKT = tint_instance(TIMBER, "KitchenDark", (.33, .235, .180)); FLOORT = tint_instance(TIMBER, "FloorDark", (.42, .285, .215)); P_DOOR = tint_instance("M_BM_PaintedTimber", "DoorSeaGreen", (.075, .150, .130), True)
for m, o in ((DARKT, TIMBER), (FLOORT, TIMBER), (P_DOOR, P_GREEN)): core.TILE_M.setdefault(m, TILE_M[o])
T_ = dict(step=(.14, .05, .05), r=.010, amp=.0030, chips=.010, grime=.60); J_ = dict(step=(.16, .05, .05), r=.004, amp=.0009, chips=.005, grime=.45)
H_, TW = 2.95, .22
# ------------------------------------------------------------------ walls
def skin(b, x0, x1, z0, z1, y0, y1, seed, mat=OCHRE, uv0=0.):
    """Plastered slab between y0 and y1 with a slightly wavy face; the waves die out at the edges, so that neighbours meet."""
    nx, nz = max(2, int(round((x1 - x0) / .11)) + 1), max(2, int(round((z1 - z0) / .11)) + 1); X_, Z_ = np.meshgrid(np.linspace(x0, x1, nx), np.linspace(z0, z1, nz), indexing="ij"); P = np.stack([X_, 0 * X_, Z_], -1)
    e = np.clip(np.minimum(np.minimum(X_ - x0, x1 - X_), np.minimum(Z_ - z0 + .10, z1 - Z_ + .10)) / .25, 0, 1); w = (noise3(P.reshape(-1, 3) * 1.7, seed % 977).reshape(X_.shape) * .0045 + noise3(P.reshape(-1, 3) * 4.6, seed % 971).reshape(X_.shape) * .0016) * e
    q = PBuf(); slab_grid(q, np.stack([X_, (y0 + y1) / 2 + w, Z_], -1), y1 - y0, mat, seed, grime=.25); U = q.U[-1]; U -= U.reshape(-1, 2).min(0); U += A([uv0, 0.]); return b.merge(q)
def soot(b, floor=.55, top=.25, H=H_):
    """Hands, brooms and smoke: darker at the skirting and under the ceiling."""
    b.paint(lambda V, C: np.c_[C[:, :2], np.clip(C[:, 2] + floor * np.exp(-np.maximum(V[:, 2], 0) / .16) + top * np.exp(-np.maximum(H - V[:, 2], 0) / .22), 0, 1), C[:, 3]]); return b
def wall(W):
    def f(seed):
        b = PBuf(); K = lambda *k: key_seed(seed, *k); skin(b, 0, W, 0, H_, -TW / 2, TW / 2, K("w")); soot(b)
        for s in (-1, 1): beam(b, (0, s * (TW / 2 + .009), .068), (W, s * (TW / 2 + .009), .068), .018, .136, DARKT, K("sk", s), up=Z, **J_); beam(b, (0, s * (TW / 2 + .012), .144), (W, s * (TW / 2 + .012), .144), .024, .016, DARKT, K("sl", s), up=Z, **J_)
        return res(b, [box_hull(0, W, -TW / 2, TW / 2, 0, H_)], module=(W, 0, 0), tiles=("x",), pivot="grid point, middle of the wall's thickness, floor level", view=dict(az=-110, eye=1.5, fill=1.10, lens=40), close=dict(at=(W * .5, -.11, .35), dist=1.3, az=-112, pitch=10), notes=f"Room wall of old ochre limewash with a dark skirting board on both sides, {W:g} m long, 0.22 m thick, 2.95 m high; same grid and height as ORRA-0225_InnerWall_200. No posts and no braces.")
    return f
OX0, OX1, OZ, WT = 1.08, 2.92, 2.45, .30                                                        # opening of the door wall, thickness
def door_wall(seed):
    """Outer face y = 0, room at +Y. Dark posts and a heavy lintel on carved brackets on the room side, dark panelling on one side of the opening."""
    b = PBuf(); K = lambda *k: key_seed(seed, *k); m = .15
    for i, (x0, x1, z0, z1) in enumerate(((0, OX0, 0, H_), (OX1, 4., 0, H_), (OX0, OX1, OZ, H_))): skin(b, x0, x1, z0, z1, m, WT, K("i", i), OCHRE); skin(b, x0, x1, z0, z1, 0, m, K("o", i), PLAST)
    soot(b)
    for i, x in enumerate((OX0 - .085, OX1 + .085)): beam(b, (x, WT + .020, 0), (x, WT + .020, OZ + .002), .180, .170, DARKT, K("p", i), up=Y, **T_)
    zl = OZ + .115; beam(b, (OX0 - .42, WT + .030, zl), (OX1 + .42, WT + .030, zl), .200, .225, DARKT, K("l"), up=Z, **T_); beam(b, (OX0 - .46, WT + .045, zl + .132), (OX1 + .46, WT + .045, zl + .132), .210, .038, DARKT, K("lc"), up=Z, **J_)
    for i, x in enumerate((OX0 - .085, OX1 + .085)):                                              # brackets under the lintel: a block with a rounded nose on each side of the post
        for s in (-1, 1):
            if (s > 0) == (i == 0): continue
            p = [(0, 0), (.20, 0), (.20, -.055), (.175, -.075), (.150, -.080), (.120, -.110), (.075, -.150), (.040, -.165), (0, -.165)]; q = A([(s * u, w) for u, w in p]); q = q if core.poly_area(q) > 0 else q[::-1]; prism(b, q, (A([x + s * .086, WT + .100, OZ + .001]), np.stack([X, Z, -Y], 1)), .130, DARKT, K("b", i, s), grime=.6)
    x0, x1 = OX1 + .172, 4. - .112; ys = WT + .012; zt = 2.44                                    # panelling beside the opening (left as seen from the room)
    n = 4; w = (x1 - x0 - .15) / n
    for j, (za, zb) in enumerate(((.16, 1.02), (1.14, zt - .08))): [beam(b, (x0 + .075 + w * (k + .5), ys, za - .012), (x0 + .075 + w * (k + .5), ys, zb + .012), .018, w - .003, DARKT, K("pb", j, k), up=X, **J_) for k in range(n)]
    for i, x in enumerate((x0 + .036, x1 - .036)): beam(b, (x, ys + .012, 0), (x, ys + .012, zt), .044, .072, DARKT, K("ps", i), up=X, **J_)
    for i, (z, h) in enumerate(((.08, .16), (1.08, .12), (zt - .04, .08))): beam(b, (x0 + .073, ys + .010, z), (x1 - .073, ys + .010, z), .040, h, DARKT, K("pr", i), up=Z, **J_)
    beam(b, (x0 - .004, ys + .024, zt + .020), (x1 + .001, ys + .024, zt + .020), .080, .040, DARKT, K("pc"), up=Z, **J_)
    beam(b, (.112, WT + .009, .068), (OX0 - .171, WT + .009, .068), .018, .136, DARKT, K("sk"), up=Z, **J_); beam(b, (.112, WT + .012, .144), (OX0 - .171, WT + .012, .144), .024, .016, DARKT, K("sl"), up=Z, **J_)
    for i, x in enumerate((OX0 - .08, OX1 + .08)): block(b, (.16, .20, OZ - .002), (x, .086, OZ / 2), mat=LIME, seed=K("j", i), r=.012, step=(.08, .08, .12), amp=.003, chips=.008, moss=.05, grime=.45, skip="-z")
    block(b, (OX1 - OX0 + .52, .20, .24), ((OX0 + OX1) / 2, .086, OZ + .12), mat=LIME, seed=K("jl"), r=.012, step=(.12, .08, .08), amp=.003, chips=.008, moss=.05, grime=.45)
    return res(b, [box_hull(0, OX0, 0, WT, 0, H_), box_hull(OX1, 4., 0, WT, 0, H_), box_hull(OX0, OX1, 0, WT, OZ, H_), box_hull(OX0 - .17, OX0, WT, WT + .11, 0, OZ), box_hull(OX1, OX1 + .17, WT, WT + .11, 0, OZ), box_hull(OX0 - .46, OX1 + .46, WT, WT + .15, OZ, OZ + .27), box_hull(x0, x1, WT, WT + .05, 0, zt + .04)], module=(4., 0, 0), pivot="outer wall face on the grid line, left end as seen from outside, floor level; the room is at +Y (Unreal: -Y)", connections=[("door", ((OX0 + OX1) / 2, 0, 0), (0, -1, 0)), ("balcony", ((OX0 + OX1) / 2, 0, 0), (0, -1, 0))], view=dict(az=68, eye=1.5, fill=.86, lens=36), close=dict(at=(OX1 + .1, WT, 2.45), dist=1.6, az=60, pitch=-4), notes="Kitchen wall, 4 m long, with an opening of 1.84 x 2.60 m between dark posts under a heavy lintel on brackets; dark panelling beside it on the room side, ochre limewash above; plain lime plaster and stone jambs outside. For ORRA-0543_FoldingDoor_Frame and four ORRA-0543_FoldingDoor_GlazedLeaf.")
def floor(seed):
    """2 x 2 m of dark boards along Y on joists, walking surface z = 0."""
    b = PBuf(); K = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); xs = np.r_[0, np.cumsum(split_len(2., .135, .195, g))]; xs[-1] = 2.; N_ = []
    for i, (a, c) in enumerate(zip(xs[:-1], xs[1:])):
        cut = [0., 2.] if i % 3 != 1 else [0., g.choice([.5, 1., 1.5]), 2.]
        for j, (p, q) in enumerate(zip(cut[:-1], cut[1:])): beam(b, ((a + c) / 2, p + .001 * (j > 0), -.014 - g.uniform(0, .0012)), ((a + c) / 2, q - .001 * (q < 2.), -.014 - g.uniform(0, .0012)), .028, c - a - .003, FLOORT, K("b", i, j), up=X, step=(.16, .03, .03), r=.003, amp=.0009, chips=.004, grime=.45)
        for y in (.0, .5, 1., 1.5, 2.): N_ += [((a + c) / 2 + e * (c - a) * .30, min(max(y, .03), 1.97) + (.02 if y in cut[1:-1] else 0), .0004) for e in (-1, 1)]
    [beam(b, (x - .003 * (x == 2.), .002, -.0165), (x - .003 * (x == 2.), 1.998, -.0165), .022, .006, FLOORT, K("tg", x), up=Z, step=(1., .1, .1), r=.001, amp=0., grime=.9) for x in xs[1:]]          # tongues: nobody looks through the joints
    nails(b, N_, (0, 0, 1), .0042, seed, IRON); [beam(b, (.002, y, -.108), (1.998, y, -.108), .075, .156, DARKT, K("j", y), up=Z, **T_) for y in (.040, .5, 1., 1.5, 1.960)]
    return res(b, [box_hull(0, 2, 0, 2, -.186, 0)], module=(2., 2., 0), tiles=("x", "y"), pivot="corner of the panel, walking surface", view=dict(az=-125, eye=1.65, fill=.86, lens=40, ground_z=-.19), close=dict(at=(1., .6, 0), dist=1.1, az=-110, pitch=32), notes="Floor panel, 2 x 2 m, dark worn boards along Y on joists; walking surface at z = 0, 0.19 m deep like ORRA-0221_FloorPanel_2m. Seen from below it serves as the ceiling of the room under it: put it at z = 2.95 + 0.19 m.")
# ------------------------------------------------------------------ folding doors
SILL, FT = .100, .045; LW, LH, LT = (OX1 - OX0 - 2 * FT - .010) / 4 - .002, OZ - SILL - FT - .022, .044                  # threshold, frame thickness; one leaf
def dframe(seed):
    """Frame in the opening: two posts, head, oak threshold that rises to the level of the balcony."""
    b = PBuf(); K = lambda *k: key_seed(seed, *k); W = (OX1 - OX0) / 2; y0, y1 = .100, .215; ym = (y0 + y1) / 2
    for s in (-1, 1): beam(b, (s * (W - FT / 2), ym, SILL), (s * (W - FT / 2), ym, OZ), y1 - y0, FT, P_DOOR, K("p", s), up=X, **J_); beam(b, (s * (W - FT - .007), y0 + .012, SILL), (s * (W - FT - .007), y0 + .012, OZ - FT), .024, .014, P_DOOR, K("st", s), up=X, **J_)
    beam(b, (-W + FT, ym, OZ - FT / 2), (W - FT, ym, OZ - FT / 2), y1 - y0, FT, P_DOOR, K("h"), up=Z, **J_); beam(b, (-W + FT + .014, y0 + .012, OZ - FT - .007), (W - FT - .014, y0 + .012, OZ - FT - .007), .024, .014, P_DOOR, K("hs"), up=Z, **J_)
    beam(b, (-W - .0, WT / 2 + .010, SILL / 2), (W + .0, WT / 2 + .010, SILL / 2), WT + .020, SILL, DARKT, K("sill"), up=Z, **dict(T_, r=.014)); beam(b, (-W + .02, WT + .036, .034), (W - .02, WT + .036, .034), .034, .066, DARKT, K("nose"), up=Z, **T_)
    return res(b, [box_hull(-W, W, 0, WT + .05, 0, SILL), box_hull(-W, -W + FT, y0, y1, SILL, OZ), box_hull(W - FT, W, y0, y1, SILL, OZ), box_hull(-W, W, y0, y1, OZ - FT, OZ)], pivot="middle of the opening on the outer wall face, floor level; the room is at +Y (Unreal: -Y)", connections=[("leaf left", (-W + FT + .004, y1 + LT / 2 + .002, SILL + .008), (0, 1, 0)), ("leaf right", (W - FT - .004, y1 + LT / 2 + .002, SILL + .008), (0, 1, 0))], view=dict(az=68, eye=1.45, fill=.84, lens=42), close=dict(at=(W - .1, .15, .2), dist=1.1, az=60, pitch=12), notes="Frame for the opening of ORRA-0228_KitchenDoorWall_DarkPosts4m, sea-green paint worn at the edges, with a dark oak threshold 0.10 m high: the balcony lies 0.10 m above the room. Four leaves hang in pairs on the connection points.")
def leaf(seed):
    """One leaf, both faces alike: glass in ten panes above, a raised panel below."""
    b = PBuf(); K = lambda *k: key_seed(seed, *k); s = .062; zr = .74
    for i, x in enumerate((s / 2, LW - s / 2)): beam(b, (x, 0, 0), (x, 0, LH), LT, s, P_DOOR, K("st", i), up=X, **J_)
    for i, (z, h) in enumerate(((.085, .170), (zr, .110), (LH - .040, .080))): beam(b, (s, 0, z), (LW - s, 0, z), LT, h, P_DOOR, K("r", i), up=Z, **J_)
    za, zb = .170, zr - .055; prism(b, [(s - .008, za - .008), (LW - s + .008, za - .008), (LW - s + .008, zb + .008), (s - .008, zb + .008)], (A([0, -.008, 0]), np.stack([X, Z, -Y], 1)), .016, P_DOOR, K("pn"), uvang=np.pi / 2, grime=.4)
    q = .040; [beam(b, (LW / 2, e * .0100, za + q), (LW / 2, e * .0100, zb - q), .008, LW - 2 * s - 2 * q, P_DOOR, K("pr", e), up=X, **dict(J_, r=.003)) for e in (-1, 1)]
    z0, z1 = zr + .055, LH - .080; prism(b, [(s - .006, z0 - .006), (LW - s + .006, z0 - .006), (LW - s + .006, z1 + .006), (s - .006, z1 + .006)], (A([0, -.0025, 0]), np.stack([X, Z, -Y], 1)), .005, PANE, K("g"))
    beam(b, (LW / 2, 0, z0), (LW / 2, 0, z1), .032, .022, P_DOOR, K("m"), up=X, **J_); [beam(b, (s, 0, z0 + (z1 - z0) * k / 5), (LW - s, 0, z0 + (z1 - z0) * k / 5), .030, .022, P_DOOR, K("h", k), up=Z, **J_) for k in range(1, 5)]
    for z in (.20, LH * .5, LH - .20): tube(b, [(-.004, -LT / 2, z - .045), (-.004, -LT / 2, z + .045)], .0075, BRASS, 10, K("hi", z)); tube(b, [(LW + .001, LT / 2, z - .045), (LW + .001, LT / 2, z + .045)], .0075, BRASS, 10, K("hj", z))
    for e in (-1, 1): lobox(b, (.030, .003, .150), (LW - s / 2, e * (LT / 2 + .0013), .98), np.eye(3), BRASS, K("pl", e), .0002, .5); lathe(b, [(0, 0), (.0100, 0), (.0080, .022), (.0085, .034), (0, .036)], (LW - s / 2, e * LT / 2, 1.01), (0, e, 0), 12, BRASS, K("sp", e), closed=False); tube(b, [(LW - s / 2, e * (LT / 2 + .030), 1.01), (LW - s / 2 - .030, e * (LT / 2 + .034), 1.012), (LW - s / 2 - .095, e * (LT / 2 + .030), 1.006)], A([.0075, .0068, .0062]), BRASS, 10, K("lv", e))
    return res(b, [box_hull(0, LW, -LT / 2, LT / 2, 0, LH)], pivot="hinge edge at the foot of the leaf, middle of its thickness; the leaf runs along +X", connections=[("next leaf", (LW + .002, 0, 0), (1, 0, 0))], view=dict(az=-62, eye=1.35, fill=.62, lens=45), close=dict(at=(LW * .6, 0, 1.05), dist=1.0, az=-62, pitch=6), notes=f"Leaf of the folding doors, {LW:.3f} x {LH:.2f} m, glass in ten panes over a panel, brass lever and hinges, worn sea-green paint. Both faces are alike: one mesh serves left and right. Two leaves hinged together close one half of the opening.")
ROWS = [(225, "KitchenWall_OchreLimewash2m", wall(2.)), (225, "KitchenWall_OchreLimewash1m", wall(1.)), (228, "KitchenDoorWall_DarkPosts4m", door_wall), (221, "KitchenFloor_DarkBoards2m", floor), (543, "FoldingDoor_Frame", dframe), (543, "FoldingDoor_GlazedLeaf", leaf)]
