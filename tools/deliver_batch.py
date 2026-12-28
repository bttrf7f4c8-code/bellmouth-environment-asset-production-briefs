#!/usr/bin/env python3
"""Check, checksum, pack and record finished batches, and keep the production tracker (Python standard library, git, gh).

    python tools/deliver_batch.py check Batch_001        completeness check only
    python tools/deliver_batch.py pack Batch_001         check, write SHA256SUMS.txt and the two ZIPs in deliveries/
    python tools/deliver_batch.py record Batch_001       after commit and push: verify the batch on GitHub, then mark it uploaded
    python tools/deliver_batch.py release Batch_001      publish the ZIPs as a GitHub Release (needs a normal GitHub login: gh auth login)
    python tools/deliver_batch.py tracker                rebuild TRACKER.md and tracker/tracker.csv from the files on disk

The automated production session is not permitted to create GitHub Releases (HTTP 403), so it uses pack + push + record.
Anyone with a normal login to the repository can run "release" later; it needs the .blend, so run it on a folder that has both ZIPs unpacked.

Rules
  * A batch is refused when an asset is not "validated", when an FBX no longer has the hash that was validated, or when a required part is
    missing (FBX, .blend, textures, previews, manifest, validation report, README, import guide, provenance), when a picture file is damaged
    or when a README still holds a place holder such as @TABLE@.
  * A release stays a draft until every attachment reports state "uploaded" and GitHub's own SHA-256 and size equal the local file.
  * "record" needs origin/main to hold exactly the local files of the batch (git compares content hashes) and no uncommitted file.
  * "uploaded" in the tracker is only set after one of these two comparisons. Nothing is ever deleted from the staging folders.
"""
import csv, datetime, glob, hashlib, json, os, re, struct, subprocess, sys, time, zlib
import finalize_batch
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(ROOT, "deliveries"); STATE = os.path.join(ROOT, "tracker", "releases.json"); CAT = os.path.join(ROOT, "catalog", "Orra_Bellmouth_3000_Asset_Catalog.csv")
REPO = subprocess.run(["git", "-C", ROOT, "remote", "get-url", "origin"], capture_output=True, text=True).stdout.strip().removesuffix(".git").split("github.com")[-1].strip("/:")

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""): h.update(c)
    return h.hexdigest()

def load(p, d=None): return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else d

def api(path, method="GET", fields=None, upload=None, tries=4):
    c = ["gh", "api", "-X", method, path] + ([] if upload is None else ["--input", upload, "-H", "Content-Type: application/octet-stream"])
    for t in range(tries):
        r = subprocess.run(c + (["--input", "-"] if fields is not None else []), input=json.dumps(fields) if fields is not None else None, capture_output=True, text=True)
        if r.returncode == 0: return json.loads(r.stdout) if r.stdout.strip() else {}
        if "404" in r.stderr or "422" in r.stderr or t == tries - 1: raise RuntimeError(f"{method} {path.split('?')[0]}: {(r.stderr or r.stdout).strip()[:300]}")
        time.sleep(2 ** (t + 1))

