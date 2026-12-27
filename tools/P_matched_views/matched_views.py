"""Matched pictures before and after a change: same camera, same size, same file name.

    python matched_views.py cameras <layout.json | benchmark_cameras.csv> --map NAME --out cameras.json      camera list from another tool
    python matched_views.py plan cameras.json --size 2560x1440 --state before --out shots/                     file names and a work list
    python matched_views.py bench profile.csv --shot shots/before/<file>.json                                  measured frame times into the record
    python matched_views.py check shots/before                                                                 are the pictures what their records say
    python matched_views.py compare shots/before shots/after --out result/                                     sheets, numbers, report

Python 3 with numpy and Pillow. It never opens Unreal and never makes a picture itself; pictures come from Unreal (unreal_capture.py) or from the Blender tools."""
import argparse, csv, datetime, json, math, os, re, sys
KINDS = dict(street=("eye-level street", "1.6 to 1.8 m above the ground, field of view 80 to 95, a door or person in the picture for scale"), close=("close material", "0.5 to 2 m from the surface, light from the side"), middle=("mid distance", "15 to 60 m, one building or one bridge whole in the picture"), skyline=("wide skyline", "150 m or more, horizon in the picture"))
ORIGIN = dict(unreal_editor="Unreal editor view", unreal_game="Unreal, running game", blender="Blender preview, not gameplay")
SAFE = re.compile(r"^[a-z0-9][a-z0-9_]*$"); BENCH = "frame_ms gpu_ms game_ms draw_ms".split(); COLUMNS = dict(frame_ms=("frametime",), gpu_ms=("gputime", "gpu/total"), game_ms=("gamethreadtime",), draw_ms=("renderthreadtime",))


class Wrong(Exception): pass
def clean(t): return re.sub(r"_+", "_", re.sub(r"[^a-z0-9]+", "_", t.lower())).strip("_")
def load(p):
    with open(p, encoding="utf-8-sig") as f: return json.load(f)
