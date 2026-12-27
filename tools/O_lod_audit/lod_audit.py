#!/usr/bin/env python3
"""Tool O: what do the delivered meshes and textures cost, and what should Unreal do with them? Reads manifests, checksums and PNG headers only; changes nothing.

    python tools/O_lod_audit/lod_audit.py [Batch_0NN ...] [--out folder] [--height 1080] [--fov 90] [--seen 25]

Without batch names it reads every Batch_* folder beside tools/. Writes into --out (default tools/O_lod_audit/report):
  assets.csv        one row per mesh: triangles, size, Nanite advice, distances for reduced meshes, distance at which it may vanish, notes
  textures.csv      one row per different texture file: pixels, video memory, number of batches that carry a copy
  summary.json / summary.md    totals, categories, heaviest pieces, assumptions
These are numbers from Blender and arithmetic. They are NOT frame times: nothing here has run in Unreal."""
import argparse, collections, csv, hashlib, json, math, os, statistics as st, struct, sys

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
TRANSLUCENT = {"PaneGlass", "HarborGlass", "WaterFilm", "WaterSurface", "WaterfallSheet", "FallingWater", "DragonflyWing", "LampGlass"}
MASKED = {"FoliageAtlas", "GardenLeaf", "ReedBlade", "HarborWeed"}
BYTES_PX = {"BC": 1.0, "N": 1.0, "ORM": 1.0, "H": .5}            # block compression: BC7 colour and masks, BC5 normals, BC4 height
MIP = 4 / 3
# smallest share of the screen height that is still worth drawing: town pieces carry the skyline, small props do not
KEEP = {"Modular town architecture": .004, "Roofs, galleries and structure": .006, "Terrain and geological formations": .004, "Water, shore and wet ground": .006, "Trees and woody vegetation": .006,
        "Harbor and coastal structures": .006, "Lore, ruins and old infrastructure": .006, "Roads, pathways and circulation": .006, "Vehicles and travel scenery": .008}
KEEP_ELSE = .012


def base(slot):
    return slot[5:].split("_")[0] if slot.startswith("M_BM_") else slot


def png_size(path):
    with open(path, "rb") as f: h = f.read(24)
    if h[:8] != b"\x89PNG\r\n\x1a\n": raise ValueError(path + " is not a PNG file")
    return struct.unpack(">II", h[16:24])


def screen(height, fov):
    """Pixels per (metre / metre of distance): an object of size s at distance d is s / d * this many pixels high. fov = horizontal field of view at 16:9."""
    return height / (2 * math.tan(math.radians(fov) / 2) * 9 / 16)


def advise(a, px, two_px=4.0):
    """Distances from triangle size: half of the triangles face the camera; below two_px pixels per triangle a mesh without Nanite wastes work."""
    dim = a["dimensions_m"]; r = .5 * math.sqrt(sum(d * d for d in dim)); t = max(1, a["triangles"]); k = px * r * 2; area = math.pi / 4 * k * k                           # k = pixels high at 1 m
    d0 = math.sqrt(area / (t / 2) / two_px); keep = KEEP.get(a["category"], KEEP_ELSE); s = {base(x) for x in a["material_slots"]}
    return dict(radius_m=r, d0=d0, vanish=k / (keep * a["_h"]), translucent=sorted(s & TRANSLUCENT), masked=sorted(s & MASKED))


def nanite(a, v):
    if a["kind"] not in ("static_mesh",): return "not a static mesh"
    if a["triangles"] < 300: return "either way (few triangles)"
    if v["translucent"] and len(a["material_slots"]) == len(v["translucent"]): return "off (only glass or water)"
    if v["translucent"]: return "on, but move the glass or water faces into their own mesh"
    return "on, masked cards: keep area" if v["masked"] else "on"


def sums(batch):
    p = os.path.join(batch, "SHA256SUMS.txt"); out = {}
    if os.path.exists(p):
        for l in open(p, encoding="utf-8"):
            h, _, f = l.strip().partition("  "); out[f.lstrip("*")] = h
    return out


