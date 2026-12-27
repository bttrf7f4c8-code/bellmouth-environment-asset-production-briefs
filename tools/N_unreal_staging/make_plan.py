"""Tool N, part 1: write an import plan for one or more batches. Runs anywhere (plain Python 3, no Unreal, no Blender) and changes nothing.

    python tools/N_unreal_staging/make_plan.py Batch_063 Batch_066 --out plan.json [--root /Game/_Staging/Orra] [--only ORRA-1881,ORRA-1882] [--primaries]

The plan lists every texture, material instance and mesh with its source file, SHA-256, target path and import settings.
Textures and materials with the same name AND the same bytes are listed once, in the shared folder. The same name with other bytes is a conflict: it is reported and gets its own folder.
"""
import argparse, collections, csv, hashlib, json, os, re, sys

STAGING = "/Game/_Staging/"
TEX = {"BC": dict(srgb=True, compression="TC_DEFAULT"), "N": dict(srgb=False, compression="TC_NORMALMAP"), "ORM": dict(srgb=False, compression="TC_MASKS"), "H": dict(srgb=False, compression="TC_GRAYSCALE")}
PARENT = {"surface": "M_BM_Master", "foliage": "M_BM_Foliage_Master", "masked": "M_BM_Masked_Master", "glass": "M_BM_Glass_Master", "water": "M_BM_Water_Master", "emissive": "M_BM_Glow_Master"}


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""): h.update(c)
    return h.hexdigest()


def uname(name):
    """Unreal turns a hyphen in an asset name into an underscore; do it here so that plan and result agree."""
    return re.sub(r"[^A-Za-z0-9_]", "_", name)


def check_root(root):
    root = root.rstrip("/")
    if not (root + "/").startswith(STAGING) or ".." in root or "//" in root: raise SystemExit("STOP: the target must lie under %s (got %s)" % (STAGING, root))
    return root


def read_tints():
    """slot -> rows of shared/MATERIAL_TINTS.csv (the colours of tinted slots; older manifests do not hold them)."""
    t = {}; p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "shared", "MATERIAL_TINTS.csv")
    if os.path.isfile(p):
        for r in csv.DictReader(open(p, encoding="utf-8")): t.setdefault(r["slot"], []).append(r)
    return t


def tint_of(x, batch, table):
    if x.get("tint"): return x["tint"]
    q = table.get(x["name"], []); r = next((r for r in q if batch[-3:] in r["batches"].split()), None)
    return dict(textures_of=r["textures_of"], multiply_linear_rgb=[float(r[k]) for k in "rgb"], only_painted_area=r["only_painted_area"] == "yes") if r else None


def nanite(asset):
    """(on, preserve area, reason) from the manifest's own `lod` text."""
    t = asset.get("lod") or ""; low = t.lower(); on = low.startswith("nanite on") or low.startswith("see readme: nanite for the still mesh")
    return on, "preserve area" in low, t


