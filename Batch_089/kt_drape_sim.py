"""Drapes of the kitchen cloth, computed once with Blender's own cloth solver and stored as plain vertex grids in drapes.npz.

Run:  python kt_drape_sim.py [coat scarf net curtain ...]     (needs the bpy module; about a minute each)
generator.py only reads drapes.npz; run this again only to change a drape. All shapes are original."""
import bpy, sys, os, math, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); A = np.array
# measures shared with kt_table.chair(): back posts and rails, z heights
POST_X, REST = .188, lambda z: float(np.interp(z, [.0, .45, .90], [.235, .195, .290]))             # x of the posts; y of their middle line
RAILS = ((.800, .150, .026), (.600, .055, .020))                                               # middle height, height, thickness
def clear(): bpy.ops.wm.read_factory_settings(use_empty=True)
def obj(name, V, F): m = bpy.data.meshes.new(name); m.from_pydata([tuple(map(float, v)) for v in V], [], [tuple(map(int, f)) for f in F]); m.update(); o = bpy.data.objects.new(name, m); bpy.context.scene.collection.objects.link(o); return o
def solid(o, thick=.004, fric=12.): c = o.modifiers.new("c", "COLLISION"); s = o.collision; s.thickness_outer = thick; s.thickness_inner = .02; s.cloth_friction = fric; s.damping = .6; return o
def bar(p0, p1, w, h, up, n=6):
    """Box from p0 to p1, w across, h along up, cut into n lengths."""
    p0, p1, up = A(p0, float), A(p1, float), A(up, float); d = (p1 - p0) / np.linalg.norm(p1 - p0); s = np.cross(d, up); s /= np.linalg.norm(s); u = np.cross(s, d); V = [p0 + (p1 - p0) * k / n + s * a * w / 2 + u * c * h / 2 for k in range(n + 1) for a, c in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; F = [(4 * k + i, 4 * k + (i + 1) % 4, 4 * k + 4 + (i + 1) % 4, 4 * k + 4 + i) for k in range(n) for i in range(4)] + [(3, 2, 1, 0), (4 * n, 4 * n + 1, 4 * n + 2, 4 * n + 3)]; return V, F
def out_(o):
    import bmesh
    b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free(); return o
def chair_solids():
    for e in (-1, 1): z = np.linspace(.0, .90, 13); [solid(out_(obj("post", *bar((e * POST_X, REST(a), a), (e * POST_X, REST(c), c), .040, .036, (0, 1, 0), 1)))) for a, c in zip(z[:-1], z[1:])]
    for z, h, t in RAILS: x = np.linspace(-POST_X, POST_X, 9); bow = lambda x: .030 * (1 - (x / POST_X) ** 2); [solid(out_(obj("rail", *bar((a, REST(z) + bow(a), z), (c, REST(z) + bow(c), z), t, h, (0, .2, 1), 1)))) for a, c in zip(x[:-1], x[1:])]
    solid(out_(obj("seat", *bar((-.22, -.02, .435), (.22, -.02, .435), .44, .03, (0, 0, 1), 4))))
def grid_faces(n, m, ring=False): I = np.arange(n * m).reshape(n, m); J = np.vstack([I, I[:1]]) if ring else I; return np.stack([J[:-1, :-1], J[1:, :-1], J[1:, 1:], J[:-1, 1:]], -1).reshape(-1, 4)
def cloth(name, G, frames, mass=.25, bend=.6, tension=18., gap=.004, self_=True, pins=None, ring=False, quality=9, damp=6., grav=None, rest=None, extra=None, air=1.4):
    """Simulate the grid G[i, j]; returns the grid after the given frames. rest = grid with the relaxed lengths."""
    sc = bpy.context.scene; n, m = G.shape[:2]; o = obj(name, G.reshape(-1, 3), grid_faces(n, m, ring)); c = o.modifiers.new("cloth", "CLOTH"); s = c.settings; s.quality = quality; s.mass = mass; s.tension_stiffness = s.compression_stiffness = tension; s.shear_stiffness = tension * .35; s.bending_stiffness = bend; s.tension_damping = s.compression_damping = damp; s.shear_damping = damp; s.bending_damping = .8; s.air_damping = air
    k = c.collision_settings; k.collision_quality = 5; k.distance_min = gap; k.use_self_collision = self_; k.self_distance_min = gap * .9; k.self_friction = 8.
    if rest is not None:
        o.shape_key_add(name="Basis"); r = o.shape_key_add(name="rest"); r.value = 0.; r.data.foreach_set("co", A(rest, np.float32).ravel()); s.rest_shape_key = r
    if pins is not None: g = o.vertex_groups.new(name="pin"); [g.add([int(i)], float(w), "REPLACE") for i, w in pins]; s.vertex_group_mass = "pin"; s.pin_stiffness = 30.
    if grav is not None: sc.gravity = grav
    sc.frame_start, sc.frame_end = 1, frames; c.point_cache.frame_start, c.point_cache.frame_end = 1, frames; t = time.time()
    if extra: extra(o)
    for f in range(1, frames + 1): sc.frame_set(f)
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); V = np.empty(3 * n * m); e.data.vertices.foreach_get("co", V); print(name, "%d x %d, %d frames, %.0f s" % (n, m, frames, time.time() - t), "lowest %.3f" % V[2::3].min(), flush=True); return V.reshape(n, m, 3), o
BOW = lambda x: .030 * np.clip(1 - (x / POST_X) ** 2, 0, 1)
def over_rail(x0, x1, L1, L2, n, m, zt, flare=0., r=.032):
    """Cloth folded over the top of the chair back: L1 down the seat side, close to the leaning back, L2 free behind it."""
    s = np.linspace(-L1, L2, m); u = np.linspace(0, 1, n); G = np.zeros((n, m, 3)); a = math.pi * r / 2; yt = REST(.90)
    for j, t in enumerate(s):
        x = (x0 + x1) / 2 + (u - .5) * (x1 - x0) * (1 + flare * max(0, t) / L2); b = BOW(x)
        if abs(t) < a: y, z = yt + b + r * math.sin(t / r), zt + r * math.cos(t / r)
        elif t > 0: y, z = yt + b + r + .05 * (t - a), zt - (t - a) * .998
        else: z = zt - (-t - a) * .99; y = min(yt - r, REST(max(z, .46)) - r - .002) + b
        G[:, j] = np.stack([x, y + 0 * u, z + 0 * u], 1)
    return G