def audit(root, batches, height=1080, fov=90., seen=25.):
    px = screen(height, fov); rows, tex, geo, warn, slots = [], {}, collections.defaultdict(list), [], collections.defaultdict(set); copies = 0
    for b in batches:
        d = os.path.join(root, b); m = json.load(open(os.path.join(d, "manifest.json"), encoding="utf-8")); S = sums(d); T = os.path.join(d, "textures")
        for f in sorted(os.listdir(T)) if os.path.isdir(T) else []:
            if not f.endswith(".png"): continue
            w, h = png_size(os.path.join(T, f)); kind = f[:-4].rsplit("_", 1)[-1]; key = (f, S.get("textures/" + f) or hashlib.sha256(open(os.path.join(T, f), "rb").read()).hexdigest()); copies += 1
            e = tex.setdefault(key, dict(file=f, sha256=key[1], width=w, height=h, kind=kind, mib=w * h * BYTES_PX.get(kind, 1.) * MIP / 2 ** 20, batches=[])); e["batches"].append(b)
        for a in m["assets"]:
            a = dict(a, _h=height); v = advise(a, px); geo[a["geometry_sha256"]].append(b + "/" + a["name"]); [slots[x].add(b) for x in a["material_slots"]]; d0 = v["d0"]
            rows.append(dict(batch=b, name=a["name"], category=a["category"], role=a["role"], triangles=a["triangles"], size_m="%.2f x %.2f x %.2f" % tuple(a["dimensions_m"]), slots=len(a["material_slots"]), hulls=a["collision"].get("hulls", 0),
                nanite=nanite(a, v), lod1_m=round(2 * d0, 1), lod1_share="25 %", lod2_m=round(4 * d0, 1), lod2_share="6 %", vanish_m=round(v["vanish"]), px_per_triangle_at_seen=round((d0 / seen) ** 2 * 4, 2), masked=" ".join(v["masked"]), translucent=" ".join(v["translucent"])))
    by = collections.defaultdict(list); [by[r["category"]].append(r) for r in rows]
    for c, R in by.items():
        med = st.median(r["triangles"] for r in R)
        for r in R:
            n = [];  r["triangles"] > 5 * med and r["triangles"] > 40000 and n.append("%.0f times the median of its category" % (r["triangles"] / med)); r["slots"] > 12 and n.append("many materials"); r["hulls"] > 40 and n.append("many collision hulls")
            r["look_at"] = "; ".join(n)
    names = collections.defaultdict(set); [names[k[0]].add(k[1]) for k in tex]; clash = sorted(n for n, h in names.items() if len(h) > 1)
    if clash: warn.append("same texture name, different content: " + ", ".join(clash))
    dup = [v for v in geo.values() if len(v) > 1]
    cats = {c: dict(meshes=len(R), triangles_median=int(st.median(r["triangles"] for r in R)), triangles_max=max(r["triangles"] for r in R), slots_median=st.median(r["slots"] for r in R), nanite_off=sum(r["nanite"].startswith(("off", "either")) for r in R), split_glass=sum("own mesh" in r["nanite"] for r in R)) for c, R in sorted(by.items())}
    total = dict(batches=len(batches), meshes=len(rows), triangles=sum(r["triangles"] for r in rows), texture_files=copies, texture_files_different=len(tex), video_memory_mib_different=round(sum(e["mib"] for e in tex.values())),
        video_memory_mib_if_every_batch_brings_its_own=round(sum(e["mib"] * len(e["batches"]) for e in tex.values())), material_slots=len(slots), geometry_twice=len(dup))
    return rows, sorted(tex.values(), key=lambda e: (-e["mib"], e["file"])), dict(total=total, categories=cats, warnings=warn, same_geometry=dup, slots_shared=sorted(((len(v), k) for k, v in slots.items()), reverse=True)[:25],
        assumptions=dict(screen_height_px=height, horizontal_fov_deg=fov, pixels_per_triangle_limit=4, half_of_the_triangles_face_the_camera=True, bytes_per_pixel=BYTES_PX, mip_factor=1.333, vanish_below_share_of_screen_height=dict(KEEP, everything_else=KEEP_ELSE), seen_distance_m=seen))


