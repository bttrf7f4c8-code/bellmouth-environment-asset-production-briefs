"""Run after the FBX validator and site_checks.py: copies the verdicts into manifest.json and status.csv, then writes the tables of README.md.
    python validation/finalize.py
An asset becomes "validated" only if the validator has a PASS (or WARN) verdict for it and every site check that names it is clean."""
import csv, json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = lambda *a: os.path.join(R, *a); M = json.load(open(P("manifest.json"), encoding="utf-8")); V = json.load(open(P("validation", "validation_report.json"), encoding="utf-8")); S = json.load(open(P("validation", "site_checks.json"), encoding="utf-8"))
verdict = {a["name"]: a for a in V["assets"]}; bad = {f"ORRA-{q}" for k, s in S["seams"].items() if not s["ok"] for q in k.split("|")} | {k for k, c in S["corridor"].items() if c["render_hits"] or c["collision_hits"]}
for a in M["assets"]:
    v = verdict.get(a["name"], {}); st = str(v.get("result", "")).upper(); a["status"] = "validated" if st in ("PASS", "WARN") and a["asset_id"] not in bad else ("failed" if st else "generated"); a["validation"] = dict(tool="M_fbx_validator", result=st or "not run", report="validation/validation_report.json")
json.dump(M, open(P("manifest.json"), "w", encoding="utf-8"), indent=1)
with open(P("status.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow("asset_id name role priority status triangles fbx unreal".split()); [w.writerow([a["asset_id"], a["name"], a["role"], a["priority"], a["status"], a["triangles"], a["files"]["fbx"], "unverified"]) for a in M["assets"]]
f = lambda x: f"{x:.2f}".rstrip("0").rstrip("."); T = ["| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | FBX MB | Validator | Pivot |", "|---|---|---|---|---|---|---|---|---|"]
for a in M["assets"]: T.append(f"| {a['name']} | {a['role']} | {' x '.join(map(f, a['dimensions_m']))} | {'x'.join(map(f, a['snap']['module_m'])) + ' along ' + '+'.join(a['snap']['tiles_along']) if a['snap']['tiles_along'] else 'one-off'} | {a['triangles']:,} | {a['collision']['hulls']} | {os.path.getsize(P(a['files']['fbx'])) / 1e6:.1f} | {a['validation']['result']} | {a['pivot']} |")
N = [f"* **{a['name']}**: {a['notes']}" for a in M["assets"] if a["role"] == "primary"]; X = ["| Material | Tile (m) | Texture (px) |", "|---|---|---|"] + [f"| {m['name']} | {f(m['tile_size_m'])} | {m['texture_px'] or '-'} |" for m in M["materials"]]
Q = ["| Seam | Result | Largest gap (mm) | Points over 1 mm |", "|---|---|---|---|"] + [f"| {k.replace('|', ' to ')} | {'ok' if s['ok'] else 'FAIL'} | {s.get('max_mm', '-')} | {s.get('share_over_1mm', 0):.1%} |" for k, s in S["seams"].items()]; L = ["| Surface | Mean plane | Local median | Local 90% |", "|---|---|---|---|"] + [f"| {k} | {v['mean_plane_deg']} deg | {v['local_median_deg']} deg | {v['local_p90_deg']} deg |" for k, v in S["slopes"].items()]
t = open(P("validation", "README_template.md"), encoding="utf-8").read()
for k, v in dict(ASSETS=T, NOTES=N, MATERIALS=X, SEAMS=Q, SLOPES=L).items(): t = t.replace("{{" + k + "}}", "\n".join(v))
c = S["corridor"]["ORRA-0128"]; h = S["headroom"]; hd = lambda k: f"median {h[k]['median_m']}, 10 % below {h[k]['p10_m']}, lowest {h[k]['min_m']}"; ns = [a["status"] for a in M["assets"]]; t = t.replace("{{CORRIDOR}}", f"{c['render_hits']} render and {c['collision_hits']} collision hits").replace("{{HEAD127}}", hd("ORRA-0127")).replace("{{HEAD129}}", hd("ORRA-0129")).replace("{{COUNT}}", f"{ns.count('validated')} of {len(ns)}")
open(P("README.md"), "w", encoding="utf-8").write(t); print({s: ns.count(s) for s in set(ns)})
