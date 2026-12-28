#!/usr/bin/env python3
"""Post-validation step for one batch folder (stdlib only).

    python tools/finalize_batch.py Batch_001 [Batch_002 ...]
Reads <batch>/validation/validation_report.json (Tool M) and
  * sets an asset to "validated" only if the report covers it, has no FAIL, and the FBX on disk still has the hash that was checked
    (otherwise "failed" or "generated"); warnings are copied into the manifest entry,
  * corrects the LOD advice of meshes with a glass or water slot,
  * rewrites status.csv, * writes README.md = README_head.md + generated tables + README_tail.md (when the batch keeps those parts),
  * updates PROGRESS.json in the staging root with the catalog IDs that are really done.
Never touches meshes, textures or sources.
"""
import csv, hashlib, json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()

def lod_text(e, kind):
    """Nanite cannot draw a mesh with a see-through slot (UNREAL_IMPORT.md, 4c): say so in the LOD advice."""
    if not e["lod"].startswith("Nanite on") or "4c" in e["lod"]: return e["lod"]
    k = {n for n in e["material_slots"] if kind.get(n) in ("glass", "water")}
    if k & {"M_BM_LampGlass", "M_BM_HarborGlass"}: return "Nanite off, 2 automatic LODs: the lamp glass is see-through (UNREAL_IMPORT.md, 4c)"
    if k: return "Nanite on with the opaque glass or water material of UNREAL_IMPORT.md, 4c; for a see-through one: Nanite off, 2 automatic LODs"
    return e["lod"]

def add_tints(b, m):
    """Write the colour of tinted slots (shared/MATERIAL_TINTS.csv) and the meaning of the blue channel into the manifest. Stops if a tint is not in the table."""
    t = {}; no = os.path.basename(os.path.abspath(b))[-3:]
    for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shared", "MATERIAL_TINTS.csv"), encoding="utf-8")):
        if r["slot"] not in t or no in r["batches"].split(): t[r["slot"]] = r
    for x in m["materials"]:
        bc = os.path.basename(x.get("textures", {}).get("BC", "")); r = t.get(x["name"])
        if r and bc == "T_" + r["textures_of"][2:] + "_BC.png": x["tint"] = dict(textures_of=r["textures_of"], multiply_linear_rgb=[float(r[k]) for k in "rgb"], only_painted_area=r["only_painted_area"] == "yes")
        elif bc and bc != "T_" + x["name"][2:] + "_BC.png": raise SystemExit("STOP: %s uses %s, but its colour is not in shared/MATERIAL_TINTS.csv" % (x["name"], bc))
        if bc == "T_BM_PaintedTimber_BC.png" and "paint mask" not in x["notes"]: x["notes"] = x["notes"].replace("ORM = AO/Roughness/Metallic", "ORM = AO/Roughness/paint mask, NOT metallic: set Metallic 0")

def tint_text(x):
    t = x.get("tint"); return "" if not t else "%s, %s" % (" x ".join("%g" % v for v in t["multiply_linear_rgb"]), "painted area only (ORM blue)" if t["only_painted_area"] else "everywhere")