def markdown(rows, tex, s):
    t = s["total"]; L = ["# LOD and performance audit", "", "Made by `tools/O_lod_audit/lod_audit.py` from manifests and file headers. **No frame time, no GPU number: nothing here has run in Unreal.**", "",
        f"* {t['meshes']:,} meshes in {t['batches']} batches, {t['triangles'] / 1e6:.1f} million triangles in all. Nobody loads all of it at once.",
        f"* **Textures:** the batches carry {t['texture_files']:,} texture files, but only **{t['texture_files_different']:,} are different**. Import each name once into one shared folder: about {t['video_memory_mib_different']:,} MiB of video memory if every one were loaded at full size, against {t['video_memory_mib_if_every_batch_brings_its_own']:,} MiB if every batch kept its own copies.",
        f"* **Materials:** {t['material_slots']} slot names in all, tinted ones included. The most shared: " + ", ".join(f"`{k}` ({n})" for n, k in s["slots_shared"][:8]) + " (number of batches).",
        f"* **Same geometry twice:** {t['geometry_twice']} groups." + (" " + "; ".join(" = ".join(g) for g in s["same_geometry"][:6]) if s["same_geometry"] else ""), ""] + [f"* **Warning:** {w}" for w in s["warnings"]]
    L += ["## By category", "", "| Category | Meshes | Triangles, median | Triangles, most | Slots, median | Nanite not needed | Split off the glass |", "|---|---|---|---|---|---|---|"] + [f"| {c} | {v['meshes']} | {v['triangles_median']:,} | {v['triangles_max']:,} | {v['slots_median']:g} | {v['nanite_off']} | {v['split_glass']} |" for c, v in s["categories"].items()]
    big = sorted(rows, key=lambda r: -r["triangles"])[:25]; L += ["", "## Heaviest pieces", "", "| Piece | Batch | Triangles | Slots | LOD1 (25 %) from | LOD2 (6 %) from |", "|---|---|---|---|---|---|"] + [f"| {r['name']} | {r['batch'][-3:]} | {r['triangles']:,} | {r['slots']} | {r['lod1_m']:g} m | {r['lod2_m']:g} m |" for r in big]
    look = [r for r in rows if r["look_at"]]; L += ["", f"## Look at these first ({len(look)})", "", "Not faults. They stand out in their category; a landmark may. `assets.csv` has all of them.", "", "| Piece | Why |", "|---|---|"] + [f"| {r['name']} | {r['look_at']} |" for r in sorted(look, key=lambda r: -r["triangles"])[:40]]
    A = s["assumptions"]; L += ["", "## How the distances are worked out", "", f"Screen {A['screen_height_px']} pixels high, {A['horizontal_fov_deg']:g} degrees wide. Half of the triangles face the camera. A reduced mesh starts where a triangle would shrink below {A['pixels_per_triangle_limit']} pixels: 25 % of the triangles at twice that distance, 6 % at four times. With Nanite you do not need these meshes; the numbers are for machines and platforms without it, and for skeletal meshes.",
        "`vanish_m` is where the piece becomes smaller than a share of the screen height (" + ", ".join(f"{k} {v:.1%}" for k, v in A["vanish_below_share_of_screen_height"].items()) + "). Use it as the first value of `Max Draw Distance` or of a cull distance volume, then look.", "Video memory assumes BC7 for colour and masks, BC5 for normals, BC4 for height, with mip maps. Streaming loads much less."]
    return "\n".join(L) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("batches", nargs="*"); p.add_argument("--root", default=ROOT); p.add_argument("--out", default=os.path.join(HERE, "report")); p.add_argument("--height", type=int, default=1080); p.add_argument("--fov", type=float, default=90.); p.add_argument("--seen", type=float, default=25.); a = p.parse_args(argv)
    B = [os.path.basename(b.rstrip("/")) for b in a.batches] or sorted(d for d in os.listdir(a.root) if d.startswith("Batch_") and os.path.exists(os.path.join(a.root, d, "manifest.json")))
    if not B: sys.exit("no batches found under " + a.root)
    rows, tex, s = audit(a.root, B, a.height, a.fov, a.seen); os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "assets.csv"), "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, list(rows[0])); w.writeheader(); w.writerows(rows)
    with open(os.path.join(a.out, "textures.csv"), "w", newline="", encoding="utf-8") as f: w = csv.writer(f); w.writerow(("file", "width", "height", "mib", "copies", "first_batch", "sha256")); w.writerows((e["file"], e["width"], e["height"], round(e["mib"], 2), len(e["batches"]), e["batches"][0], e["sha256"]) for e in tex)
    json.dump(s, open(os.path.join(a.out, "summary.json"), "w"), indent=1); open(os.path.join(a.out, "summary.md"), "w", encoding="utf-8").write(markdown(rows, tex, s)); t = s["total"]
    print(f"{t['meshes']} meshes, {t['texture_files_different']} different textures of {t['texture_files']} files, {t['video_memory_mib_different']} MiB; {len(s['warnings'])} warnings; report in {a.out}"); return 1 if s["warnings"] else 0


if __name__ == "__main__": sys.exit(main())