def png_fault(p):
    """What is wrong with a PNG file (cut off, damaged), or None. Reads every byte: checksums of all chunks and the complete picture data."""
    s = open(p, "rb").read(); i, end, z, raw = 8, False, zlib.decompressobj(), []
    if s[:8] != b"\x89PNG\r\n\x1a\n": return "not a PNG"
    try:
        while i < len(s) and not end:
            n, k = struct.unpack(">I4s", s[i:i + 8]); c = s[i + 8:i + 8 + n]
            if len(c) != n or zlib.crc32(k + c) != struct.unpack(">I", s[i + 8 + n:i + 12 + n])[0]: return f"damaged {k.decode('latin-1')} block"
            if k == b"IHDR": w, h, depth, colour, _, _, lace = struct.unpack(">IIBBBBB", c)
            if k == b"IDAT": raw.append(z.decompress(c))
            end = k == b"IEND"; i += 12 + n
    except (struct.error, zlib.error) as e: return str(e)[:60]
    if not (end and z.eof): return "incomplete picture data"
    raw = b"".join(raw); row = 1 + (w * depth * {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[colour] + 7) // 8                      # one filter byte (0 to 4) in front of every row
    return None if lace or (len(raw) == h * row and max(raw[::row]) <= 4) else "rows do not match the stated picture format"

def problems(b):
    d = os.path.join(ROOT, b); P = lambda *a: os.path.join(d, *a); m = load(P("manifest.json")); r = load(P("validation", "validation_report.json")); bad = []
    if not m or not r: return ["manifest.json or validation/validation_report.json is missing"]
    R = {a["name"]: a for a in r["assets"]}
    for e in m["assets"]:
        n, f = e["name"], P(e["files"]["fbx"])
        if e["status"] != "validated": bad.append(f"{n}: status is {e['status']}")
        if n not in R or R[n]["result"] == "FAIL": bad.append(f"{n}: no passing validation result")
        elif not os.path.exists(f): bad.append(f"{n}: FBX missing")
        elif sha(f) != R[n]["sha256"]: bad.append(f"{n}: FBX changed after validation")
        pv = e["files"].get("preview")
        if not pv or not os.path.exists(P(pv)): bad.append(f"{n}: preview missing")
    q = {x["name"]: x for x in (load(P("validation", "orientation_report.json")) or {"assets": []})["assets"]}
    for e in m["assets"]:
        x = q.get(e["name"]); f = P(e["files"]["fbx"])
        if not x or x["result"] != "PASS" or (os.path.exists(f) and x["sha256"] != sha(f)): bad.append(f"{e['name']}: {'surfaces turned inside out' if x and x['result'] != 'PASS' else 'orientation not checked for this FBX (tools/orient_check.py)'}")
    for want in ("README.md", "generator.py", "orra_core.py", "status.csv", "licences/PROVENANCE.md"):
        if not os.path.exists(P(want)): bad.append(f"{want} is missing")
    for doc in ("README.md", "README_head.md", "README_tail.md"):
        left = sorted(set(re.findall(r"@[A-Z][A-Z_]*@", open(P(doc), encoding="utf-8").read()))) if os.path.exists(P(doc)) else []
        if left: bad.append(f"{doc}: place holders were never filled in: {' '.join(left)}")
    if not glob.glob(P("source", "*.blend")): bad.append("source/*.blend is missing")
    if not glob.glob(P("textures", "*_BC.png")): bad.append("textures are missing")
    for p in sorted(glob.glob(P("textures", "*.png")) + glob.glob(P("previews", "*.png"))):
        x = png_fault(p)
        if x: bad.append(f"{os.path.relpath(p, d)}: {x}")
    if not os.path.exists(os.path.join(ROOT, "shared", "UNREAL_IMPORT.md")): bad.append("shared/UNREAL_IMPORT.md is missing")
    return bad

def checksums(b):
    d = os.path.join(ROOT, b); L = []
    for p, ds, fs in sorted(os.walk(d)):
        ds[:] = [x for x in ds if x != "__pycache__"]
        for f in sorted(fs):
            r = os.path.relpath(os.path.join(p, f), d).replace(os.sep, "/")
            if r != "SHA256SUMS.txt" and not r.endswith((".blend1", ".pyc", ".log")) and r not in ("README_head.md", "README_tail.md"): L.append(f"{sha(os.path.join(p, f))}  {r}")
    open(os.path.join(d, "SHA256SUMS.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(sorted(L, key=lambda x: x[66:])) + "\n"); return len(L)

def pack(b):
    bad = problems(b)
    if bad: print(f"{b}: REFUSED"); [print("  -", x) for x in bad[:20]]; return None
    n = checksums(b); r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "pack_batch.py"), OUT, b], capture_output=True, text=True)
    if r.returncode: print(b, "packing failed:", (r.stdout + r.stderr)[-400:]); return None
    zips = [f"{OUT}/Orra_Bellmouth_{b}_{k}.zip" for k in ("assets", "blend_source")]; sums = f"{OUT}/{b}_ZIP_SHA256SUMS.txt"; S = {os.path.basename(z): sha(z) for z in zips}
    open(sums, "w", encoding="utf-8", newline="\n").write("".join(f"{h}  {k}\n" for k, h in S.items())); print(b, "packed:", n, "files listed;", ", ".join(f"{os.path.basename(z)} {os.path.getsize(z) / 1e6:.0f} MB" for z in zips)); return n, zips, sums, S

def git(*a): return subprocess.run(["git", "-C", ROOT, *a], capture_output=True, text=True)

