"""Tool E, part 1: index of every material that the batches share, and checks of its textures.

    python tools/E_material_library/material_library.py                 all batches, result in tools/E_material_library/library/
    python tools/E_material_library/material_library.py --fresh         measure every texture again (otherwise only new or changed files)
    python tools/E_material_library/material_library.py --root X --out Y

Reads manifests, pictures and, for sheets that do not repeat, the UV coordinates in the FBX files. It changes nothing outside --out. Needs numpy and Pillow, no Blender, no Unreal.
"""
import argparse, collections, csv, glob, hashlib, json, os, re, struct, sys, zlib
import numpy as np
from PIL import Image

SCHEMA, CLASSES = "orra-material-library/1", ("stone", "plaster", "brick", "tile", "wood", "metal", "cloth", "soil", "wet ground", "plant", "other")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))

# ---- class of a material: first rule that fits the name wins; `kind` of the manifest comes before the name ------------------------------------------------
RULES = [
    ("other", "decal", r"^Decal|^FoamEdge|^FoamLace|^FoamWrack"), ("other", "animal", r"^Skin|^FishSkins|^FoodSkins|^Eyes|Shell$|^InsectHusk|^Horn|^Anemone|^DragonflyWing"),
    ("other", "painted picture", r"^Painted(Coast|Old|Panorama|RelicWare|Screen|Small)$|^MapSheet|^PrintedCharts|^StudyGlobe|^SignField|^SignPaint|^DistantRidge|^WovenView|^SkyMosaic"),
    ("other", "water", r"^FallingWater"), ("other", "paper", r"Paper"), ("other", "food, wax and ice", r"^Bread|^Cheese|^Flour|^GrainHeap|^CandleWax|^CrushedIce"), ("other", "leather", r"^Leather"), ("other", "glass", r"Mirror"), ("other", "mineral samples", r"^MineralAtlas"),
    ("wet ground", "", r"^Wet(Clay|Sand|Silt)|^Silt|^Mud|^JointCalm|^RiverSediment|^PuddleFilm|^ShingleTideWet"),
    ("metal", "", r"Copper|Iron|Brass|Steel|Lead|Terne|^StovePolish|^HarborPaintRed"),
    ("tile", "", r"ClayRoof|ClayBarrel|ClayPlain|Glazed|Ceramic|^RoofSlate|^Terracotta|^SchoolSlate|^SlateLessons"), ("brick", "", r"Brick"), ("plaster", "", r"Plaster"),
    ("cloth", "rope", r"^Rope|^Hawser|^RushCord"), ("cloth", "", r"Linen|Cloth|Canvas|Sail|Wool|Rug|Quilt|Jute|Awning|CivicFlag"),
    ("plant", "", r"^Bark|^Moss|^Foliage|^GardenLeaf|^Reed|Weed|^Straw|^WillowRod|^GrassSoil"),
    ("wood", "", r"Timber|Plank|Oak|Pine|Boards?|^Paint|WharfDeck|Weatherboard"),
    ("stone", "", r"Limestone|Basalt|Cobble|Flagstone|Stone|Rock|Cliff|Masonry|Pav|Path|^Sett|^FreshBreak|Tufa"), ("soil", "", r"Soil|Earth|Gravel|Shingle|Pebble|^FarmLane|^JointGrit|^TrackBallast|^SandDry|^SaltCrust|^ClayCrust"),
]
KIND_CLASS = {"water": ("other", "water"), "glass": ("other", "glass"), "emissive": ("other", "light")}
WET = r"Wet|Rain|Soaked|Seepage|Damp|Pooled|Slime|WaterFilm|PuddleFilm|SiltDark"                              # wet by name: low roughness is wanted
BARE_METAL = r"Copper|Brass|Steel|Terne|Lead|Iron|StovePolish"
SINGLE_SHEET = {"M_BM_ReedBlade": "README of Batch_003: single ribbons", "M_BM_DragonflyWing": "README of Batches 055 and 068: single, partly clear sheets"}     # two-sided slots that no manifest key names


def classify(name, kind="surface"):
    if kind in KIND_CLASS: return KIND_CLASS[kind]
    n = name.replace("M_BM_", "", 1)
    for c, sub, r in RULES:
        if re.search(r, n): return c, sub
    return "other", "not sorted"


def shader_class(c, name):
    """Row of SHADER_INPUTS.md that fits (wood, metal and tile have two)."""
    if c == "wood": return "wood, painted" if re.search(r"Paint|Weatherboard", name) else "wood, bare"
    if c == "metal": return "metal, painted" if re.search(r"Paint|Repainted|HullPlates|Bulkhead", name) else "metal, bare"
    if c == "tile": return "tile, glazed" if re.search(r"Glazed|Ceramic", name) else "tile"
    return c if c != "other" else ""


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""): h.update(c)
    return h.hexdigest()