def finalize(b):
    P = lambda *a: os.path.join(b, *a); m = json.load(open(P("manifest.json"), encoding="utf-8")); r = json.load(open(P("validation", "validation_report.json"), encoding="utf-8")); R = {x["name"]: x for x in r["assets"]}; counts = {}; kind = {x["name"]: x.get("kind") for x in m["materials"]}
    add_tints(b, m)
    for e in m["assets"]:
        e["lod"] = lod_text(e, kind)
        x = R.get(e["name"]); f = P(e["files"]["fbx"]); warn = [f'{c["check"]}: {c["reason"]}' for c in (x or {}).get("checks", []) if c["level"] == "WARN"]; fail = [f'{c["check"]}: {c["reason"]}' for c in (x or {}).get("checks", []) if c["level"] == "FAIL"]
        if not x or not os.path.exists(f) or sha(f) != x.get("sha256"): e["status"] = "generated"
        else: e["status"] = "failed" if fail else "validated"
        e["validation"] = dict(tool="M_fbx_validator " + r.get("version", ""), result=(x or {}).get("result", "NOT RUN"), warnings=warn, failures=fail); counts[e["status"]] = counts.get(e["status"], 0) + 1
    json.dump(m, open(P("manifest.json"), "w", encoding="utf-8"), indent=1)
    with open(P("status.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow("asset_id name role priority status validator warnings triangles fbx unreal".split())
        for e in m["assets"]: w.writerow([e["asset_id"], e["name"], e["role"], e["priority"], e["status"], e["validation"]["result"], len(e["validation"]["warnings"]), e["triangles"], e["files"]["fbx"], "unverified"])
    if os.path.exists(P("README_head.md")):
        n = lambda v: ("%.2f" % v).rstrip("0").rstrip("."); L = [open(P("README_head.md"), encoding="utf-8").read().rstrip(), "", "## Assets", "", "| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |", "|---|---|---|---|---|---|---|"]
        for e in m["assets"]: s = e["snap"]["module_m"]; L.append(f'| {e["name"]} | {e["role"]} | {" x ".join(n(v) for v in e["dimensions_m"])} | {" x ".join(n(v) for v in s) if s else "one-off"} | {e["triangles"]:,} | {e["collision"]["hulls"]} | {e["pivot"]} |')
        L += ["", "### Notes per asset", ""] + [f'* **{e["name"]}**: {e["notes"]}' for e in m["assets"] if e.get("notes")]
        L += ["", "## Materials", "", "Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).", "", "| Slot | Tile (m) | Map size | Tint |", "|---|---|---|---|"] + [f'| {x["name"]} | {x["tile_size_m"] or "picture atlas"} | {str(x["texture_px"]) + " px" if x["texture_px"] else "no textures, see UNREAL_IMPORT.md / notes"} | {tint_text(x)} |' for x in m["materials"]]
        tot = {k: sum(1 for e in m["assets"] if e["validation"]["result"] == k) for k in ("PASS", "WARN", "FAIL", "NOT RUN")}; W = [f'* {e["name"]}: {w}' for e in m["assets"] for w in e["validation"]["warnings"]]
        L += ["", "## What was checked", "", f'Every FBX was re-imported into an empty Blender {m["generator"]["blender"]} scene by Tool M: {tot["PASS"]} passed clean, {tot["WARN"]} passed with warnings, {tot["FAIL"]} failed, {tot["NOT RUN"]} not run. Details: `validation/validation_report.md`.', ""] + (["Warnings:", ""] + W if W else [])
        L += ["", "## Not verified", "", "* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.", "* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m."]
        if os.path.exists(P("README_tail.md")): L += ["", open(P("README_tail.md"), encoding="utf-8").read().rstrip()]
        open(P("README.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    return m, counts

def manifest(b, now=()):
    """Manifest of a batch for the counts: a batch that is being corrected (uncommitted changes, not named in now) counts as it stands in the repository."""
    p = f"{b}/manifest.json"; git = lambda *a: subprocess.run(["git", "-C", ROOT, *a], capture_output=True, text=True, encoding="utf-8")
    if b not in now and git("status", "--porcelain", "--", p).stdout.startswith((" M", "M")):
        r = git("show", "HEAD:" + p)
        if r.returncode == 0: return json.loads(r.stdout)
    return json.load(open(os.path.join(ROOT, p), encoding="utf-8"))

def progress(now=()):
    done, open_ = {}, {}
    for d in sorted(os.listdir(ROOT)):
        if d.startswith("Batch_") and os.path.exists(os.path.join(ROOT, d, "manifest.json")):
            for e in manifest(d, now)["assets"]:
                if e["role"] == "primary": (done if e["status"] == "validated" else open_)[e["asset_id"]] = d
    json.dump(dict(rule="A row counts only when its primary FBX exists and passed Tool M without a FAIL. Unreal is unverified for all rows.", rows_total=3000, rows_validated=len(done), validated=dict(sorted(done.items())), generated_not_validated=dict(sorted(open_.items()))), open(os.path.join(ROOT, "PROGRESS.json"), "w"), indent=1); return len(done), len(open_)

if __name__ == "__main__":
    for b in sys.argv[1:]: _, c = finalize(b); print(b, c)
    print("catalog rows validated / open:", *progress(sys.argv[1:]))
