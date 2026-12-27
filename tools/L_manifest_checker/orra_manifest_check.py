#!/usr/bin/env python3
"""
ORRA Tool L - batch manifest, licence and duplicate checker. Python 3.9+ standard library only.

    python orra_manifest_check.py <batch_dir> [<batch_dir> ...] [--catalog CSV] [--out DIR] [--next 20]
    python orra_manifest_check.py <folder holding several batches>

READ-ONLY for assets: it hashes and reports. It never deletes, renames, moves or edits a source file.
Reports go to --out (default: <batch>/validation for one batch, <parent>/reports for several):
    manifest_check.json            everything
    manifest_check_findings.csv    one line per finding
    manifest_check_hashes.csv      SHA-256 inventory
    manifest_check_progress.csv    catalog progress by category and priority
    manifest_check.md              short summary
Exit code: 0 = no FAIL, 1 = at least one FAIL, 2 = could not run.

A catalog row counts as completed only when its role=primary asset says "validated", Tool M's
validation_report.json has a non-FAIL result for it, and that report was made from the FBX on disk now.
"""
import argparse, csv, hashlib, json, os, re, sys
from collections import Counter, defaultdict

VERSION = "1.0.0"
HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_CATALOG = os.path.normpath(os.path.join(HERE, "..", "..", "catalog", "Orra_Bellmouth_3000_Asset_Catalog.csv"))
DEFAULT_TRACKER = os.path.normpath(os.path.join(HERE, "..", "..", "tracker", "tracker.csv"))
NAME_RE = re.compile(r"^ORRA-\d{4}_[A-Za-z0-9]+(_[A-Za-z0-9]+)*$")
CONTENT_DIRS = ("meshes", "textures", "source")                 # delivered content
OWN_OUTPUT = re.compile(r"^manifest_check(_\w+)?\.(json|csv|md)$")
# files every batch has under the same name: never a collision
STRUCTURAL = {"readme.md", "manifest.json", "status.csv", "generator.py", "orra_ref_cube1m.fbx"}
REL_TOL = 2e-3                                                   # numeric fingerprint comparison
CATALOG_FIELDS = ("family_id", "variant_id", "category", "priority", "asset_name")


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()


def read_json(p):
    with open(p, encoding="utf-8-sig") as f: return json.load(f)


def read_catalog(p):
    with open(p, encoding="utf-8-sig", newline="") as f: return {r["asset_id"]: r for r in csv.DictReader(f)}


def find_batches(paths):
    out = []
    for p in paths:
        p = os.path.abspath(p)
        if os.path.isfile(os.path.join(p, "manifest.json")): out.append(p); continue
        kids = [os.path.join(p, d) for d in sorted(os.listdir(p)) if os.path.isfile(os.path.join(p, d, "manifest.json"))] if os.path.isdir(p) else []
        if not kids: raise SystemExit2(f"no manifest.json in {p} or its direct subfolders")
        out += kids
    return list(dict.fromkeys(out))


class SystemExit2(Exception): pass


def close(a, b, floor):
    return len(a) == len(b) and all(abs(x - y) <= max(REL_TOL * max(abs(x), abs(y)), floor) for x, y in zip(a, b))


def same_mesh(a, b):
    """'copy' = same mesh, possibly moved; 'transformed' = same mesh rotated, mirrored or scaled; None = different."""
    if (a["triangles"], a["vertices"]) != (b["triangles"], b["vertices"]): return None
    if a.get("hash") == b.get("hash"): return "copy"
    s = max(max(map(abs, a["moments"])), 1e-12)
    if close([a["area_m2"]], [b["area_m2"]], 0) and close(a["dims_m"], b["dims_m"], 1e-3) and close(a["moments"], b["moments"], REL_TOL * s) and close(a["third"], b["third"], REL_TOL * s ** 1.5): return "copy"
    return "transformed" if close(a["shape"], b["shape"], 1e-6) else None


