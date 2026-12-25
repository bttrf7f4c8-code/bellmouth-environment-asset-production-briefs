#!/usr/bin/env python3
"""Writes README.md from manifest.json and the validation reports, so tables always match the files. Standard library only."""
import json, os
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); J = lambda p: json.load(open(f"{B}/{p}", encoding="utf-8")); M = J("manifest.json"); V = J("validation/validation_report.json"); S = J("validation/stream_family_seams.json")
A = M["assets"]; f = lambda v: f"{v:.2f}".rstrip("0").rstrip("."); R = {a["name"]: a for a in V["assets"]}; ok = [a for a in A if a["status"] == "validated"]; pr = [a for a in A if a["role"] == "primary"]; nw = lambda a: a["material_slots"] and all(s in ("M_BM_WaterSurface", "M_BM_WaterfallSheet", "M_BM_PuddleFilm", "M_BM_FoamEdge") for s in a["material_slots"])
rows = "\n".join(f"| {a['name']} | {a['role']} | {' x '.join(f(d) for d in a['dimensions_m'])} | {' x '.join(f(d) for d in a['snap']['module_m']) if a['snap'].get('module_m') else 'one-off'} | {('%+.2f' % a['water_level_m']) if 'water_level_m' in a else '-'} | {a['triangles']:,} | {'no' if nw(a) else 'yes'} | {a['collision'].get('hulls', 0)} | {R[a['name']]['result']} | {a['pivot']} |" for a in A)
notes = "\n".join(f"* **{a['name']}** - {a['notes']}" for a in A if a.get("notes") and a["role"] != "companion")
warn = {}
for a in V["assets"]:
    for c in a["checks"]:
        c = dict(c) if isinstance(c, dict) else {}
        if c["level"] in ("WARN", "FAIL"): warn.setdefault((c["check"], c["level"]), []).append((a["name"], c["reason"]))
wt = "\n".join(f"| `{k[0]}` | {k[1]} | {len(v)} | {', '.join(n for n, _ in v)} | {str(v[0][1])[:170].replace('|', '/')} |" for k, v in sorted(warn.items())) or "| none | | | | |"
mats = "\n".join(f"| {m['name']} | {m.get('kind')} | {m.get('tile_size_m')} | {', '.join(os.path.basename(t) for t in (m['textures'] or m.get('shader_maps', {})).values())} |" for m in M["materials"])
seam = "\n".join(f"| {r['outlet']} | {r['inlet']} | {r['worst_gap_mm']} | {r['worst_mask_difference']} | {r['result']} |" for r in S["pairs"])
T = open(f"{B}/validation/README_template.md", encoding="utf-8").read()
for k, v in dict(ROWS=rows, NOTES=notes, WARN=wt, MATS=mats, SEAM=seam, NP=str(sum(a["status"] == "validated" for a in pr)), NA=str(len(A)), NV=str(len(ok)), TRI=f"{sum(a['triangles'] for a in A):,}").items(): T = T.replace("{{" + k + "}}", v)
open(f"{B}/README.md", "w", encoding="utf-8").write(T); print("README.md written,", len(T), "characters")