def freeze(G, ring=False): return solid(obj("frozen", G.reshape(-1, 3), grid_faces(*G.shape[:2], ring)), .006, 20.)
def on_grid(G, N, i, j, off=0.):
    """Point on the grid at real indices i, j, lifted by off along the normal."""
    n, m = G.shape[:2]; i, j = min(max(i, 0), n - 1.001), min(max(j, 0), m - 1.001); a, c = int(i), int(j); f, g = i - a, j - c; q = lambda H: (H[a, c] * (1 - f) + H[a + 1, c] * f) * (1 - g) + (H[a, c + 1] * (1 - f) + H[a + 1, c + 1] * f) * g; k = q(N); return q(G) + k / np.linalg.norm(k) * off
def norm_(G): n = np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1)); n = n / np.maximum(np.linalg.norm(n, axis=-1), 1e-9)[..., None]; return n if n[:, -8:, 1].mean() > 0 else -n
COATN = 39, 58, .30, .66                                                                     # grid and lengths of the coat, down the seat side and down the back
def coat(D):
    """Thick wool: heavy, stiff in bending, therefore few and broad folds. The sleeve is sewn to an arm hole on the body."""
    clear(); chair_solids(); n, m, L1, L2 = COATN; G = over_rail(-.095, .385, L1, L2, n, m, .897, .34); k = np.clip((.90 - G[..., 2]) / .15, 0, 1); G[..., 1] += (.024 + .020 * k) * (1 + np.sin(np.linspace(0, 1, n)[:, None] * 3.2 * 2 * np.pi + 1)) * k * np.where(np.linspace(-L1, L2, m)[None] > 0, 1, -1); u, sv = np.meshgrid(np.linspace(0, 1, n), np.linspace(-L1, L2, m), indexing="ij"); rest = np.stack([(u - .5) * (.50 + .10 * np.clip(sv / .06, 0, 1) + .16 * np.clip(sv / L2, 0, 1)), sv, 0 * u], -1); top = [(a * m + j, .85) for a in range(n) for j in range(m) if abs(sv[0, j]) < .022 and abs(G[a, j, 0]) < POST_X - .01]; V, o = cloth("coat", G, 75, .40, 2.2, 24., .007, damp=9., rest=rest, pins=top); D["coat"] = V; lay_front(D)