class Checker:
    def __init__(s, batches, catalog, next_n=20, done=None):
        s.batches, s.cat, s.next_n, s.done = batches, catalog, next_n, done or {}     # done: row -> batch that already covers it (tracker)
        s.find, s.hashes, s.assets = [], [], []                  # assets: (batch, asset dict, report entry or None)

    def add(s, level, code, batch, subject, msg): s.find.append(dict(level=level, code=code, batch=batch, subject=str(subject), message=msg))

    # ---- per batch ------------------------------------------------------------------------------
    def scan(s, path):
        b = os.path.basename(path); files = {}
        for r, ds, fs in os.walk(path):
            ds[:] = sorted(d for d in ds if d != "__pycache__" and not d.startswith("."))
            for f in sorted(fs):
                full = os.path.join(r, f); rel = os.path.relpath(full, path).replace(os.sep, "/")
                if OWN_OUTPUT.match(f): continue
                files[rel] = dict(batch=b, path=rel, bytes=os.path.getsize(full), sha256=sha256(full))
        s.hashes += files.values()
        try: man = read_json(os.path.join(path, "manifest.json"))
        except ValueError as e: return s.add("FAIL", "manifest_unreadable", b, "manifest.json", str(e))
        if man.get("schema") != "orra-batch-manifest/1": s.add("WARN", "manifest_schema", b, "manifest.json", f"schema is {man.get('schema')!r}")
        for f in ("README.md", "status.csv", "generator.py"):
            if f not in files: s.add("WARN", "layout", b, f, "expected file is missing from the batch folder")
        for d in ("source", "meshes", "previews", "validation"):
            if not any(p.startswith(d + "/") for p in files): s.add("WARN", "layout", b, d + "/", "expected folder is missing or empty")
        if not any(p.startswith("licences/") and v["bytes"] for p, v in files.items()): s.add("FAIL", "licence_missing", b, "licences/", "no licence or provenance statement in the batch")

        rep, repfile = {}, os.path.join(path, "validation", "validation_report.json")
        if os.path.isfile(repfile):
            try: rep = {a["name"]: a for a in read_json(repfile)["assets"]}
            except (ValueError, KeyError) as e: s.add("FAIL", "report_unreadable", b, "validation/validation_report.json", str(e))
        else: s.add("WARN", "report_missing", b, "validation/validation_report.json", "no Tool M report: repeated geometry cannot be checked and nothing counts as completed")

        listed, mats = {}, {}
        def ref(rel, who, need=True):
            if not rel: return s.add("FAIL" if need else "WARN", "file_not_listed", b, who, "manifest gives no path")
            if "\\" in rel or rel.startswith("/") or ":" in rel or ".." in rel.split("/"): s.add("FAIL", "path_not_portable", b, who, f"{rel}: use a relative path with forward slashes, inside the batch")
            listed.setdefault(rel, []).append(who)
            if rel not in files:
                near = next((p for p in files if p.lower() == rel.lower()), None)
                s.add("FAIL", "file_missing", b, who, f"{rel} is in the manifest but not on disk" + (f" (there is {near}: letter case differs)" if near else ""))
        for m in man.get("materials", []):
            mats[m.get("name")] = m
            for k, rel in [*(m.get("textures") or {}).items(), *(m.get("shader_maps") or {}).items()]: ref(rel, f"{m.get('name')}:{k}")          # shader_maps: maps of a material recipe, such as water
        used, seen = set(), set()
        for a in man.get("assets", []):
            n, aid = a.get("name"), a.get("asset_id"); f = a.get("files") or {}
            if n in seen: s.add("FAIL", "name_repeated", b, n, "listed twice in this manifest")
            seen.add(n); ref(f.get("fbx"), n); ref(f.get("blend"), n, False); ref(f.get("preview"), n, False)
            if not NAME_RE.match(str(n)) or not str(n).startswith(f"{aid}_"): s.add("FAIL", "name_format", b, n, f"expected {aid}_ShortDescriptiveName")
            if a.get("role") not in ("primary", "alternate", "companion"): s.add("FAIL", "role", b, n, f"role is {a.get('role')!r}")
            mod = (a.get("snap") or {}).get("module_m")
            if mod is not None and not (isinstance(mod, list) and len(mod) == 3 and all(isinstance(v, (int, float)) for v in mod)): s.add("FAIL", "module_size", b, n, f"module_m must be three numbers in metres or null, not {str(mod)[:60]}")
            if not str(a.get("provenance") or "").strip(): s.add("FAIL", "provenance_missing", b, n, "no provenance given")
            elif re.search(r"https?://", str(a["provenance"])) and not re.search(r"licen[cs]e|CC0|CC-BY|public domain", str(a["provenance"]), re.I): s.add("WARN", "licence_unclear", b, n, "external source without a licence name")
            row = s.cat.get(aid)
            if row is None: s.add("FAIL", "id_not_in_catalog", b, n, f"{aid} is not a catalog row")
            else:
                for k in CATALOG_FIELDS:
                    if a.get(k) != row[k]: s.add("FAIL", "catalog_mismatch", b, n, f"{k} is {a.get(k)!r}, catalog says {row[k]!r}")
            for m in a.get("material_slots") or []:
                used.add(m)
                if m not in mats: s.add("FAIL", "material_unknown", b, n, f"slot {m} is not described in the manifest")
            r = rep.get(n); cur = files.get(f.get("fbx"), {}).get("sha256"); ok = False
            if r and r.get("sha256") and cur and r["sha256"] != cur: s.add("FAIL" if a.get("status") == "validated" else "WARN", "report_stale", b, n, "the FBX changed after it was validated: run Tool M again")
            elif r and r.get("result") in ("PASS", "WARN") and cur: ok = True
            if a.get("status") == "validated" and not ok: s.add("FAIL", "claim_unsupported", b, n, f"status is 'validated' but the report says {(r or {}).get('result', 'nothing about it')}" if not (r and cur and r.get("sha256") != cur) else "status is 'validated' but the report is for a different file")
            s.assets.append(dict(batch=b, asset=a, report=r, completed=ok and a.get("status") == "validated" and a.get("role") == "primary" and row is not None))
        for m in mats:
            if m not in used: s.add("INFO", "material_unused", b, m, "described but not used by any asset in this batch")
        for rel in files:
            top = rel.split("/")[0]
            if top in CONTENT_DIRS + ("previews",) and rel not in listed and os.path.basename(rel).lower() not in STRUCTURAL:
                s.add("INFO" if top == "previews" else "WARN", "file_unlisted", b, rel, "on disk but not referenced by the manifest")
        low = defaultdict(list)
        for rel in files: low[rel.lower()].append(rel)
        for v in low.values():
            if len(v) > 1: s.add("FAIL", "case_collision", b, v[0], f"differ only in letter case, which Windows cannot store: {v}")
        s.status_csv(path, b, man)

    def status_csv(s, path, b, man):
        p = os.path.join(path, "status.csv")
        if not os.path.isfile(p): return
        with open(p, encoding="utf-8-sig", newline="") as f: rows = list(csv.DictReader(f))
        if not rows or "status" not in rows[0] or not ({"name", "asset_id"} & set(rows[0])): return s.add("WARN", "status_csv", b, "status.csv", "needs a status column plus name or asset_id: not compared")
        key = "name" if "name" in rows[0] else "asset_id"; got = {r[key]: r["status"] for r in rows}
        want = {a.get(key): a.get("status") for a in man.get("assets", []) if key == "name" or a.get("role") == "primary"}
        for k, v in want.items():
            if k not in got: s.add("WARN", "status_csv", b, k, "in the manifest but not in status.csv")
            elif got[k] != v: s.add("WARN", "status_csv", b, k, f"status.csv says {got[k]!r}, manifest says {v!r}")

    # ---- across batches -------------------------------------------------------------------------
    def cross(s):
        prim = defaultdict(list); roles = defaultdict(set); names = defaultdict(list)
        for x in s.assets:
            a = x["asset"]; roles[a.get("asset_id")].add(a.get("role")); names[str(a.get("name")).lower()].append(x)
            if a.get("role") == "primary": prim[a.get("asset_id")].append(f"{x['batch']}/{a.get('name')}")
        for i, v in prim.items():
            if len(v) > 1: s.add("FAIL", "primary_repeated", "*", i, f"{len(v)} primary assets for one catalog row: {v}")
        for i, r in roles.items():
            if "primary" not in r and s.done.get(i) and s.done[i] not in {os.path.basename(b) for b in s.batches}: s.add("INFO", "primary_elsewhere", "*", i, f"only {sorted(map(str, r))} here: the row is covered by {s.done[i]} (tracker), so it is not counted again")
            elif "primary" not in r: s.add("WARN", "primary_missing", "*", i, f"only {sorted(map(str, r))} delivered: the row itself is not covered")
        for v in names.values():
            if len({x["batch"] for x in v}) > 1: s.add("FAIL", "name_collision", "*", v[0]["asset"]["name"], f"asset name used in {sorted({x['batch'] for x in v})}")
        by_name, by_hash = defaultdict(list), defaultdict(list)
        for h in s.hashes:
            top, base = h["path"].split("/")[0], os.path.basename(h["path"]).lower()
            if top in CONTENT_DIRS + ("previews",) and base not in STRUCTURAL: by_name[(top, base)].append(h)
            if h["bytes"] and base not in STRUCTURAL: by_hash[h["sha256"]].append(h)
        for (top, base), v in by_name.items():
            if len({h["sha256"] for h in v}) > 1: s.add("FAIL" if top != "previews" else "WARN", "name_collision", "*", v[0]["path"], "same filename, different content: " + ", ".join(f"{h['batch']}/{h['path']} {h['sha256'][:10]}" for h in v))
        for v in by_hash.values():
            if len(v) < 2: continue
            top = {h["path"].split("/")[0] for h in v}; same_name = len({os.path.basename(h["path"]).lower() for h in v}) == 1; one_each = len({h["batch"] for h in v}) == len(v); where = [f"{h['batch']}/{h['path']}" for h in v]
            if same_name and one_each: s.add("INFO", "shared_copy", "*", os.path.basename(v[0]["path"]), f"identical copy in {len(v)} batches: {where}")
            elif top & set(CONTENT_DIRS): s.add("FAIL" if "meshes" in top else "WARN", "duplicate_file", "*", v[0]["path"], f"byte-identical files: {where}")
            else: s.add("INFO", "duplicate_file", "*", v[0]["path"], f"byte-identical files: {where}")
        fp = [(x, x["report"]["geometry_fingerprint"]) for x in s.assets if x["report"] and x["report"].get("geometry_fingerprint")]
        grp = defaultdict(list)
        for x, f in fp: grp[(f["triangles"], f["vertices"])].append((x, f))
        s.compared = len(fp)
        for g in grp.values():
            for i in range(len(g)):
                for j in range(i):
                    k = same_mesh(g[j][1], g[i][1])
                    if not k: continue
                    A, B = g[j][0], g[i][0]; diff = A["asset"].get("asset_id") != B["asset"].get("asset_id")
                    if {A["asset"].get("kind"), B["asset"].get("kind")} <= {"material_sample", "decal_card"} and A["asset"].get("material_slots") != B["asset"].get("material_slots"):
                        s.add("INFO", "shared_sample_mesh", "*", B["asset"]["name"], f"sample board or decal card of the same shape as {A['batch']}/{A['asset']['name']}: the deliverable of these rows is the texture set, not the mesh"); continue
                    s.add("FAIL" if diff and k == "copy" else "WARN", "repeated_geometry", "*", B["asset"]["name"],
                          f"{'same mesh as' if k == 'copy' else 'looks like a rotated, mirrored or scaled copy of'} {A['batch']}/{A['asset']['name']}: ship a material or placement variant instead of a second mesh")

    def progress(s):
        done = {x["asset"]["asset_id"] for x in s.assets if x["completed"]}
        made = {x["asset"].get("asset_id") for x in s.assets if x["asset"].get("role") == "primary" and x["asset"].get("asset_id") in s.cat} - done
        def tab(key):
            t = {}
            for i, r in s.cat.items():
                c = t.setdefault(r[key], dict(rows=0, completed=0, made_not_validated=0)); c["rows"] += 1; c["completed"] += i in done; c["made_not_validated"] += i in made
            return t
        nxt = [dict(asset_id=i, asset_name=r["asset_name"], category=r["category"], variant=r["variant"]) for i, r in s.cat.items() if r["priority"].startswith("P1") and i not in done | made]
        return dict(catalog_rows=len(s.cat), completed=len(done), made_not_validated=len(made), completed_ids=sorted(done), made_not_validated_ids=sorted(made), by_category=tab("category"), by_priority=tab("priority"),
                    p1_remaining=len(nxt), next_p1=nxt[:s.next_n])

    def run(s):
        s.compared = 0
        for b in s.batches: s.scan(b)
        s.cross(); order = {"FAIL": 0, "WARN": 1, "INFO": 2}
        s.find.sort(key=lambda f: (order[f["level"]], f["code"], f["batch"], f["subject"]))
        c = Counter(f["level"] for f in s.find)
        return dict(schema="orra-manifest-check/1", tool="orra_manifest_check", version=VERSION, batches=[os.path.basename(b) for b in s.batches],
                    summary=dict(result="FAIL" if c["FAIL"] else "WARN" if c["WARN"] else "PASS", FAIL=c["FAIL"], WARN=c["WARN"], INFO=c["INFO"], assets=len(s.assets), files=len(s.hashes), meshes_compared=s.compared),
                    progress=s.progress(), findings=s.find, files=s.hashes)