def record(b):
    bad = problems(b); d = os.path.join(ROOT, b); listed = {}
    if bad: print(f"{b}: REFUSED"); [print("  -", x) for x in bad[:20]]; return False
    if git("fetch", "-q", "origin", "main").returncode: print(b, "cannot reach GitHub"); return False
    if git("diff", "--quiet", "origin/main", "--", b).returncode or git("ls-files", "-o", "--exclude-standard", "--", b).stdout.strip(): print(b, "NOT uploaded: local files differ from origin/main"); return False
    remote = set(git("ls-tree", "-r", "--name-only", "origin/main", "--", b + "/").stdout.split("\n"))
    for l in open(os.path.join(d, "SHA256SUMS.txt"), encoding="utf-8"): h, r = l.rstrip("\n").split("  ", 1); listed[r] = h
    miss = [r for r in listed if f"{b}/{r}" not in remote and not r.startswith("source/")]; wrong = [r for r, h in listed.items() if sha(os.path.join(d, r)) != h]
    if miss or wrong: print(b, "NOT uploaded: not on GitHub", miss[:5], "| checksum list out of date for", wrong[:5]); return False
    m = load(os.path.join(d, "manifest.json")); st = load(STATE, {}); c = git("log", "-1", "--format=%H %cI", "origin/main", "--", b).stdout.split()
    st[b] = {**st.get(b, {}), "tag": "commit " + c[0][:7], "url": f"https://github.com/{REPO}/tree/{c[0]}/{b}", "published": c[1], "method": "git push", "rows": sorted(e["asset_id"] for e in m["assets"] if e["role"] == "primary"), "files": {"repository files": dict(bytes=sum(os.path.getsize(os.path.join(d, r)) for r in listed if not r.startswith("source/")), count=len(listed))}}
    os.makedirs(os.path.dirname(STATE), exist_ok=True); json.dump(st, open(STATE, "w", encoding="utf-8"), indent=1); print(b, "verified on GitHub at", c[0][:7]); return True

def release(b):
    k = pack(b)
    if not k: return False
    n, zips, sums, S = k; files = zips + [sums] + [p for p in (f"{OUT}/{b}_contact_sheet.jpg",) if os.path.exists(p)]
    m = load(os.path.join(ROOT, b, "manifest.json")); ids = sorted(e["asset_id"] for e in m["assets"] if e["role"] == "primary"); tag = b.lower().replace("_", "-"); st = load(STATE, {}); rev = st.get(b, {}).get("revision", 0) + 1; tag += f"-r{rev}" if rev > 1 else ""
    body = (f"**{m.get('title') or b}**: {'catalog rows ' * bool(ids)}{span(ids)}, {len(m['assets'])} meshes.\n\n* `Orra_Bellmouth_{b}_assets.zip`: FBX meshes, PBR textures, previews, manifest, validation report, Unreal import guide, provenance, generator, SHA-256 list ({n} files)\n"
            f"* `Orra_Bellmouth_{b}_blend_source.zip`: editable Blender file\n\nUnzip both into the same folder. Check: `sha256sum -c SHA256SUMS.txt` inside `{b}`.\n\nChecked in Blender only. **Not tested in Unreal.** Known weak points are listed in the README.\n\n```\n" + "".join(f"{h}  {k}\n" for k, h in S.items()) + "```\n")
    rel = next((x for x in api(f"repos/{REPO}/releases?per_page=100") if x["tag_name"] == tag), None)
    if rel and not rel["draft"]: print(b, "tag", tag, "is already published: not touched"); return False
    rel = rel or api(f"repos/{REPO}/releases", "POST", dict(tag_name=tag, name=f"{b.replace('_', ' ')}: {m.get('title') or ''}".strip(": "), body=body, draft=True)); have = {a["name"]: a for a in api(f"repos/{REPO}/releases/{rel['id']}/assets?per_page=100")}
    for f in files:
        k = os.path.basename(f); a = have.get(k)
        if a and (a["size"] != os.path.getsize(f) or a.get("digest") != "sha256:" + sha(f)): api(f"repos/{REPO}/releases/assets/{a['id']}", "DELETE"); a = None      # leftover of an interrupted draft upload
        if not a: print("  uploading", k, round(os.path.getsize(f) / 1e6, 1), "MB", flush=True); api(f"https://uploads.github.com/repos/{REPO}/releases/{rel['id']}/assets?name={k}", "POST", upload=f)
    G = {a["name"]: a for a in api(f"repos/{REPO}/releases/{rel['id']}/assets?per_page=100")}; ok = True
    for f in files:
        k = os.path.basename(f); a = G.get(k, {}); good = a.get("state") == "uploaded" and a.get("size") == os.path.getsize(f) and a.get("digest") == "sha256:" + sha(f); ok &= good; print("  verified" if good else "  MISMATCH", k, a.get("digest", "no digest")[:23])
    if not ok: print(b, "NOT delivered: the release stays a draft"); return False
    pub = api(f"repos/{REPO}/releases/{rel['id']}", "PATCH", dict(draft=False, body=body)); st[b] = dict(tag=tag, revision=rev, method="release", url=pub["html_url"], published=pub["published_at"], rows=ids, files={os.path.basename(f): dict(bytes=os.path.getsize(f), sha256=sha(f)) for f in files})
    os.makedirs(os.path.dirname(STATE), exist_ok=True); json.dump(st, open(STATE, "w", encoding="utf-8"), indent=1); print(b, "DELIVERED", pub["html_url"]); return True