def lay_front(D):
    """The short side of the coat, over the seat: hung straight down from the top edge in broad folds (the simulation crumples it between the posts)."""
    V = D["coat"].copy(); n, m, L1, L2 = COATN; s = np.linspace(-L1, L2, m); j1 = int(np.argmin(np.abs(s + .012))); u = np.linspace(0, 1, n); T = V[:, j1].copy(); k9 = np.ones(7) / 7; T = np.stack([np.convolve(np.pad(T[:, a], 3, mode="edge"), k9, "valid") for a in range(3)], 1); face = REST(.88) + BOW(np.clip(T[:, 0], -POST_X, POST_X)) - .046
    for j in range(j1, -1, -1):
        d = s[j1] - s[j]; k = min(1., d / .10); k = k * k * (3 - 2 * k); f = .5 + .5 * np.sin(u * 3.4 * 2 * np.pi + 1.9 + .8 * math.sin(6 * d)); x = T[:, 0] + (u - .5) * .10 * d / L1; dr = .045 * (1 - math.exp(-d / .02)); y = T[:, 1] * (1 - k) + (face - .010 - .034 * f * k) * k; V[:, j] = np.stack([x, np.minimum(y, T[:, 1]), T[:, 2] - d + dr * .30 * (1 - k)], 1)
    for _ in range(2): W = V.copy(); W[:, j1 - 3:j1 + 4] = (V[:, j1 - 4:j1 + 3] + 2 * V[:, j1 - 3:j1 + 4] + V[:, j1 - 2:j1 + 5]) / 4; V = W
    P = V.reshape(-1, 3); over = (np.abs(P[:, 0]) < POST_X + .035) & (np.abs(P[:, 1] - REST(.90) - BOW(np.clip(P[:, 0], -POST_X, POST_X)) * .5) < .034) & (P[:, 2] > .86); P[over, 2] = np.maximum(P[over, 2], .918); D["coat"] = P.reshape(n, m, 3)
def outline(P, x0, x1, zs, side):
    """How far the cloth P reaches in y (side +1: away from the seat, -1: towards it) between x0 and x1 at the heights zs from top to bottom; what hangs over it falls straight down from the farthest place."""
    P = P.reshape(-1, 3); P = P[(P[:, 0] > x0) & (P[:, 0] < x1)]; q = []
    for z in zs: k = np.abs(P[:, 2] - z) < .03; q.append((P[k][:, 1] * side).max() if k.any() else -9.)
    q = np.maximum.accumulate(q); return np.convolve(np.pad(q, 4, mode="edge"), np.ones(9) / 9, "valid") * side