def write_reports(out, rep, label=None):
    os.makedirs(out, exist_ok=True); rep = {**({"label": label} if label else {}), **rep}; p = rep["progress"]; sm = rep["summary"]
    def w(name): return open(os.path.join(out, name), "w", encoding="utf-8", newline="")
    with w("manifest_check.json") as f: json.dump(rep, f, indent=1, ensure_ascii=False); f.write("\n")
    with w("manifest_check_findings.csv") as f:
        c = csv.DictWriter(f, ["level", "code", "batch", "subject", "message"]); c.writeheader(); c.writerows(rep["findings"])
    with w("manifest_check_hashes.csv") as f:
        c = csv.DictWriter(f, ["batch", "path", "bytes", "sha256"]); c.writeheader(); c.writerows(rep["files"])
    with w("manifest_check_progress.csv") as f:
        c = csv.writer(f); c.writerow(["group", "value", "rows", "completed", "made_not_validated"])
        for g in ("by_priority", "by_category"): c.writerows([g[3:], k, v["rows"], v["completed"], v["made_not_validated"]] for k, v in p[g].items())
    L = ["# Manifest check: " + ", ".join(rep["batches"]), ""] + ([f"**{label}**", ""] if label else []) + [
        f"**{sm['result']}**: {sm['FAIL']} fail, {sm['WARN']} warn, {sm['INFO']} info across {sm['assets']} assets and {sm['files']} files. {sm['meshes_compared']} meshes compared for repeated geometry.", "",
        f"Catalog progress: **{p['completed']} of {p['catalog_rows']} rows completed**, {p['made_not_validated']} made but not validated, {p['p1_remaining']} P1 rows not started.", "", "| Priority | Rows | Completed | Made, not validated |", "|---|---:|---:|---:|"]
    L += [f"| {k} | {v['rows']} | {v['completed']} | {v['made_not_validated']} |" for k, v in p["by_priority"].items()]
    L += ["", "Categories started:", ""] + ([f"- {k}: {v['completed']} completed, {v['made_not_validated']} made, of {v['rows']}" for k, v in p["by_category"].items() if v["completed"] or v["made_not_validated"]] or ["- none"])
    L += ["", f"Next P1 rows in catalog order: " + ", ".join(f"{x['asset_id']} {x['asset_name']}" for x in p["next_p1"]), "", "## Findings", ""]
    L += [f"- {f['level']} `{f['code']}` {f['batch']} / {f['subject']}: {f['message']}" for f in rep["findings"] if f["level"] != "INFO"] or ["- no FAIL or WARN"]
    with w("manifest_check.md") as f: f.write("\n".join(L) + "\n")


