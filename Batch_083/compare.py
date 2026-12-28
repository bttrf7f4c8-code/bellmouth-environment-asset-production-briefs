#!/usr/bin/env python3
"""Draws previews/_compare_<plant>.png: levels 0, 1 and 2 close by (upper row) and each lighter level beside level 0 at the size it has on a 1080 pixel screen where it takes over (lower row).

    python compare.py [0162,1195]"""
import json, os, sys
import numpy as np
ONLY = [q for q in (sys.argv[1] if len(sys.argv) > 1 else "").split(",") if q]; sys.argv = sys.argv[:1]
import calibrate as K
import bpy
from PIL import Image, ImageDraw, ImageFont
from leaf_lod import load, soup
G = K.G; P = {q["asset"]: q for q in json.load(open(f"{G.HERE}/lod_plan.json"))["plants"]}; K.DIRS = (300,); W, H = 480, 380; BG = np.array([196, 200, 208.])


def cell(q, w, h):
    """Picture on a plain ground, in the middle of a cell; smaller only if it does not fit."""
    q = q[0][::-1]; a = q[..., 3:]; im = Image.fromarray(np.uint8(np.clip(q[..., :3] * 255 * a + BG * (1 - a), 0, 255))); k = min(1., w / im.width, h / im.height)
    if k < 1: im = im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.LANCZOS)
    c = Image.new("RGB", (w, h), tuple(int(v) for v in BG)); c.paste(im, ((w - im.width) // 2, (h - im.height) // 2)); return c, k


F = ImageFont.load_default(15)
for batch, names in G.SOURCES.items():
    for k in names.split():
        if ONLY and not any(k.startswith(z) for z in ONLY): continue
        s, cam = K.scene(); s.cycles.samples = 40; bpy.data.worlds["w"].node_tree.nodes["Background"].inputs[1].default_value = .8; ob, p = [], P["ORRA-" + k]
        for f in [f"{G.ROOT}/{batch}/meshes/ORRA-{k}.fbx"] + [f"{G.HERE}/meshes/ORRA-{k}_LOD{i}.fbx" for i in (1, 2)]: a = load(f); ob.append((K.show("L%d" % len(ob), K.buf(a, [soup(a, np.array([G.leaf(z) for z in a["slots"]]))])), len(a["M"]))); (len(ob) == 1) and ob.__setitem__(0, ob[0] + (a["V"].min(0), a["V"].max(0)))
        lo, hi = ob[0][2:]; r = max(float(np.linalg.norm((hi - lo)[:2])) * 1.12 / W, float(hi[2] - lo[2]) * 1.12 / H); near = K.PX * r; S = Image.new("RGB", (3 * W, 2 * H + 52), "white"); d = ImageDraw.Draw(S)
        for i, o in enumerate(ob): c, _ = cell(K.shots(s, cam, o[0], lo, hi, near), W, H); S.paste(c, (i * W, 26)); d.text((i * W + 6, 5), "level %d: %s triangles, seen from %.0f m" % (i, format(o[1], ",").replace(",", " "), near), fill="black", font=F)
        for i, z in enumerate(p["levels"]):
            for j, o in enumerate((ob[0], ob[z["level"]])): w = 3 * W // 4; c, q = cell(K.shots(s, cam, o[0], lo, hi, z["from_m"]), w, H); x = (2 * i + j) * w; S.paste(c, (x, H + 52)); d.text((x + 6, H + 31), "level %d from %.0f m%s" % ((0, z["level"])[j], z["from_m"], "" if q == 1 else ", reduced"), fill="black", font=F)
        S.save(f"{G.HERE}/previews/_compare_{k}.png"); print("compare", k, flush=True)