def build(batches, root, only=(), primaries=False):
    root = check_root(root); table = read_tints(); P = dict(schema="orra-unreal-plan/1", target_root=root, batches=[], textures=[], materials=[], meshes=[], problems=[], warnings=[]); tex, mats, names = {}, {}, {}
    for folder in batches:
        folder = os.path.abspath(folder); m = json.load(open(os.path.join(folder, "manifest.json"), encoding="utf-8")); b = m["batch"]; used = set(); P["batches"].append(dict(batch=b, title=m.get("title"), folder=folder))
        for a in m["assets"]:
            if only and not any(a["name"] == o or a["asset_id"] == o for o in only): continue
            if primaries and a.get("role") != "primary": continue
            src = os.path.join(folder, a["files"]["fbx"]); n = uname(a["name"])
            if not os.path.isfile(src): P["problems"].append("%s: %s is missing" % (b, a["files"]["fbx"])); continue
            if a.get("status") != "validated": P["problems"].append("%s: status is '%s', not 'validated'" % (a["name"], a.get("status"))); continue
            if n in names: P["problems"].append("%s: the name exists in %s and %s" % (n, names[n], b)); continue
            names[n] = b; on, area, why = nanite(a); lo, hi = a["bounds_min_m"], a["bounds_max_m"]; used |= set(a["material_slots"])
            P["meshes"].append(dict(asset_id=a["asset_id"], batch=b, role=a.get("role"), kind=a.get("kind"), source=src, sha256=sha(src), target="%s/%s/Meshes/%s" % (root, b, n), slots=a["material_slots"], nanite=on, nanite_preserve_area=area, nanite_note=why, triangles=a["triangles"], hulls=a["collision"].get("hulls", 0),
                expect_min_cm=[round(lo[0] * 100, 2), round(-hi[1] * 100, 2), round(lo[2] * 100, 2)], expect_max_cm=[round(hi[0] * 100, 2), round(-lo[1] * 100, 2), round(hi[2] * 100, 2)]))
        for x in m["materials"]:
            if x["name"] not in used: continue
            T = {}
            for ch, rel in sorted(x.get("textures", {}).items()):
                src = os.path.join(folder, rel)
                if not os.path.isfile(src): P["problems"].append("%s: %s is missing" % (b, rel)); continue
                h = sha(src); n = uname(os.path.splitext(os.path.basename(rel))[0]); known = tex.setdefault(n, {})
                if h not in known:
                    if known: P["warnings"].append("texture %s has other bytes in %s than before: kept apart" % (n, b))
                    known[h] = "%s/%s/Textures/%s" % (root, b if known else "Shared", n); P["textures"].append(dict(source=src, sha256=h, target=known[h], channel=ch, **TEX.get(ch, TEX["ORM"])))
                T[ch] = known[h]
            tint = tint_of(x, b, table); base = os.path.basename(x.get("textures", {}).get("BC", ""))
            if base and not tint and base != "T_" + x["name"][2:] + "_BC.png": P["problems"].append("%s: tint of %s is unknown" % (b, x["name"]))
            key = (x["kind"], tuple(sorted(T.items())), json.dumps(tint), x.get("tile_size_m")); known = mats.setdefault(x["name"], {})
            if key not in known:
                if known: P["warnings"].append("material %s differs in %s: kept apart" % (x["name"], b))
                known[key] = "%s/%s/Materials/%s" % (root, b if known else "Shared", uname(x["name"].replace("M_BM_", "MI_BM_"))); P["materials"].append(dict(slot=x["name"], kind=x["kind"], parent=PARENT.get(x["kind"], "M_BM_Master"), target=known[key], textures=T, tint=tint, metallic_from_orm=base != "T_BM_PaintedTimber_BC.png", tile_size_m=x.get("tile_size_m")))
            for q in P["meshes"]:
                if q["batch"] == b and x["name"] in q["slots"]: q.setdefault("materials", {})[x["name"]] = known[key]
        cube = os.path.join(folder, "meshes", "ORRA_REF_Cube1m.fbx")
        if os.path.isfile(cube) and "reference_cube" not in P: P["reference_cube"] = dict(source=cube, sha256=sha(cube), target="%s/Shared/ORRA_REF_Cube1m" % root, expect_size_cm=[100.0, 100.0, 100.0])
    for q in P["meshes"]:
        lost = [s for s in q["slots"] if s not in q.get("materials", {})]
        if lost: P["problems"].append("%s: no material entry for %s" % (q["target"].rsplit("/", 1)[1], ", ".join(lost)))
    if "reference_cube" not in P: P["problems"].append("no meshes/ORRA_REF_Cube1m.fbx in the chosen batches: the scale check cannot run")
    T = [q["target"] for k in ("textures", "materials", "meshes") for q in P[k]]
    for t, c in collections.Counter(T).items():
        if c > 1: P["problems"].append("two entries for %s" % t)
    P["counts"] = {k: len(P[k]) for k in ("textures", "materials", "meshes", "problems", "warnings")}; return P


if __name__ == "__main__":
    A = argparse.ArgumentParser(description=__doc__.split("\n")[0]); A.add_argument("batches", nargs="+"); A.add_argument("--out", required=True); A.add_argument("--root", default=STAGING + "Orra"); A.add_argument("--only", default=""); A.add_argument("--primaries", action="store_true"); a = A.parse_args()
    P = build(a.batches, a.root, [x for x in a.only.split(",") if x], a.primaries); json.dump(P, open(a.out, "w", encoding="utf-8"), indent=1)
    print("%(meshes)d meshes, %(textures)d textures, %(materials)d material instances, %(warnings)d warnings, %(problems)d problems" % P["counts"]); [print("PROBLEM:", x) for x in P["problems"][:20]]; [print("note:", x) for x in P["warnings"][:10]]; sys.exit(1 if P["problems"] else 0)