# ---- 1. index -----------------------------------------------------------------------------------------------------------------------------------------------
def read_batches(root):
    """slot name -> everything the manifests say about it; textures by file name; users of every slot."""
    M, users, tints, warn = {}, collections.defaultdict(list), collections.defaultdict(list), []
    p = os.path.join(root, "shared", "MATERIAL_TINTS.csv")
    if os.path.isfile(p):
        with open(p, encoding="utf-8") as f:
            for r in csv.DictReader(f): tints[r["slot"]].append(r)
    for mf in sorted(glob.glob(os.path.join(root, "Batch_*", "manifest.json"))):
        with open(mf, encoding="utf-8") as f: man = json.load(f)
        d = os.path.dirname(mf); b = os.path.basename(d)
        for a in man.get("assets", []):
            for s in dict.fromkeys(a.get("material_slots", [])): users[s].append((b, a["name"], a["files"]["fbx"], a.get("category", "")))
        for x in man.get("materials", []):
            e = M.setdefault(x["name"], dict(name=x["name"], kinds=set(), tiles={}, px=set(), tex=collections.defaultdict(list), maps=collections.defaultdict(list), notes=set(), heights=set(), batches=[], two=False, tint=[]))
            e["kinds"].add(x.get("kind", "surface")); e["px"].add(x.get("texture_px") or 0); e["batches"].append(b); e["notes"].add(x.get("notes", ""))
            if x.get("tile_size_m"): e["tiles"].setdefault(float(x["tile_size_m"]), []).append(b)
            if x.get("height_range_mm") is not None: e["heights"].add(x["height_range_mm"])
            if x["name"] in man.get("two_sided", []): e["two"] = "manifest of " + b
            for key, src in (("tex", x.get("textures") or {}), ("maps", x.get("shader_maps") or {})):
                for ch, rel in src.items(): e[key][ch].append((b, rel))
            t = x.get("tint") or next((dict(textures_of=r["textures_of"], multiply_linear_rgb=[float(r[k]) for k in "rgb"], only_painted_area=r["only_painted_area"] == "yes") for r in tints.get(x["name"], []) if b[-3:] in r["batches"].split()), None)
            if t: e["tint"].append((b, t))
    return M, users, warn


def index(root):
    M, users, warn = read_batches(root); H = {}; rows = []
    def digest(b, rel):
        p = os.path.join(root, b, rel)
        if p not in H: H[p] = sha(p) if os.path.isfile(p) else None
        return H[p]
    for n in sorted(M):
        e = M[n]; kind = sorted(e["kinds"])[0]; c, sub = classify(n, kind); files = {}
        if len(e["kinds"]) > 1: warn.append("%s: different kinds in different batches: %s" % (n, ", ".join(sorted(e["kinds"]))))
        for group in ("tex", "maps"):
            for ch, L in e[group].items():
                D = collections.Counter(digest(b, r) for b, r in L); b, r = L[0]
                if None in D: warn.append("%s: file missing for %s" % (n, ch)); continue
                if len(D) > 1: warn.append("%s: %s has %d different contents in different batches" % (n, ch, len(D)))
                with Image.open(os.path.join(root, b, r)) as im: size, mode = im.size, im.mode
                files[ch] = dict(file=b + "/" + r, sha256=digest(b, r), copies=len(L), px=list(size), mode=mode)
        tile = min(e["tiles"], key=lambda t: (-len(e["tiles"][t]), t)) if e["tiles"] else None
        if len(e["tiles"]) > 1: warn.append("%s: tile sizes %s m" % (n, ", ".join("%g (%s)" % (t, " ".join(x[-3:] for x in b[:3]) + (" ..." if len(b) > 3 else "")) for t, b in sorted(e["tiles"].items()))))
        main = files.get("BC") or files.get("N"); own = "T_" + n[2:] + "_BC.png"; T = {json.dumps(t, sort_keys=True): (b, t) for b, t in reversed(e["tint"])}; tint = e["tint"][0][1] if e["tint"] else None
        if len(T) > 1: warn.append("%s: %d different tints" % (n, len(T)))
        base = os.path.basename(files["BC"]["file"]) if "BC" in files else None
        if base and base != own and not tint: warn.append("%s: uses %s but no tint is known" % (n, base))
        paint = bool(base and base.startswith("T_BM_PaintedTimber_")); U = users.get(n, []); alpha = bool(main and main["mode"] in ("RGBA", "LA"))
        notile = any("does not tile" in t for t in e["notes"]); two = e["two"] or ("kind foliage, UNREAL_IMPORT.md 4b" if kind == "foliage" else SINGLE_SHEET.get("_".join(n.split("_")[:3]), False))
        rows.append({"name": n, "class": c, "sub_class": sub, "shader_class": shader_class(c, n), "kind": kind, "texture_set": base[:-7] if base else None, "textures": files, "tint": tint, "tile_size_m": tile, "px_per_m": round(main["px"][0] / tile, 1) if main and tile else None,
            "resolution": main["px"] if main else None, "resolution_in_manifest": sorted(e["px"]), "height_range_mm": sorted(e["heights"])[0] if e["heights"] else None,
            "channels": channels(files, paint), "blend": "translucent" if kind in ("glass", "water") else "masked" if alpha else "opaque", "two_sided": two or False, "metallic_from_orm": bool("ORM" in files and not paint), "one_sheet": notile,
            "assets": len({a[1] for a in U}), "batches": [b[-3:] for b in e["batches"]], "source": e["batches"][0]})
    return rows, warn, users