def sleeve(D):
    """Empty sleeve, sewn to an arm hole on the body: it hangs straight down beside the scarf, flattened, with slanting creases; a few steps of the simulation settle it."""
    clear(); chair_solids(); m, L1, L2 = COATN[1:]; V = D["coat"]; freeze(V); freeze(D["scarf"]); N = norm_(V); i0, j0 = 26., (L1 + .055) / (L1 + L2) * (m - 1); q = np.linspace(0, 2 * np.pi, 21)[:-1]; K = 34; L = .55; S = np.zeros((20, K, 3)); arm = A([on_grid(V, N, i0 + 6.2 * math.cos(a), j0 + 2.7 * math.sin(a), .006) for a in q]); c0 = arm.mean(0); nn = A([.05, .92, .15]); zs = c0[2] - .01 - L * np.linspace(0, 1, K); yo = outline(V, c0[0] - .09, c0[0] + .10, zs, 1)
    for t in range(K):
        f = t / (K - 1); w = .088 - .024 * f; h = .023 + .010 * math.exp(-((f - .45) / .12) ** 2); cr = 1 + .16 * np.sin(q * 2 + 21 * f + 1.3 * math.sin(9 * f)) + .10 * np.sin(q * 3 - 33 * f + 2); ring = np.stack([c0[0] + .012 + w * np.cos(q) * (1 + .05 * np.sin(q * 3 + 14 * f)) + .030 * math.sin(math.pi * f * .9) - .014 * f, 0 * q + yo[t] + h + .010 + h * np.sin(q) * cr, zs[t] + .012 * np.cos(q) * math.sin(5 * f)], 1); e = min(1., t / 6.); e = e * e * (3 - 2 * e); S[:, t] = arm * (1 - e) + ring * e + nn * .012 * math.sin(math.pi * e)
    D["sleeve"], _ = cloth("sleeve", S, 9, .5, 5., 26., .005, pins=[(a * K, 1.) for a in range(20)], ring=True, damp=12., air=10.)
def scarf(D):
    """Long wool scarf, gathered lengthwise to three folds; it lies over the coat close to the front edge and hangs straight down on both sides; a few steps of the simulation settle it."""
    clear(); chair_solids(); n, m, L1, L2 = 25, 74, .34, .60; x0, x1 = -.110, .050; C = D["coat"]; zt = C.reshape(-1, 3)[np.abs(C.reshape(-1, 3)[:, 0] + .03) < .08][:, 2].max(); zs = np.linspace(zt - .02, .20, 60); hi, lo = outline(C, x0 - .01, x1 + .01, zs, 1), outline(C, x0 - .01, x1 + .01, zs, -1); r = (hi[2] - lo[2]) / 2 + .010; yc = (hi[2] + lo[2]) / 2; a = math.pi * r / 2; s = np.linspace(-L1, L2, m); u = np.linspace(0, 1, n); G = np.zeros((n, m, 3))
    for j, t in enumerate(s):
        d = max(0., abs(t) - a); k = min(1., max(0., (abs(t) - a + .05) / .16)); k = k * k * (3 - 2 * k); sg = 1 if t > 0 else -1; q = max(-math.pi / 2, min(math.pi / 2, t / r)); z = zt - .012 + .046 * math.cos(q) - d; w = (x1 - x0) * (.94 + .06 * k - .10 * math.sin(math.pi * min(1, d / .5)) + .16 * max(0, d - .30)); fold = .5 + .5 * np.sin(u * 3.1 * 2 * np.pi + .6 + .9 * math.sin(4 * t)); sm = .5 + .5 * np.sin(u * 7.3 * 2 * np.pi + 5 * t); amp = .007 + .021 * k
        y = yc + r * math.sin(q); y = max(y, np.interp(-z, -zs, hi) + .009) if q >= math.pi / 2 else min(y, np.interp(-z, -zs, lo) - .009) if q <= -math.pi / 2 else y
        G[:, j] = np.stack([(x0 + x1) / 2 + .020 * d / L2 * sg + (u - .5) * w + .006 * np.sin(u * 3.1 * 4 * np.pi + 1) * k, y + sg * k * (amp * fold + .004 * sm), z + (1 - k) * (amp * fold + .003 * sm)], 1)
    freeze(C); top = [(a_ * m + j, 1.) for a_ in range(n) for j in range(m) if abs(s[j]) < .02]; D["scarf"], _ = cloth("scarf", G, 9, .34, 3.0, 18., .005, damp=12., pins=top, air=10.)