def save(p, d):
    os.makedirs(os.path.dirname(os.path.abspath(p)), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f: json.dump(d, f, indent=1, ensure_ascii=False); f.write("\n")


def unreal(eye, look):
    """Metres, Z up, Y north -> Unreal centimetres, Y south, and the turn of the camera."""
    d = [b - a for a, b in zip(eye, look)]; return dict(ue_cm=[round(eye[0] * 100, 1), round(-eye[1] * 100, 1), round(eye[2] * 100, 1)], ue_yaw_deg=round(math.degrees(math.atan2(-d[1], d[0])), 3), ue_pitch_deg=round(math.degrees(math.atan2(d[2], math.hypot(d[0], d[1]))), 3))
def fov(lens): return round(2 * math.degrees(math.atan(18. / lens)), 2)          # width of the picture; 36 mm film as in Blender


def kind_of(name, dist, high):
    n = name.lower()
    if any(w in n for w in ("close", "material", "goods")): return "close"
    if any(w in n for w in ("overview", "skyline", "roofs", "above")) or dist > 150 or high > 12: return "skyline"
    return "street" if any(w in n for w in ("street", "lane", "quay", "path", "eye")) or dist < 15 else "middle"


def cameras(source, name):
    out = []
    if source.lower().endswith(".csv"):
        with open(source, encoding="utf-8-sig") as f:
            for r in csv.DictReader(f): z = float(r["ue_z_cm"]); out.append(dict(id=clean(r["name"]), kind=kind_of(r["name"], 20, z / 100), ue_cm=[float(r["ue_%s_cm" % k]) for k in "xyz"], ue_yaw_deg=float(r["ue_yaw_deg"]), ue_pitch_deg=float(r["ue_pitch_deg"]), fov_deg=float(r["fov_deg"])))
    else:
        L = load(source); V = (L.get("view") or {}).get("cameras") or L.get("cameras") or []
        for c in V: out.append(dict(id=clean(c["name"]), kind=kind_of(c["name"], math.dist(c["eye"], c["look"]), c["eye"][2] - c["look"][2]), eye_m=[round(v, 3) for v in c["eye"]], look_m=[round(v, 3) for v in c["look"]], **unreal(c["eye"], c["look"]), fov_deg=fov(c.get("lens", 28))))
    if not out: raise Wrong("no cameras found in " + source)
    return dict(schema="orra-cameras/1", map=clean(name), cameras=out)


def test_cameras(C):
    e = []; ids = [c.get("id", "") for c in C.get("cameras", [])]
    if C.get("schema") != "orra-cameras/1": e.append("not a camera list")
    if not SAFE.match(C.get("map", "")): e.append("map name: small letters, digits and _ only")
    e += ["camera name used twice: " + i for i in sorted({i for i in ids if ids.count(i) > 1})] + ["camera name: small letters, digits and _ only: %r" % i for i in ids if not SAFE.match(i) or "__" in i]
    for c in C.get("cameras", []):
        if c.get("kind") not in KINDS: e.append("%s: kind must be one of %s" % (c.get("id"), ", ".join(KINDS)))
        if not 5 <= c.get("fov_deg", 0) <= 120: e.append("%s: field of view outside 5 to 120" % c.get("id"))
        if len(c.get("ue_cm", ())) != 3: e.append("%s: no position" % c.get("id"))
    if e: raise Wrong("; ".join(e))
    return [KINDS[k][0] for k in KINDS if k not in {c["kind"] for c in C["cameras"]}]


def file_name(m, cam, size): return "%s__%s__%dx%d" % (m, cam, *size)
def read_size(t):
    m = re.fullmatch(r"(\d{2,5})x(\d{2,5})", t)
    if not m: raise Wrong("size looks like 2560x1440")
    return int(m[1]), int(m[2])


def plan(C, size, state, out, origin="unreal_editor"):
    if state not in ("before", "after") and not SAFE.match(state): raise Wrong("state: small letters, digits and _ only")
    if origin not in ORIGIN: raise Wrong("origin must be one of " + ", ".join(ORIGIN))
    miss = test_cameras(C); n = 0
    for c in C["cameras"]:
        f = os.path.join(out, state, file_name(C["map"], c["id"], size) + ".json")
        if os.path.exists(f): raise Wrong("%s exists already; old records are never overwritten" % f)
        save(f, dict(schema="orra-shot/1", map=C["map"], state=state, camera=c, size=list(size), picture=file_name(C["map"], c["id"], size) + ".png", origin=origin, taken_utc=None, engine=None, graphics_card=None, settings=None, build_note=None, benchmark=None)); n += 1
    save(os.path.join(out, state, "worklist.json"), dict(schema="orra-worklist/1", map=C["map"], state=state, size=list(size), shots=[file_name(C["map"], c["id"], size) + ".json" for c in C["cameras"]])); return n, miss


def bench(path, warm=60):
    """Frame times from a CSV profile of Unreal (one row per frame, times in ms). Only what the file holds."""
    with open(path, encoding="utf-8-sig", errors="replace", newline="") as f: R = [r for r in csv.reader(f) if r]
    head = [h.strip().lower() for h in R[0]]; col = {k: next((head.index(n) for n in N if n in head), None) for k, N in COLUMNS.items()}
    if col["frame_ms"] is None: raise Wrong("no column FrameTime in " + path)
    V = {k: [] for k in BENCH}; rows = 0
    for r in R[1:]:
        try: x = {k: float(r[i]) for k, i in col.items() if i is not None}
        except (ValueError, IndexError): continue                                       # the file ends with lines of remarks
        if x["frame_ms"] <= 0: continue
        rows += 1
        if rows > warm: [V[k].append(v) for k, v in x.items()]
    if len(V["frame_ms"]) < 120: raise Wrong("only %d frames after the first %d; measure at least 120" % (len(V["frame_ms"]), warm))
    q = lambda L, p: sorted(L)[min(len(L) - 1, int(math.ceil(p * len(L))) - 1)]; out = dict(source=os.path.basename(path), frames=len(V["frame_ms"]), first_frames_left_out=warm)
    for k, L in V.items():
        if L: out[k] = dict(mean=round(sum(L) / len(L), 3), median=round(q(L, .5), 3), p95=round(q(L, .95), 3), p99=round(q(L, .99), 3), worst=round(max(L), 3))
    return out


def shots(folder):
    S = {}
    for f in sorted(os.listdir(folder)):
        if f.endswith(".json") and f != "worklist.json":
            d = load(os.path.join(folder, f))
            if d.get("schema") == "orra-shot/1": S[f[:-5]] = d
    if not S: raise Wrong("no records in " + folder)
    return S


def check(folder):
    from PIL import Image
    out = []
    for n, d in shots(folder).items():
        e = []; p = os.path.join(folder, d["picture"]); want = file_name(d["map"], d["camera"]["id"], d["size"])
        if n != want: e.append("file name should be " + want)
        if not os.path.exists(p): e.append("picture is missing")
        else:
            with Image.open(p) as i:
                if list(i.size) != d["size"]: e.append("picture has %dx%d, the record says %dx%d" % (*i.size, *d["size"]))
                b = i.convert("L").getextrema()
                if b[1] - b[0] < 8: e.append("picture is empty (one single tone)")
        try: datetime.datetime.fromisoformat(d["taken_utc"].replace("Z", "+00:00"))
        except (ValueError, AttributeError, TypeError): e.append("no date")
        if d["origin"].startswith("unreal") and not (d["engine"] and d["graphics_card"]): e.append("engine and graphics card are not recorded")
        out.append((n, e, "measured" if d["benchmark"] else "speed not measured"))
    return out


def numbers(a, b):
    import numpy as np
    A, B = (np.asarray(i.convert("RGB"), float) / 255 for i in (a, b)); L = [(X * (.2126, .7152, .0722)).sum(2) for X in (A, B)]; D = np.abs(A - B).max(2); m = [X.reshape(-1, 3).mean(0) for X in (A, B)]
    s = lambda X: float((X.reshape(-1, 3).max(1) - X.reshape(-1, 3).min(1)).mean())
    return dict(changed_share=round(float((D > .06).mean()), 4), mean_difference=round(float(D.mean()), 4), brightness=[round(float(x.mean()), 4) for x in L], contrast=[round(float(x.std()), 4) for x in L], saturation=[round(s(A), 4), round(s(B), 4)], warm_minus_cool=[round(float(x[0] - x[2]), 4) for x in m]), D


def compare(before, after, out):
    from PIL import Image, ImageDraw, ImageFont
    import numpy as np
    A, B = shots(before), shots(after); bad = ["%s: %s" % (n, "; ".join(e)) for f in (before, after) for n, e, _ in check(f) if e]; rows = []
    if bad: raise Wrong("first correct the records: " + " | ".join(bad[:4]))
    only = sorted(set(A) ^ set(B)); os.makedirs(out, exist_ok=True)
    for n in sorted(set(A) & set(B)):
        a, b = A[n], B[n]; e = [k for k in ("size", "map", "origin") if a[k] != b[k]] + (["camera"] if any(a["camera"].get(k) != b["camera"].get(k) for k in ("ue_cm", "ue_yaw_deg", "ue_pitch_deg", "fov_deg")) else [])
        if e: rows.append(dict(shot=n, compared=False, why="not the same " + ", ".join(e))); continue
        with Image.open(os.path.join(before, a["picture"])) as i, Image.open(os.path.join(after, b["picture"])) as j: P, Q = i.convert("RGB"), j.convert("RGB")
        N, D = numbers(P, Q); w = 960; h = round(w * P.height / P.width); foot = 58; sheet = Image.new("RGB", (w * 3 + 40, h + 40 + foot), (24, 24, 22)); draw = ImageDraw.Draw(sheet); f = ImageFont.load_default(17)
        heat = np.clip(D * 3, 0, 1)[..., None]; g = np.asarray(P.convert("L"), float)[..., None] / 255 * .35; H = Image.fromarray(np.uint8(255 * np.clip(g * (1 - heat) + heat * (1., .55, .15), 0, 1)))
        for k, (im, t) in enumerate(((P, "%s  %s" % (a["state"], a["taken_utc"])), (Q, "%s  %s" % (b["state"], b["taken_utc"])), (H, "where it changed"))): sheet.paste(im.resize((w, h), Image.LANCZOS), (10 + k * (w + 10), 36)); draw.text((14 + k * (w + 10), 9), t, (235, 230, 215), f)
        speed = "speed not measured"; same = a["graphics_card"] == b["graphics_card"] and a["settings"] == b["settings"] and a["engine"] == b["engine"]
        if a["benchmark"] and b["benchmark"]: speed = "frame time median %.2f -> %.2f ms, 95 %% below %.2f -> %.2f ms%s" % (a["benchmark"]["frame_ms"]["median"], b["benchmark"]["frame_ms"]["median"], a["benchmark"]["frame_ms"]["p95"], b["benchmark"]["frame_ms"]["p95"], "" if same else "  (NOT comparable: other computer, engine or settings)")
        draw.text((14, h + 42), "%s   %dx%d   %s   camera %s cm, yaw %s, pitch %s, field of view %s" % (a["map"], *a["size"], a["camera"]["id"], a["camera"]["ue_cm"], a["camera"]["ue_yaw_deg"], a["camera"]["ue_pitch_deg"], a["camera"]["fov_deg"]), (200, 196, 184), f)
        draw.text((14, h + 66), "%s   |   %s   |   changed: %.1f %% of the picture" % (ORIGIN[a["origin"]].upper() if a["origin"] == "blender" else ORIGIN[a["origin"]], speed, 100 * N["changed_share"]), (235, 180, 110) if a["origin"] == "blender" else (200, 196, 184), f); sheet.save(os.path.join(out, n + "__compare.png")); rows.append(dict(shot=n, compared=True, origin=a["origin"], benchmark_before=a["benchmark"], benchmark_after=b["benchmark"], speed_comparable=bool(a["benchmark"] and b["benchmark"] and same), **N))
    save(os.path.join(out, "comparison.json"), dict(schema="orra-comparison/1", only_in_one_folder=only, shots=rows)); T = ["# Comparison", "", "Numbers describe the pictures. They do not say which one is better.", "", "| Picture | Origin | Changed | Brightness | Contrast | Saturation | Warm minus cool | Frame time, median |", "|---|---|---|---|---|---|---|---|"]
    two = lambda v: "%.3f → %.3f" % tuple(v)
    for r in rows: T.append("| %s | not compared: %s | | | | | | |" % (r["shot"], r["why"]) if not r["compared"] else "| [%s](%s__compare.png) | %s | %.1f %% | %s | %s | %s | %s | %s |" % (r["shot"], r["shot"], ORIGIN[r["origin"]], 100 * r["changed_share"], *(two(r[k]) for k in ("brightness", "contrast", "saturation", "warm_minus_cool")), "%.2f → %.2f ms" % (r["benchmark_before"]["frame_ms"]["median"], r["benchmark_after"]["frame_ms"]["median"]) if r["speed_comparable"] else "not measured" if not (r["benchmark_before"] and r["benchmark_after"]) else "not comparable"))
    if only: T += ["", "Only in one of the folders: " + ", ".join(only)]
    with open(os.path.join(out, "comparison.md"), "w", encoding="utf-8", newline="\n") as f: f.write("\n".join(T) + "\n")
    return rows, only


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); q = p.add_subparsers(dest="do", required=True)
    c = q.add_parser("cameras"); c.add_argument("source"); c.add_argument("--map", required=True); c.add_argument("--out", required=True)
    c = q.add_parser("plan"); c.add_argument("cameras"); c.add_argument("--size", default="2560x1440"); c.add_argument("--state", default="before"); c.add_argument("--origin", default="unreal_editor"); c.add_argument("--out", required=True)
    c = q.add_parser("bench"); c.add_argument("profile"); c.add_argument("--shot", required=True); c = q.add_parser("check"); c.add_argument("folder"); c = q.add_parser("compare"); c.add_argument("before"); c.add_argument("after"); c.add_argument("--out", required=True); a = p.parse_args(argv)
    try:
        if a.do == "cameras": C = cameras(a.source, a.map); miss = test_cameras(C); save(a.out, C); print("%d cameras%s" % (len(C["cameras"]), "; still missing: " + ", ".join(miss) if miss else ""))
        if a.do == "plan": n, miss = plan(load(a.cameras), read_size(a.size), a.state, a.out, a.origin); print("%d records%s" % (n, "; no camera for: " + ", ".join(miss) if miss else ""))
        if a.do == "bench":
            d = load(a.shot)
            if d.get("schema") != "orra-shot/1": raise Wrong("not a record: " + a.shot)
            if not d["origin"].startswith("unreal"): raise Wrong("frame times belong to Unreal pictures only")
            d["benchmark"] = bench(a.profile); save(a.shot, d); print("frame time median %.2f ms over %d frames" % (d["benchmark"]["frame_ms"]["median"], d["benchmark"]["frames"]))
        if a.do == "check":
            R = check(a.folder)
            for n, e, t in R: print("   %s %s - %s" % ("FAIL" if e else "ok  ", n, "; ".join(e) or t))
            return int(any(e for _, e, _ in R))
        if a.do == "compare":
            rows, only = compare(a.before, a.after, a.out); print("%d pairs compared, %d refused, %d without partner" % (sum(r["compared"] for r in rows), sum(not r["compared"] for r in rows), len(only))); return int(bool(only) or not all(r["compared"] for r in rows))
    except (Wrong, OSError, json.JSONDecodeError) as e: print("STOP: %s" % e, file=sys.stderr); return 2
    return 0


if __name__ == "__main__": sys.exit(main())