def channels(files, paint):
    d = {}
    if "BC" in files: d["BC"] = "RGB base colour, sRGB on" + ("; A opacity" if files["BC"]["mode"] == "RGBA" else "")
    if "N" in files: d["N"] = "RGB normal, DirectX green, sRGB off"
    if "ORM" in files: d["ORM"] = "R occlusion, G roughness, B %s, sRGB off" % ("paint mask (metallic is 0)" if paint else "metallic")
    if "H" in files: d["H"] = "height, black = lowest, sRGB off"
    for k in files:
        if k not in d: d[k] = "single mask, sRGB off (see notes of the source batch)"
    return d


# ---- 2. measurements ---------------------------------------------------------------------------------------------------------------------------------------
def load(path):
    with Image.open(path) as im: a = np.asarray(im if im.mode in ("RGB", "RGBA", "L") else im.convert("RGB"), np.uint8)
    return a[..., None] if a.ndim == 2 else a


def to_linear(v):
    v = np.asarray(v, np.float32) / 255.; return np.where(v <= .04045, v / 12.92, ((v + .055) / 1.055) ** 2.4)


def to_srgb(v): v = np.clip(np.asarray(v, float), 0, None); return np.where(v <= .0031308, v * 12.92, 1.055 * np.power(v, 1 / 2.4) - .055) * 255.