def net(D):
    """Net thrown on a table: a limp sheet, bunched up in the air, falls and settles."""
    clear(); solid(out_(obj("t", *bar((-.9, 0, -.02), (.9, 0, -.02), 1.6, .04, (0, 0, 1)))), .003, 80.); n, m = 60, 46; u, v = np.meshgrid(np.linspace(-.5, .5, n), np.linspace(-.5, .5, m), indexing="ij"); rest = np.stack([u * 1.16, v * .88, 0 * u], -1); r = np.hypot(u / .5, v / .5); sh = .56 + .16 * r; x, y = u * 1.16 * sh, v * .88 * sh; a = .55 * np.exp(-3 * r); x, y = x * np.cos(a) - y * np.sin(a), x * np.sin(a) + y * np.cos(a)
    z = .10 + .10 * np.exp(-3.2 * r ** 2) + .050 * np.sin(u * 27 + 2 * np.sin(v * 7)) * np.cos(v * 23 + 1.5 * np.sin(u * 7)) + .024 * np.sin(u * 13 - v * 41); G = np.stack([x, y, z], -1); V, o = cloth("net", G, 38, .12, .25, 10., .005, damp=5., quality=7); D["net"] = V
def curtain(D, frames=46):
    """Loosely woven curtain on ten rings, lifted by the wind that comes through the open door (it blows towards -Y and -X, into the room)."""
    clear(); n, m, W, WT, H = 73, 64, 1.42, .80, 2.02; u, v = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m), indexing="ij"); f = 9; amp = .026; rest = np.stack([u * W, 0 * u, -v * H], -1); G = np.stack([(u - .5) * WT, amp * np.cos(u * f * 2 * np.pi) + .010 * np.sin(u * 7), -v * H * .985 - .006 * (1 - np.cos(u * f * 2 * np.pi)) * (1 - v)], -1); sc = bpy.context.scene
    def wind(o):
        for k, (p, d, s_, nz) in enumerate((((.1, 1.2, -1.5), (-.14, -1., .06), 2900., 5.),)): e = bpy.data.objects.new("w%d" % k, None); sc.collection.objects.link(e); e.location = p; from mathutils import Vector; e.rotation_euler = Vector(d).to_track_quat("Z", "Y").to_euler(); bpy.context.view_layer.objects.active = e; e.select_set(True); bpy.ops.object.forcefield_toggle(); e.field.type = "WIND"; [(setattr(e.field, "strength", v), e.field.keyframe_insert("strength", frame=t)) for t, v in ((1, 0.), (20, 0.), (30, s_), (60, s_))]; e.field.noise = nz; e.field.flow = .4; e.field.seed = 7
    pins = [(int(round(k / f * (n - 1))) * m, 1.) for k in range(f + 1)]; V, o = cloth("curtain", G, frames, .16, .35, 12., .004, pins=pins, rest=rest, damp=4., quality=7, extra=wind); D["curtain"] = V
JOBS = dict(coat=coat, front=lay_front, scarf=scarf, sleeve=sleeve, net=net, curtain=curtain)
if __name__ == "__main__":
    P = os.path.join(HERE, "drapes.npz"); D = dict(np.load(P)) if os.path.exists(P) else {}
    for k in sys.argv[1:] or ("coat", "scarf", "sleeve", "net", "curtain"): JOBS[k](D); np.savez_compressed(P, **{a: np.asarray(v, np.float32) for a, v in D.items()})
    print({k: v.shape for k, v in D.items()}, "%.0f kB" % (os.path.getsize(P) / 1e3))
