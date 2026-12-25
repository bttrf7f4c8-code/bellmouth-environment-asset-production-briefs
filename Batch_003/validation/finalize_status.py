#!/usr/bin/env python3
"""Post-step: copies the Tool M result into manifest.json and status.csv. Standard library only.

An asset becomes "validated" only if validation_report.json lists it as PASS or WARN and the FBX on disk is the one that was checked
(same SHA-256 when the report carries one, otherwise not newer than the report). Everything else stays "generated".
"validated" means the file checks passed. It says nothing about Unreal.
"""
import csv, hashlib, json, os
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = f"{B}/validation/validation_report.json"
rep = json.load(open(R, encoding="utf-8")); M = json.load(open(f"{B}/manifest.json", encoding="utf-8")); res = {a.get("name") or a.get("asset"): a for a in rep["assets"]}; n = 0
for a in M["assets"]:
    r = res.get(a["name"], {}); f = f"{B}/{a['files']['fbx']}"; h = r.get("fbx_sha256") or r.get("sha256"); same = h == hashlib.sha256(open(f, "rb").read()).hexdigest() if h else os.path.getmtime(f) <= os.path.getmtime(R)
    a["status"] = "validated" if (r.get("result") or r.get("status")) in ("PASS", "WARN") and same else "generated"; n += a["status"] == "validated"
json.dump(M, open(f"{B}/manifest.json", "w", encoding="utf-8"), indent=1); st = {a["name"]: a["status"] for a in M["assets"]}
rows = list(csv.DictReader(open(f"{B}/status.csv", encoding="utf-8", newline="")))
for r in rows: r["status"] = st[r["name"]]
with open(f"{B}/status.csv", "w", encoding="utf-8", newline="") as f: w = csv.DictWriter(f, rows[0].keys(), lineterminator="\n"); w.writeheader(); w.writerows(rows)
print(f"{n} of {len(M['assets'])} assets validated")