def span(rows): return f"{rows[0]} to {rows[-1]} ({len(rows)})" if rows else "companion pieces, no catalog rows of their own"

def tracker():
    st = load(STATE, {}); rows = list(csv.DictReader(open(CAT, encoding="utf-8-sig"))); made, valid = {}, {}
    for p in sorted(glob.glob(f"{ROOT}/Batch_*/manifest.json")):
        b = os.path.basename(os.path.dirname(p))
        for e in finalize_batch.manifest(b, sys.argv[2:])["assets"]:
            if e["role"] == "primary": made[e["asset_id"]] = b; e["status"] == "validated" and valid.setdefault(e["asset_id"], b)
    up = {i: b for b, s in st.items() for i in s["rows"]}; os.makedirs(f"{ROOT}/tracker", exist_ok=True)
    state = lambda i: "uploaded" if i in up else "validated" if i in valid else "completed" if i in made else "remaining"
    with open(f"{ROOT}/tracker/tracker.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow("asset_id family_id variant_id category asset_name variant priority completed validated uploaded batch release unreal".split())
        for r in rows: i = r["asset_id"]; w.writerow([i, r["family_id"], r["variant_id"], r["category"], r["asset_name"], r["variant"], r["priority"], *("yes" if i in d else "no" for d in (made, valid, up)), made.get(i, up.get(i, "")), st[up[i]]["tag"] if i in up else "", "not tested" if i in made else ""])
    n = len(rows); L = ["# Production tracker", "", f"Updated {datetime.datetime.now(datetime.timezone.utc):%Y-%m-%d %H:%M} UTC. Written by `tools/deliver_batch.py tracker` from the files and the verified uploads.", "", "| | Catalog rows |", "|---|---:|", f"| Completed (files exist) | {len(made)} |", f"| Validated (file checks passed) | {len(valid)} |", f"| Uploaded (content verified on GitHub) | {len(up)} |", f"| Remaining (not started) | {n - len(set(made) | set(up))} |", f"| Total | {n} |", "",
        "Tested in Unreal so far: scale, and two walking tests on the road pieces (Batch_001, Batch_006). Everything else is untested there. Row by row: `tracker/tracker.csv`.", "", "## Uploads", "", "`git push` rows: meshes, textures, previews, reports and checksums are in this repository. Their editable .blend files and ZIPs are sent to the owner directly, because the production session may not create GitHub Releases.", "", "| Batch | Rows | Where | Size | Date |", "|---|---|---|---:|---|"]
    L += [f"| {b} | {span(s['rows'])} | [{s['tag']}]({s['url']}) | {sum(x['bytes'] for x in s['files'].values()) / 1e6:.0f} MB | {s['published'][:16].replace('T', ' ')} |" for b, s in sorted(st.items())]
    cat = {}
    for r in rows: c = cat.setdefault(r["category"], dict.fromkeys(("rows", "completed", "validated", "uploaded"), 0)); i = r["asset_id"]; c["rows"] += 1; c["completed"] += i in made; c["validated"] += i in valid; c["uploaded"] += i in up
    L += ["", "## By category", "", "| Category | Rows | Completed | Validated | Uploaded | Remaining |", "|---|---:|---:|---:|---:|---:|"] + [f"| {k} | {c['rows']} | {c['completed']} | {c['validated']} | {c['uploaded']} | {c['rows'] - c['completed']} |" for k, c in cat.items()]
    nxt = [r for r in rows if state(r["asset_id"]) == "remaining"]
    ck = load(f"{ROOT}/tracker/checkpoint.json"); L += ["", "## Checkpoint", ""] + ([f"* {x}" for x in ck["notes"]] if ck else [f"* First rows not started: {', '.join(r['asset_id'] for r in nxt[:5])}"])
    open(f"{ROOT}/TRACKER.md", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n"); print(f"completed {len(made)} | validated {len(valid)} | uploaded {len(up)} | remaining {n - len(set(made) | set(up))} of {n}")

if __name__ == "__main__":
    cmd, bs = (sys.argv[1] if len(sys.argv) > 1 else ""), sys.argv[2:]; os.makedirs(OUT, exist_ok=True); ok = True
    if cmd == "check":
        for b in bs: p = problems(b); print(b, "complete" if not p else p[:20]); ok &= not p
    elif cmd in ("pack", "record", "release"):
        for b in bs: ok &= bool({"pack": pack, "record": record, "release": release}[cmd](b))
        if cmd != "pack": tracker()
    elif cmd == "tracker": tracker()
    else: print(__doc__); ok = False
    sys.exit(0 if ok else 1)