def seam(a):
    """How strongly the pixels on both sides of the wrap differ, against the strongest difference anywhere inside the picture. 1 = as strong as the hardest line inside. Returned for whole edges and for the worst of 16 pieces.
    left_right looks at the left and the right edge, top_bottom at the upper and the lower one."""
    a = a[..., :3].astype(np.int16); out = {}
    for ax, name in ((1, "left_right"), (0, "top_bottom")):
        x = a if ax == 1 else a.transpose(1, 0, 2); d = np.abs(np.diff(x, axis=1)).mean(2).astype(np.float32); w = np.abs(x[:, 0] - x[:, -1]).mean(1).astype(np.float32); k = len(w) // 16 or 1
        p = lambda q: q[:len(q) // k * k].reshape(-1, k, *q.shape[1:]).mean(1)
        full, worst = d.mean(0), p(d); e = p(w); t = np.sort(full)
        out[name] = dict(edge=round(float(w.mean()), 2), typical=round(float(np.median(full)), 2), strongest=round(float(t[-1]), 2), ratio=round(float(w.mean() / max(t[-1], .5)), 3), piece_ratio=round(float((e / np.maximum(worst.max(), 1.)).max()), 3))
    return out


def green_direction(n):
    """'directx', 'opengl' or 'undecided': only with the right sign of green can the slopes belong to one height field (both mixed second differences agree)."""
    z = np.maximum(n[..., 2], .15); p, q = -n[..., 0] / z, -n[..., 1] / z; a, b = np.roll(p, -1, 0) - np.roll(p, 1, 0), np.roll(q, -1, 1) - np.roll(q, 1, 1)
    minus, plus = float(((a - b) ** 2).mean()), float(((a + b) ** 2).mean()); r = minus / max(plus, 1e-12); return ("directx" if r < .8 else "opengl" if r > 1.25 else "undecided"), round(r, 3)


def measure_N(a):
    n = a[..., :3].astype(np.float32) / 127.5 - 1; L = np.sqrt((n ** 2).sum(2)); m = n.reshape(-1, 3).mean(0); g, r = green_direction(n)
    return dict(length_mean=round(float(L.mean()), 4), length_p1=round(float(np.percentile(L[::3, ::3], 1)), 4), length_p99=round(float(np.percentile(L[::3, ::3], 99)), 4), blue_min=round(float(n[..., 2].min()), 3), blue_not_positive=round(float((n[..., 2] <= 0).mean()), 6),
        tilt_mean=[round(float(m[0]), 4), round(float(m[1]), 4)], slope_mean_deg=round(float(np.degrees(np.arccos(np.clip(n[..., 2] / np.maximum(L, 1e-6), -1, 1))).mean()), 2), green=g, green_ratio=r, seam=seam(a))


def measure_ORM(a):
    o, r, m = a[..., 0], a[..., 1], a[..., 2]; h = np.bincount(m.ravel(), minlength=256) / m.size; f = lambda x: round(float(x), 4); p = np.percentile(r[::3, ::3], (1, 50, 99)) / 255
    return dict(ao=[f(o.min() / 255), f(o.mean() / 255)], rough=[f(p[0]), f(p[1]), f(p[2])], rough_mean=f(r.mean() / 255), rough_clipped=f(((r <= 2) | (r >= 255)).mean()), rough_at_floor=f((r <= 11).mean()), metal_mean=f(m.mean() / 255), metal_low=f(h[:26].sum()), metal_high=f(h[230:].sum()), metal_between=f(h[26:230].sum()), seam=seam(a))


def measure_BC(a, orm=None, nrm=None):
    keep = a[..., 3] > 127 if a.shape[2] == 4 else np.ones(a.shape[:2], bool); lin = to_linear(np.arange(256))[a[..., :3]]; L = lin @ np.array((.2126, .7152, .0722), np.float32); S = to_srgb(L); f = lambda x: round(float(x), 4)
    metal = orm[..., 2] >= 128 if orm is not None and orm.shape[:2] == L.shape else np.zeros_like(keep); die = keep & ~metal; out = dict(mean_linear=[f(x) for x in lin[keep].mean(0)], mean_srgb=f(to_srgb(L[keep].mean())), p99_linear=[f(np.percentile(lin[..., c][keep][::7], 99)) for c in range(3)], opaque=f(keep.mean()), metal_pixels=f((metal & keep).mean()))
    if die.any(): x = S[die]; out.update(too_dark=f((x < 30).mean()), too_bright=f((x > 240).mean()), dielectric_mean_srgb=f(to_srgb(L[die].mean())))
    if (metal & keep).any(): out["metal_mean_srgb"] = f(to_srgb(L[metal & keep].mean())); out["metal_mean_linear"] = [f(x) for x in lin[metal & keep].mean(0)]
    if nrm is not None and nrm.shape[:2] == L.shape:                               # light painted into the colour: brightness follows the direction of the slope
        n = nrm[..., :2].astype(np.float32) / 127.5 - 1; w = keep; x, y = n[..., 0][w], n[..., 1][w]; l = L[w] / max(float(L[w].mean()), 1e-4) - 1; x = x - x.mean(); y = y - y.mean(); l = l - l.mean()
        A = np.array(((float((x * x).mean()), float((x * y).mean())), (float((x * y).mean()), float((y * y).mean())))) + np.eye(2) * 1e-7; b = np.array((float((x * l).mean()), float((y * l).mean()))); k = np.linalg.solve(A, b)
        out["light"] = dict(r=f(np.sqrt(max(float(k @ b), 0) / max(float((l * l).mean()), 1e-9))), direction_deg=round(float(np.degrees(np.arctan2(-k[1], k[0]))), 0), strength=f(np.hypot(*k)))
    out["seam"] = seam(a); return out


def measure_H(a): h = a[..., 0]; return dict(low=int(h.min()), high=int(h.max()), seam=seam(a))


def height_agrees(nrm, h):
    """Correlation of the normal map with the slopes of the height map, for right (columns) and down (rows). Both positive = green points as in DirectX."""
    k = nrm.shape[0] // h.shape[0]; n = nrm[..., :2].astype(np.float32); n = n[:h.shape[0] * k, :h.shape[1] * k].reshape(h.shape[0], k, h.shape[1], k, 2).mean((1, 3)) if k > 1 else n; H = h[..., 0].astype(np.float32); out = []
    for ax, c in ((1, 0), (0, 1)):
        s = -(np.roll(H, -1, ax) - np.roll(H, 1, ax)); a, b = s - s.mean(), n[..., c] - n[..., c].mean(); out.append(round(float((a * b).mean() / max(np.sqrt((a * a).mean() * (b * b).mean()), 1e-9)), 3))
    return out


def measure(root, files):
    A = {k: load(os.path.join(root, v["file"])) for k, v in files.items()}; out = {}
    if "N" in A: out["N"] = measure_N(A["N"])
    if "ORM" in A: out["ORM"] = measure_ORM(A["ORM"])
    if "BC" in A: out["BC"] = measure_BC(A["BC"], A.get("ORM"), A.get("N"))
    if "H" in A: out["H"] = measure_H(A["H"])
    if "N" in A and "H" in A and A["N"].shape[0] % A["H"].shape[0] == 0: out["H"]["slopes_agree"] = height_agrees(A["N"], A["H"])
    for k in A:
        if k not in out: out[k] = dict(seam=seam(A[k]))
    return out


# ---- UV range of one material in an FBX file (binary FBX 7.x, own reader, geometry only) ---------------------------------------------------------------------
def fbx_nodes(d, p, end, big):
    s, n = (24, 25) if big else (12, 13)
    while p < end - n:
        e, cnt, plen = struct.unpack_from("<QQQ" if big else "<III", d, p)
        if not e: return
        nl = d[p + s]; name = d[p + n:p + n + nl].decode("latin1"); q = p + n + nl; props, k = [], q
        for _ in range(cnt):
            t = chr(d[k]); k += 1
            if t in "YCIFDL": f = {"Y": "<h", "C": "<b", "I": "<i", "F": "<f", "D": "<d", "L": "<q"}[t]; props.append(struct.unpack_from(f, d, k)[0]); k += struct.calcsize(f)
            elif t in "SR": m, = struct.unpack_from("<I", d, k); props.append(d[k + 4:k + 4 + m]); k += 4 + m
            else: m, enc, cl = struct.unpack_from("<III", d, k); props.append((t, m, enc, k + 12, cl)); k += 12 + cl
        yield name, props, q + plen, e; p = e


def fbx_array(d, v): t, m, enc, k, cl = v; raw = d[k:k + cl]; return np.frombuffer(zlib.decompress(raw) if enc else raw, {"d": "<f8", "f": "<f4", "i": "<i4", "l": "<i8", "b": "i1"}[t], m)


def uv_ranges(path):
    """material name -> (u min, u max, v min, v max) over all visible meshes of the file."""
    with open(path, "rb") as f: d = f.read()
    if d[:18] != b"Kaydara FBX Binary": return {}
    big = struct.unpack_from("<I", d, 23)[0] >= 7500; G, mats, models, con = {}, {}, {}, []
    for name, _, a, e in fbx_nodes(d, 27, len(d), big):
        if name == "Objects":
            for n2, p2, a2, e2 in fbx_nodes(d, a, e, big):
                if n2 == "Material": mats[p2[0]] = p2[1].split(b"\0")[0].decode("latin1")
                elif n2 == "Model": models[p2[0]] = p2[1].split(b"\0")[0].decode("latin1")
                elif n2 == "Geometry":
                    g = {}
                    for n3, p3, a3, e3 in fbx_nodes(d, a2, e2, big):
                        if n3 == "PolygonVertexIndex": g["poly"] = fbx_array(d, p3[0])
                        elif n3 == "LayerElementUV" and "uv" not in g:
                            for n4, p4, *_ in fbx_nodes(d, a3, e3, big):
                                if n4 in ("UV", "UVIndex"): g[n4 if n4 == "UVIndex" else "uv"] = fbx_array(d, p4[0])
                        elif n3 == "LayerElementMaterial":
                            for n4, p4, *_ in fbx_nodes(d, a3, e3, big):
                                if n4 == "Materials": g["mat"] = fbx_array(d, p4[0])
                    G[p2[0]] = g
        elif name == "Connections":
            for n2, p2, *_ in fbx_nodes(d, a, e, big):
                if p2[0] == b"OO": con.append((p2[1], p2[2]))
    out = {}
    for mid, mn in models.items():
        if mn.startswith("UCX_"): continue
        slot = [mats[a] for a, b in con if b == mid and a in mats]; g = next((G[a] for a, b in con if b == mid and a in G), None)
        if not g or "uv" not in g or not slot: continue
        uv = g["uv"].reshape(-1, 2); uv = uv[g["UVIndex"]] if "UVIndex" in g else uv; last = g["poly"] < 0; face = np.r_[0, np.cumsum(last)[:-1]]; m = g.get("mat", np.zeros(1, int)); m = m[face] if len(m) > 1 else np.full(len(face), m[0])
        for i in np.unique(m):
            if i >= len(slot): continue
            w = uv[m == i]; r = (*np.percentile(w[:, 0], (0, 100)), *np.percentile(w[:, 1], (0, 100))); o = out.get(slot[i]); r = r if o is None else (min(o[0], r[0]), max(o[1], r[1]), min(o[2], r[2]), max(o[3], r[3])); out[slot[i]] = tuple(float(x) for x in r)
    return out


# ---- 3. verdicts -------------------------------------------------------------------------------------------------------------------------------------------
USED_ONCE = ("EDGE",)                                                                                             # maps that lie once over a whole piece (harbour edge mask, 8 m): their edges need not match
LIMITS = dict(seam=1.15, seam_piece=1.35, overrun=.10, ao_mean=.55, length=(.97, 1.03), tilt=.03, rough_floor=.05, rough_clip=.02, metal_between=.20, metal_on_plain=.02, dark=.10, bright=.02, light_r=.20, density=(400., 4200.), mean_srgb=(30., 235.), bare_metal_srgb=130.)


def verdicts(r, m, tiles=None):
    """[(check, level, text)]: level 'ok', 'look' (a person should look at it) or 'wrong'."""
    V = []; add = lambda c, l, t: V.append((c, l, t)); c = r["class"]; L = LIMITS; n = r["name"][5:]; paint = not r["metallic_from_orm"]
    if not m: return [("textures", "ok", "no textures: built in Unreal")] if not r["textures"] else [("textures", "wrong", "could not be read")]
    # seams
    bad = [(ch, ax, s["ratio"], s["piece_ratio"]) for ch, x in m.items() if ch not in USED_ONCE for ax, s in x["seam"].items() if s["ratio"] > L["seam"] or s["piece_ratio"] > L["seam_piece"]]
    if not bad: add("seam", "ok", "all four edges")
    else:
        t = "; ".join("%s %s %.2f (worst piece %.2f)" % (ch, ax.replace("_", "-"), a, b) for ch, ax, a, b in bad); use = [(ax, tiles[ax]) for ax in dict.fromkeys("U" if q[1] == "left_right" else "V" for q in bad)] if tiles else []; far = max((o[1] for _, o in use), default=1.)
        if far <= .004: add("seam", "ok", "edges do not match, and none of %d meshes runs over them" % tiles["meshes"])
        else: add("seam", "wrong" if far > L["overrun"] else "look", t + "".join("; %d of %d meshes run over the edge in %s, %s by %.2f of the sheet" % (o[0], tiles["meshes"], ax, o[2], o[1]) for ax, o in use if o[0]))
    if "N" in m:
        x = m["N"]; ok = L["length"][0] <= x["length_mean"] <= L["length"][1] and x["length_p1"] > .9 and x["length_p99"] < 1.1; add("normal length", "ok" if ok else "wrong", "mean %.3f" % x["length_mean"]); add("normal blue", "ok" if x["blue_not_positive"] == 0 else "wrong", "lowest %.2f" % x["blue_min"])
        t = max(abs(v) for v in x["tilt_mean"]); add("normal tilt", "ok" if t <= L["tilt"] else "look", "mean x %.3f, y %.3f" % tuple(x["tilt_mean"])); s = m.get("H", {}).get("slopes_agree"); g = x["green"]
        if s: g = "directx" if s[1] > .1 else "opengl" if s[1] < -.1 else g
        add("normal green", "wrong" if g == "opengl" else "ok", g + (" (height map agrees: %.2f, %.2f)" % tuple(s) if s else " (sign test %.2f)" % x["green_ratio"])); add("normal strength", "look" if x["slope_mean_deg"] < .4 else "ok", "mean slope %.1f degrees" % x["slope_mean_deg"])
    if "ORM" in m:
        x = m["ORM"]; wet = bool(re.search(WET, n)); lo = x["rough_at_floor"]; add("roughness", "look" if x["rough_clipped"] > L["rough_clip"] or (lo > L["rough_floor"] and not wet and c != "tile") else "ok", "1%%/50%%/99%% = %.2f/%.2f/%.2f, clipped %.1f%%, at the floor of 0.04 %.1f%%" % (*x["rough"], x["rough_clipped"] * 100, lo * 100))
        add("occlusion", "wrong" if x["ao"][1] < .2 else "look" if x["ao"][1] < L["ao_mean"] else "ok", "mean %.2f, darkest %.2f" % (x["ao"][1], x["ao"][0]))
        if paint: add("metallic", "ok", "blue is the paint mask, metallic is 0")
        elif c == "metal" or r["kind"] == "surface" and x["metal_mean"] > .3: add("metallic", "look" if x["metal_between"] > L["metal_between"] else "ok", "bare %.0f%%, covered %.0f%%, between %.0f%%" % (x["metal_high"] * 100, x["metal_low"] * 100, x["metal_between"] * 100))
        else: add("metallic", "ok" if x["metal_low"] > 1 - L["metal_on_plain"] else "look", "mean %.3f" % x["metal_mean"])
    if "BC" in m:
        x = m["BC"]; lin = np.array(x["mean_linear"]); t = r["tint"]
        if t: k = np.array(t["multiply_linear_rgb"]); w = m["ORM"]["metal_mean"] if t["only_painted_area"] and "ORM" in m else 1.; lin = lin * (1 + (k - 1) * w); top = float((np.array(x["p99_linear"]) * k).max()); add("tint", "look" if top > 1. else "ok", "brightest 1%% reaches %.2f linear" % top)
        S = float(to_srgb(float(lin @ np.array((.2126, .7152, .0722)))))
        if "too_dark" in x and not (c == "metal" and x["metal_pixels"] > .5):
            f = x["too_dark"] > L["dark"] or x["too_bright"] > L["bright"] or not L["mean_srgb"][0] <= S <= L["mean_srgb"][1]; add("albedo", "look" if f else "ok", "mean sRGB %.0f, below 30: %.1f%%, above 240: %.1f%%" % (S, x["too_dark"] * 100, x["too_bright"] * 100))
        if x.get("metal_mean_srgb") and x["metal_pixels"] > .05 and not paint and re.search(BARE_METAL, n): add("metal colour", "look" if x["metal_mean_srgb"] < L["bare_metal_srgb"] else "ok", "metallic pixels: mean sRGB %.0f" % x["metal_mean_srgb"])
        if "light" in x: q = x["light"]; add("baked light", "look" if q["r"] > L["light_r"] else "ok", "brightness follows the slope with r = %.2f, from %d degrees" % (q["r"], q["direction_deg"]))
    if "H" in m: add("height", "ok" if m["H"]["high"] - m["H"]["low"] > 200 else "look", "uses %d to %d" % (m["H"]["low"], m["H"]["high"]))
    if r["px_per_m"] and not r["one_sheet"] and r["blend"] == "opaque" and not (r["fits"] and r["px_per_m"] > L["density"][1]): add("texel density", "ok" if L["density"][0] <= r["px_per_m"] <= L["density"][1] else "look", "%g px/m" % r["px_per_m"])
    if r["resolution"] and r["resolution_in_manifest"] != [r["resolution"][0]]: add("resolution", "look", "file %d px, manifest %s" % (r["resolution"][0], r["resolution_in_manifest"]))
    return V


def tiling_use(root, row, users, cache):
    """How the meshes use the sheet: number of meshes, and per axis (U, V) how many leave the picture, by how much at most (1 = one whole repeat) and which one."""
    U = users.get(row["name"], []); out = [[0, 0., ""], [0, 0., ""]]; n = 0
    for b, a, rel, _ in U:
        p = os.path.join(root, b, rel); k = b + "/" + rel
        if k not in cache: cache[k] = uv_ranges(p) if os.path.isfile(p) else {}
        r = cache[k].get(row["name"])
        if not r: continue                                                           # file missing or without this slot: says nothing about the use
        n += 1
        for o, lo, hi in zip(out, r[::2], r[1::2]):
            c = np.floor((lo + hi) / 2); x = max(c - lo, hi - c - 1)
            if x > .004: o[0] += 1
            if x > o[1]: o[1], o[2] = float(x), a
    return dict(meshes=n, unread=len(U) - n, U=out[0], V=out[1]) if n else None


# ---- 4. output -------------------------------------------------------------------------------------------------------------------------------------------
def run(root, out, fresh=False, log=print):
    rows, warn, users = index(root); store = os.path.join(out, "measurements.json"); old = {}; os.makedirs(out, exist_ok=True)
    if os.path.isfile(store) and not fresh:
        with open(store, encoding="utf-8") as f: old = json.load(f)
    M, results, cache, same = {}, [], {}, collections.defaultdict(list)
    for i, r in enumerate(rows):
        key = "+".join(v["sha256"][:16] for _, v in sorted(r["textures"].items()))
        if key and key not in M:
            M[key] = old.get(key) or measure(root, r["textures"])
            if log and key not in old: log("%d/%d %s" % (i + 1, len(rows), r["name"]))
        m = M.get(key)
        if "BC" in r["textures"]: same[r["textures"]["BC"]["sha256"]].append(r)
        bad = m and any(s["ratio"] > LIMITS["seam"] or s["piece_ratio"] > LIMITS["seam_piece"] for x in m.values() for s in x["seam"].values()); odd = r["px_per_m"] and not LIMITS["density"][0] <= r["px_per_m"] <= LIMITS["density"][1]; tiles = tiling_use(root, r, users, cache) if bad or odd or r["one_sheet"] else None
        r["fits"] = bool(tiles and max(tiles["U"][1], tiles["V"][1]) < LIMITS["overrun"]); r["one_sheet"] = bool(r["one_sheet"] or r["fits"] and bad)
        results.append(dict(name=r["name"], **{"class": r["class"]}, checks=[dict(check=c, level=l, text=t) for c, l, t in verdicts(r, m, tiles)]))
    ref = {v["file"].split("/", 1)[0] + "/" + os.path.basename(v["file"]) for r in rows for v in r["textures"].values()}; names = {os.path.basename(x) for x in ref}; loose = collections.defaultdict(list)
    for p in sorted(glob.glob(os.path.join(root, "Batch_*", "textures", "*.png"))):
        if os.path.basename(p) not in names: loose[os.path.basename(p)].append(os.path.basename(os.path.dirname(os.path.dirname(p)))[-3:])
    warn += ["%s lies in textures/ of %s, but no manifest names it" % (n, " ".join(b)) for n, b in loose.items()]
    for L in same.values():
        names = {r["texture_set"] for r in L}
        if len(names) > 1: warn.append("same picture under different names: " + ", ".join(sorted(names)))
    write(out, "measurements.json", M, 0); write(out, "materials.json", dict(schema=SCHEMA, classes=list(CLASSES), count=len(rows), texture_sets=len({r["texture_set"] for r in rows if r["texture_set"]}), textures=len({v["sha256"] for r in rows for v in r["textures"].values()}), materials=rows)); write(out, "checks.json", dict(schema=SCHEMA, limits=LIMITS, notes=warn, results=results))
    table(out, rows); report(out, rows, results, warn); return rows, results, warn


def write(out, name, data, indent=1):
    with open(os.path.join(out, name), "w", encoding="utf-8", newline="\n") as f:
        if indent: json.dump(data, f, indent=1, ensure_ascii=False)
        else: f.write("{\n" + ",\n".join(json.dumps(k) + ": " + json.dumps(v, separators=(",", ":")) for k, v in data.items()) + "\n}\n")


def table(out, rows):
    with open(os.path.join(out, "materials.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow("name class sub_class shader_class kind import_from texture_set tint_linear_rgb tint_only_paint tile_m px px_per_m maps blend two_sided metallic_from_orm repeats height_mm assets batches source".split())
        for r in rows:
            T, t = r["textures"], r["tint"]; w.writerow([r["name"], r["class"], r["sub_class"], r["shader_class"].replace(",", ""), r["kind"], os.path.dirname(T["BC"]["file"]) if "BC" in T else os.path.dirname(next(iter(T.values()))["file"]) if T else "", r["texture_set"] or "", " ".join("%g" % v for v in t["multiply_linear_rgb"]) if t else "", ("yes" if t["only_painted_area"] else "no") if t else "",
                r["tile_size_m"], "x".join(map(str, r["resolution"])) if r["resolution"] else "", r["px_per_m"], " ".join(T), r["blend"], "yes" if r["two_sided"] else "no", "yes" if r["metallic_from_orm"] else "no", "no" if r["one_sheet"] else "yes", r["height_range_mm"], r["assets"], len(r["batches"]), r["source"]])
    S = ["# Materials of the batches, one line each", "", "Written by `material_library.py` from the manifests and the picture files. **Import** = the one folder to take the texture set from; every other batch holds the same bytes. All columns: `materials.csv`; everything: `materials.json`.", ""]
    for c in CLASSES:
        L = [r for r in rows if r["class"] == c]; n = len({r["texture_set"] for r in L if r["texture_set"]}); S += ["## %s: %d materials, %d texture sets" % (c.capitalize(), len(L), n), "", "| Material | Texture set | Import | Tile | Pixels | px/m | Maps | Notes | Meshes |", "|---|---|---|---|---|---|---|---|---|"]
        for r in L:
            T, t = r["textures"], r["tint"]; note = [r["sub_class"]] * bool(r["sub_class"]) + (["tint %s%s" % (" / ".join("%g" % v for v in t["multiply_linear_rgb"]), " on paint only" if t["only_painted_area"] else "")] if t else []) + ["metal"] * bool(r["metallic_from_orm"] and c == "metal") + ["blue = paint mask"] * bool(T.get("ORM") and not r["metallic_from_orm"]) + [r["blend"]] * (r["blend"] != "opaque") + ["two-sided"] * bool(r["two_sided"]) + ["one sheet, do not repeat"] * r["one_sheet"] + ["height %s mm" % r["height_range_mm"]] * bool(r["height_range_mm"])
            S.append("| %s | %s | %s | %s | %s | %s | %s | %s | %d |" % (r["name"][5:], r["texture_set"] or "none", (next(iter(T.values()))["file"].split("/")[0][-3:] if T else ""), "%g m" % r["tile_size_m"] if r["tile_size_m"] and T else "", "x".join(map(str, r["resolution"])) if r["resolution"] and r["resolution"][0] != r["resolution"][1] else r["resolution"][0] if r["resolution"] else "", "%g" % r["px_per_m"] if r["px_per_m"] else "", " ".join(T), ", ".join(note), r["assets"]))
        S.append("")
    with open(os.path.join(out, "materials.md"), "w", encoding="utf-8", newline="\n") as f: f.write("\n".join(S))


def report(out, rows, results, warn):
    N = collections.Counter((c["check"], c["level"]) for r in results for c in r["checks"]); names = list(dict.fromkeys(c["check"] for r in results for c in r["checks"])); S = ["# Checks of the shared materials", "", "%d materials, %d different texture sets. **ok** = inside the limits, **look** = outside, may be wanted, **wrong** = would be visible or break a rule. Limits: `checks.json`. What each check does: `README.md`." % (len(rows), len({r["texture_set"] for r in rows if r["texture_set"]})), "", "| Check | ok | look | wrong |", "|---|---|---|---|"]
    S += ["| %s | %d | %d | %d |" % (n, N[n, "ok"], N[n, "look"], N[n, "wrong"]) for n in names] + [""]
    for lv, head in (("wrong", "Wrong"), ("look", "To look at")):
        S += ["## " + head, ""]
        for n in names:
            L = [(r["name"][5:], c["text"]) for r in results for c in r["checks"] if c["check"] == n and c["level"] == lv]
            if L: S += ["**%s** (%d)" % (n, len(L)), ""] + ["* %s: %s" % x for x in L] + [""]
        if not any(k[1] == lv and v for k, v in N.items()): S += ["None.", ""]
    S += ["## Notes on the manifests", ""] + (["* " + w for w in warn] or ["None."]) + [""]
    with open(os.path.join(out, "checks.md"), "w", encoding="utf-8", newline="\n") as f: f.write("\n".join(S))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0]); p.add_argument("--root", default=ROOT); p.add_argument("--out", default=os.path.join(HERE, "library")); p.add_argument("--fresh", action="store_true"); a = p.parse_args(argv)
    if not glob.glob(os.path.join(a.root, "Batch_*", "manifest.json")): raise SystemExit("No Batch_*/manifest.json under " + a.root)
    rows, results, warn = run(a.root, a.out, a.fresh); L = collections.Counter(c["level"] for r in results for c in r["checks"]); print("%d materials, %d ok, %d to look at, %d wrong, %d notes" % (len(rows), L["ok"], L["look"], L["wrong"], len(warn)))


if __name__ == "__main__": main()