def read_done(path):
    """Rows the production tracker lists as uploaded -> batch."""
    if not path or not os.path.isfile(path): return {}
    with open(path, encoding="utf-8-sig", newline="") as f: return {r["asset_id"]: r["batch"] for r in csv.DictReader(f) if r.get("uploaded") == "yes"}


def main(argv=None):
    ap = argparse.ArgumentParser(description="Read-only manifest, licence and duplicate checker")
    ap.add_argument("batches", nargs="+"); ap.add_argument("--catalog", default=DEFAULT_CATALOG); ap.add_argument("--out"); ap.add_argument("--next", type=int, default=20); ap.add_argument("--label"); ap.add_argument("--tracker", default=DEFAULT_TRACKER, help="production tracker: rows uploaded in other batches")
    a = ap.parse_args(argv)
    try:
        if not os.path.isfile(a.catalog): raise SystemExit2(f"catalog not found: {a.catalog}")
        bs = find_batches(a.batches)
        bn = [os.path.basename(b) for b in bs]
        if len(set(bn)) != len(bn): raise SystemExit2(f"two batch folders share a name: {bn}")
    except SystemExit2 as e: print(e, file=sys.stderr); return 2
    rep = Checker(bs, read_catalog(a.catalog), a.next, read_done(a.tracker)).run()
    out = a.out or (os.path.join(bs[0], "validation") if len(bs) == 1 else os.path.join(os.path.dirname(bs[0]), "reports")); write_reports(out, rep, a.label)
    for f in rep["findings"]:
        if f["level"] != "INFO": print(f"{f['level']} {f['code']} [{f['batch']}] {f['subject']}: {f['message']}")
    s, p = rep["summary"], rep["progress"]
    print(f"{s['result']}: {s['FAIL']} FAIL, {s['WARN']} WARN, {s['INFO']} INFO | catalog {p['completed']}/{p['catalog_rows']} completed, {p['made_not_validated']} made but not validated | reports in {out}")
    return 1 if s["FAIL"] else 0


if __name__ == "__main__": sys.exit(main())
