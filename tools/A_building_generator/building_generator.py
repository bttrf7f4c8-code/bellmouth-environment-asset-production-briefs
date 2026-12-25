#!/usr/bin/env python3
"""ORRA Tool A - parametric building generator for Bellmouth.

    python building_generator.py specs/house.json --out out_dir [--preview] [--textures DIR] [--detail 1.0]
    blender -b --factory-startup -P building_generator.py -- specs/house.json --out out_dir
or as a module:  from building_generator import build, load_spec, SpecError

One JSON spec -> one coherent building: render mesh, UCX collision that leaves doors and passages open, FBX, manifest entry.
Space: metres, Z up. x runs along the street, the front faces -Y (side "S"), z = 0 is the finished ground floor.
Openings are placed by u = distance from the left end of that side, seen from outside. See README.md for every spec key.
"""
import os, sys, json, copy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from orra_arch_roofs import *

TOOL_VERSION = "1.0.0"
class SpecError(ValueError): pass

MATS = dict(white=PLASTER, ochre=W_OCHRE, rose=W_ROSE, seagrey=W_GREY, rubble=RUBBLE, brick=BRICK, timber=TIMBER, blue=P_BLUE, red=P_RED, sage=P_SAGE, cream=P_CREAM, limestone=LIME)
OPENINGS = dict(door=(1.12, 2.24, 0.), double_door=(2.0, 2.5, 0.), window=(1.0, 1.30, .90), shopfront=(2.4, 2.15, .55), arch_open=(2.0, 2.7, 0.), opening=(1.05, 2.15, 0.), hatch=(1.2, 1.5, .1), oculus=(.8, .8, 1.0))
ROOFS, COVERS, SIDES = ("gable", "hip", "shed", "flat", "sawtooth"), ("clay", "slate", "shingle", "copper"), "SENW"
FEATURES = ("chimney", "gallery", "ext_stair", "inner_stair", "buttress", "hoist", "pent", "turret", "partition", "arcade", "sign", "tie_plates", "piles", "truss", "bench", "louver_vent", "columns", "staddles", "terrace")
WING_KEYS = {"name", "x", "y", "w", "d", "floors", "storey", "walls", "colors", "attach", "roof", "quoins", "jetty", "recess", "string", "ceiling", "omit", "plinth", "floor", "bays", "ground_floor_slab"}
SPEC_KEYS = {"name", "title", "seed", "enterable", "sun_direction", "ground", "wings", "openings", "features", "paint", "notes", "footprint", "_comment", "support", "view"}

def _need(c, m):
    if not c: raise SpecError(m)

def expand_footprint(sp):
    """Shorthand {"footprint": {"shape": "rect|L|courtyard", ...}} -> explicit wings."""
    f = sp.get("footprint")
    if not f or sp.get("wings"): return sp
    _need(isinstance(f, dict) and "shape" in f, "footprint needs a 'shape' (rect, L or courtyard)"); base = {k: v for k, v in f.items() if k in WING_KEYS - {"x", "y", "w", "d", "name", "attach"}}; W, D = f.get("w"), f.get("d"); _need(W and D, "footprint needs 'w' and 'd'"); t = f.get("wing", 5.)
    if f["shape"] == "rect": w = [dict(base, name="main", x=0, y=0, w=W, d=D)]
    elif f["shape"] == "L": w = [dict(base, name="main", x=0, y=0, w=W, d=t), dict(base, name="wing", x=W - t, y=t, w=t, d=D - t, attach=["S"])]
    elif f["shape"] == "courtyard": w = [dict(base, name="front", x=0, y=0, w=W, d=t), dict(base, name="back", x=0, y=D - t, w=W, d=t), dict(base, name="left", x=0, y=t, w=t, d=D - 2 * t, attach=["S", "N"]), dict(base, name="right", x=W - t, y=t, w=t, d=D - 2 * t, attach=["S", "N"])]
    else: raise SpecError(f"unknown footprint shape {f['shape']!r}; use rect, L or courtyard")
    if f["shape"] == "courtyard": _need(W > 2 * t + 2 and D > 2 * t + 2, "courtyard would be narrower than 2 m: enlarge w/d or reduce 'wing'")
    sp["wings"] = w; return sp

def load_spec(src):
    """Read, default and validate a spec. Raises SpecError with a message that says what to change."""
    sp = json.load(open(src, encoding="utf-8")) if isinstance(src, (str, os.PathLike)) else copy.deepcopy(src); _need(isinstance(sp, dict), "spec must be a JSON object"); bad = set(sp) - SPEC_KEYS; _need(not bad, f"unknown spec keys {sorted(bad)}"); sp = expand_footprint(sp)
    _need(sp.get("name"), "spec needs a 'name'"); _need(sp.get("wings"), "spec needs 'wings' or a 'footprint'"); sp.setdefault("seed", 1); sp.setdefault("enterable", True); sp.setdefault("ground", {}); sp.setdefault("openings", []); sp.setdefault("features", []); sp.setdefault("paint", "blue"); sp.setdefault("sun_direction", SUN.tolist()); g = sp["ground"]
    _need(len(sp["sun_direction"]) == 3 and np.linalg.norm(sp["sun_direction"]) > 1e-3, "sun_direction must be a non-zero [x,y,z] pointing towards the sun"); g.setdefault("front", -.15); g.setdefault("back", g["front"]); _need(max(g["front"], g["back"]) < 2.6 and min(g["front"], g["back"]) > -4, "ground heights must lie between -4 and +2.6 m of the ground floor"); names = {}
    for i, w in enumerate(sp["wings"]):
        bad = set(w) - WING_KEYS; _need(not bad, f"wing {i}: unknown keys {sorted(bad)}"); w.setdefault("name", f"wing{i}"); n = w["name"]; _need(n not in names, f"duplicate wing name {n!r}"); names[n] = w
        for k in "xywd": _need(isinstance(w.get(k), (int, float)), f"wing {n}: '{k}' must be a number")
        _need(w["w"] >= 1.8 and w["d"] >= 1.8, f"wing {n}: {w['w']} x {w['d']} m is too small to be a room (min 1.8 m)"); w.setdefault("floors", 1); w.setdefault("storey", 3.0); _need(1 <= w["floors"] <= 5, f"wing {n}: floors must be 1-5"); _need(2.4 <= w["storey"] <= 6, f"wing {n}: storey height {w['storey']} m is outside 2.4-6.0"); w.setdefault("walls", ["plaster"]); w.setdefault("colors", []); w.setdefault("attach", []); w.setdefault("omit", []); w.setdefault("quoins", True); w.setdefault("jetty", {}); w.setdefault("recess", {}); w.setdefault("roof", {}); w["walls"] = [w["walls"]] if isinstance(w["walls"], str) else w["walls"]
        for s in w["walls"]: _need(s in STYLES, f"wing {n}: unknown wall style {s!r}; use {sorted(STYLES)}")
        r = w["roof"]
        if r is not None: r.setdefault("style", "gable"); r.setdefault("cover", "clay"); r.setdefault("pitch_deg", 38); _need(r["style"] in ROOFS, f"wing {n}: unknown roof style {r['style']!r}; use {ROOFS}"); _need(r["cover"] in COVERS, f"wing {n}: unknown roof cover {r['cover']!r}; use {COVERS}"); _need(8 <= r["pitch_deg"] <= 62, f"wing {n}: roof pitch {r['pitch_deg']} deg is outside 8-62"); _need(not (r["cover"] == "clay" and r["pitch_deg"] < 18), f"wing {n}: clay tiles need at least 18 deg pitch (got {r['pitch_deg']}); use copper for low roofs")
    ws = sp["wings"]
    for i, a in enumerate(ws):
        for b_ in ws[i + 1:]: _need(min(a["x"] + a["w"], b_["x"] + b_["w"]) - max(a["x"], b_["x"]) < .01 or min(a["y"] + a["d"], b_["y"] + b_["d"]) - max(a["y"], b_["y"]) < .01, f"wings {a['name']} and {b_['name']} overlap in plan")
        for s in a["attach"]: _need(any(touches(a, s, b_) for b_ in ws if b_ is not a), f"wing {a['name']}: side {s} is marked attached but touches no other wing")
    ops = []
    for o in sp["openings"]:
        o = dict(o); _need(o.get("type") in OPENINGS, f"unknown opening type {o.get('type')!r}; use {sorted(OPENINGS)}"); dw, dh, ds = OPENINGS[o["type"]]; o.setdefault("w", dw); o.setdefault("h", dh); o.setdefault("sill", ds); o.setdefault("floor", 0); o.setdefault("wing", ws[0]["name"]); rp = o.pop("repeat", None); _need(o["wing"] in names, f"opening refers to unknown wing {o['wing']!r}"); _need(o.get("side") in SIDES and "u" in o, f"opening {o['type']} on {o['wing']} needs side (S/E/N/W) and u")
        for k in range(rp["n"] if rp else 1): q = dict(o); q["u"] = o["u"] + k * (rp["step"] if rp else 0); q["id"] = f"{q['wing']}.{q['side']}.f{q['floor']}.{q['type']}@{q['u']:.2f}"; ops.append(q)
    for o in ops:
        w = names[o["wing"]]; L = w["w"] if o["side"] in "SN" else w["d"]; _need(0 <= o["floor"] < w["floors"] or o["type"] in ("hatch", "oculus"), f"{o['id']}: wing {w['name']} has only {w['floors']} floor(s)"); _need(o["u"] >= .3 and o["u"] + o["w"] <= L - .3, f"{o['id']}: runs {o['u']:.2f}-{o['u'] + o['w']:.2f} m on a {L:.2f} m wall; keep 0.30 m clear at each corner")
        _need(o["side"] not in w["attach"], f"{o['id']}: side {o['side']} of {w['name']} is attached to another wing and has no wall")
        if o["type"] in ("door", "double_door", "opening", "arch_open"): fr_ = .10 if "door" in o["type"] else 0; hh = o["h"] - o.get("arch", 0) - (.05 if "door" in o["type"] else 0); _need(o["w"] - fr_ >= .95, f"{o['id']}: clear width {o['w'] - fr_:.2f} m is under the 0.95 m minimum"); _need(hh + (o.get("arch", 0) * .8 if o["type"] == "arch_open" else 0) >= 2.10, f"{o['id']}: clear height {hh:.2f} m is under the 2.10 m minimum")
        if o["type"] not in ("hatch", "oculus"): _need(o["sill"] + o["h"] <= w["storey"] - .20, f"{o['id']}: top at {o['sill'] + o['h']:.2f} m does not fit a {w['storey']:.2f} m storey with its floor structure"); _need(o.get("arch", 0) <= o["w"] / 2 + 1e-6, f"{o['id']}: arch rise {o.get('arch')} exceeds half the width (max {o['w'] / 2:.2f})")
    for i, a in enumerate(ops):
        for b_ in ops[i + 1:]:
            if (a["wing"], a["side"], a["floor"]) == (b_["wing"], b_["side"], b_["floor"]) and "hatch" not in (a["type"], b_["type"]) and "oculus" not in (a["type"], b_["type"]): gap = max(a["u"], b_["u"]) - min(a["u"] + a["w"], b_["u"] + b_["w"]); _need(gap >= .30, f"{a['id']} and {b_['id']} leave {gap:.2f} m of wall between them; need 0.30 m")
    for f in sp["features"]:
        _need(f.get("type") in FEATURES, f"unknown feature {f.get('type')!r}; use {FEATURES}"); f.setdefault("wing", ws[0]["name"]); _need(f["wing"] in names, f"feature {f['type']} refers to unknown wing {f['wing']!r}")
        if f["type"] == "inner_stair":
            w = names[f["wing"]]; _need(w["floors"] > 1 or f.get("top"), f"inner_stair in {w['name']}: only one floor"); n, tr, run = stair_dims(w["storey"], f.get("tread", .27)); sx, sy = (run, f.get("w", 1.0)) if f.get("dir", "+x")[1] == "x" else (f.get("w", 1.0), run); t = STYLES[w["walls"][0]][1]
            _need(f["x"] >= w["x"] + t - .01 and f["y"] >= w["y"] + t - .01 and f["x"] + sx <= w["x"] + w["w"] - t + .01 and f["y"] + sy <= w["y"] + w["d"] - t + .01, f"inner_stair in {w['name']}: a {run:.2f} m run at ({f['x']},{f['y']}) does not fit inside the walls"); _need(f.get("w", 1.0) >= .85, "inner_stair: width must be at least 0.85 m")
    sp["openings"] = ops; return sp

def touches(a, s, b):
    ax0, ax1, ay0, ay1, bx0, bx1, by0, by1 = a["x"], a["x"] + a["w"], a["y"], a["y"] + a["d"], b["x"], b["x"] + b["w"], b["y"], b["y"] + b["d"]; e = .02
    if s == "S": return abs(ay0 - by1) < e and min(ax1, bx1) - max(ax0, bx0) > .5
    if s == "N": return abs(ay1 - by0) < e and min(ax1, bx1) - max(ax0, bx0) > .5
    if s == "E": return abs(ax1 - bx0) < e and min(ay1, by1) - max(ay0, by0) > .5
    return abs(ax0 - bx1) < e and min(ay1, by1) - max(ay0, by0) > .5

def stair_dims(H, tread=.27, target=.175): n = int(round(H / target)); return n, tread, (n - 1) * tread
def side_frame(r, s): x0, x1, y0, y1 = r; O, d, L = dict(S=((x0, y0, 0), (0, -1, 0), x1 - x0), E=((x1, y0, 0), (1, 0, 0), y1 - y0), N=((x1, y1, 0), (0, 1, 0), x1 - x0), W=((x0, y1, 0), (-1, 0, 0), y1 - y0))[s]; return frame(O, d), L

def rect_at(w, k):
    x0, x1, y0, y1 = w["x"], w["x"] + w["w"], w["y"], w["y"] + w["d"]
    if k == 0: q = {s: -v for s, v in w["recess"].items()}
    else: q = {s: v * 1. for s, v in w["jetty"].items()}
    return (x0 - q.get("W", 0), x1 + q.get("E", 0), y0 - q.get("S", 0), y1 + q.get("N", 0))
def u_shift(w, k, s): b0, b1, b2, b3 = rect_at(dict(w, recess={}, jetty={}), 0); r = rect_at(w, k); return dict(S=r[0] - b0, E=r[2] - b2, N=b1 - r[1], W=b3 - r[3])[s]
_P, _N = dict(S="W", E="S", N="E", W="N"), dict(S="E", E="N", N="W", W="S")

def build(spec):
    """Spec (path, dict or validated spec) -> (Ctx, info). info carries floors, ridge heights, clear openings and hull count."""
    sp = load_spec(spec); ctx = Ctx(key_seed(sp["name"], sp["seed"]), sp["sun_direction"]); ent = sp["enterable"]; g = sp["ground"]; D_all = max(w["y"] + w["d"] for w in sp["wings"]); y00 = min(w["y"] for w in sp["wings"]); paint = MATS[sp["paint"]]
    gz = lambda x, y: g["front"] + (g["back"] - g["front"]) * float(np.clip((y - y00) / max(D_all - y00, .1), 0, 1)); base = min(g["front"], g["back"]) - .45; info = dict(name=sp["name"], enterable=ent, floors=[], ridges={}, walls=[], roofs={}, wings={w["name"]: w for w in sp["wings"]}); planes = {}; feats = lambda t, n=None: [f for f in sp["features"] if f["type"] == t and (n is None or f["wing"] == n)]
    on_piles = bool(feats("piles") or feats("staddles"))
    for wi, w in enumerate(sp["wings"]):
        nm, H, nf = w["name"], w["storey"], w["floors"]; uvo = tuple(np.random.default_rng(ctx.sd("uv")).random(2)); ze = nf * H; rt = rect_at(w, nf - 1); style = lambda k: w["walls"][min(k, len(w["walls"]) - 1)]; colr = lambda k: MATS[w["colors"][min(k, len(w["colors"]) - 1)]] if w["colors"] else None; tops = dict.fromkeys(SIDES)
        if w["roof"] is not None:
            against = None
            for s in w["attach"]:
                for o_, pls in planes.items():
                    ow = info["wings"][o_]
                    if touches(w, s, ow) and pls and abs(ow["floors"] * ow["storey"] - ze) < .6 and w["roof"]["style"] == "gable": against = [p for p in pls if p.u @ dict(S=(0, 1.), N=(0, -1.), E=(-1., 0), W=(1., 0))[s] < -.5]
            rs = dict(w["roof"]); rs.setdefault("open_rafters", ent and not w.get("ceiling", True)); tops, zr, pls = roof(ctx, *rt, ze, rs, tuple(w["attach"]), against, base + .45 if not on_piles else 0.); planes[nm] = pls; info["ridges"][nm] = zr; info["roofs"][nm] = dict(rect=rt, eave=ze, overhang={s: 0 if s in w["attach"] else rs.get("eave", .38) for s in SIDES})
        stairs = [dict(f) for f in feats("inner_stair", nm)]
        for f in stairs:
            n, tr, run = stair_dims(H, f.get("tread", .27)); sw = f.get("w", 1.0); d = f.get("dir", "+x"); x, y = f["x"], f["y"]; f["fr"] = {"+x": ((x, y), (1, 0, 0)), "-x": ((x + run, y + sw), (-1, 0, 0)), "+y": ((x + sw, y), (0, 1, 0)), "-y": ((x, y + run), (0, -1, 0))}[d]; f["dims"] = (n, tr, run, sw); a, c = 1.05, run
            f["hole"] = {"+x": (x + a, x + c, y, y + sw), "-x": (x + run - c, x + run - a, y, y + sw), "+y": (x, x + sw, y + a, y + c), "-y": (x, x + sw, y + run - c, y + run - a)}[d]
        for k in range(nf):
            r = rect_at(w, k); st = style(k); t = STYLES[st][1]; z0, z1 = k * H, (k + 1) * H; mat = colr(k)
            for s in SIDES:
                if s in w["attach"] or f"{s}{k}" in w["omit"] or s in w["omit"]: continue
                fr, L = side_frame(r, s); sh = u_shift(w, k, s); ops = []
                for o in sp["openings"]:
                    if (o["wing"], o["side"], o["floor"]) != (nm, s, k) or o["type"] in ("hatch", "oculus"): continue
                    o["x0"], o["x1"], o["z0"], o["z1"] = o["u"] - sh, o["u"] - sh + o["w"], z0 + o["sill"], z0 + o["sill"] + o["h"]; ops.append(o)
                il, ir = (0 if _P[s] in w["attach"] else t), (0 if _N[s] in w["attach"] else t); top = tops[s] if k == nf - 1 else None; xy = lambda u: (fr[0] + fr[1] @ np.array([u, 0, 0]))[:2]; gu = lambda u: gz(*xy(u)); corner = (True, True)
                wall(ctx, fr, L, z0, z1, st, ops, t, il, ir, inner=PLASTER if ent else None, mat=mat if st in ("plaster", "frame") else None, z_ground=gu(L / 2) if k == 0 else base, z_eave=ze if k == nf - 1 else 99., ztop=top, uvo=uvo, bays=w.get("bays", 2.), corner=corner, attic=not w.get("ceiling", True)); info["walls"].append(dict(wing=nm, side=s, floor=k, t=t, frame=fr, L=L, z=(z0, z1), ops=ops))
                sun = sunlit(ctx, fr); trim = {"rubble": "stone", "plaster": "stone", "brick": "brick", "frame": "none", "boards": "timber", "partition": "none"}[st]; off = -.03 if st in ("frame", "boards") else 0.
                for o in ops:
                    pm = MATS[o["paint"]] if "paint" in o else paint
                    if o["type"] != "opening": surround(ctx, fr, o, o.get("trim", trim))
                    if o["type"] == "window":
                        window(ctx, fr, o, pm, o.get("dep", .13 + .06 * (sun > .35)))
                        if not ent: dark_back(ctx, fr, o, .215)
                        sk = o.get("shutters", "auto"); sk = ("louver" if sun > .35 else "plank") if sk == "auto" else sk
                        if sk != "none": shutters(ctx, fr, o, sk, pm, .02 if st != "frame" else .015)
                        if o.get("hood", "auto") is True or (o.get("hood", "auto") == "auto" and sun > .35 and not o.get("arch")): hood(ctx, fr, o["x0"], o["x1"], o["z1"] + .34, o.get("hood_dep", .62))
                    elif o["type"] in ("door", "double_door"):
                        door(ctx, fr, o, t, MATS[o["leaf"]] if "leaf" in o else (P_RED if sp["paint"] != "red" else P_BLUE), enter=ent)
                    elif o["type"] == "shopfront":
                        o["base"] = max(gu(o["x0"]), base); shopfront(ctx, fr, o, pm)
                        if not ent: dark_back(ctx, fr, o, .215)
                    elif o["type"] in ("arch_open", "opening"): ctx.clear_box(o["id"], fr, o["x0"] + .03, o["x1"] - .03, o["z0"] + .02, o["z1"] - o.get("arch", 0) - .02, -t - .02, .3)
                    if k == 0 and o["type"] in ("door", "double_door", "arch_open") and not on_piles:   # doorstep(s) down to the local ground
                        hh = z0 + o["sill"] - gu((o["x0"] + o["x1"]) / 2); ns = max(1, int(round(hh / .165)))
                        for q in range(1, ns): zt = -hh * q / ns; bx(ctx.b, fr, o["x0"] - .18, o["x1"] + .18, -hh - .30, zt, -.02 if q == 1 else .30 * (q - 1) - .02, .30 * q + .04, LIME, ctx.sd("step"), hewn=True, step=.4, r=.016, moss=.25, grime=.55); ctx.hull(fr, o["x0"] - .18, o["x1"] + .18, -hh - .3, zt, 0, .30 * q + .04)
                if k == 0 and w.get("plinth", True) and not on_piles:
                    gaps = [(o["x0"] - .01, o["x1"] + .01) for o in ops if o["sill"] < .1]; tp = w["plinth"] if isinstance(w.get("plinth"), (int, float)) and not isinstance(w.get("plinth"), bool) else .30; lo = min(gu(0), gu(L)) - .40; e = (0. if _P[s] in w["attach"] else .045, 0. if _N[s] in w["attach"] else .045)
                    plinth(ctx, fr, L, tp, lo, gaps, ground=gu, ends=e); [bx(ctx.b, fr, a, c, lo, -.095, -.12, .035, LIME, ctx.sd("ut"), hewn=True, step=.5, moss=.2) for a, c in gaps]; ctx.hull(fr, 0, L, lo, 0, -t, .02)
            sides_on = [s for s in SIDES if s not in w["attach"] and s not in w["omit"] and f"{s}{k}" not in w["omit"]]
            if w["quoins"] and st in ("rubble", "plaster", "brick"):
                for s in SIDES:
                    if s in sides_on and _N[s] in sides_on: fr, L = side_frame(r, s); f2, _ = side_frame(r, _N[s]); c = (fr[0] + fr[1] @ np.array([L, 0, 0]))[:2]; lo = z0 + (.30 if k == 0 and w.get("plinth", True) and not on_piles else 0); lo = max(lo, math.ceil((gz(*c) + .28) / .30) * .30) if k == 0 else lo; quoins(ctx, c, -fr[1][:2, 0], f2[1][:2, 0], lo, z1, LIME if st != "brick" or w.get("quoins") == "stone" else LIME, moss=.35 * (1 - max(sunlit(ctx, fr), sunlit(ctx, f2))) if k == 0 else 0)
            if w.get("string") and k < nf - 1:
                for s in sides_on:
                    fr, L = side_frame(r, s); n = max(1, int(round(L / 1.1))); [bx(ctx.b, fr, L * i / n - (.05 if i == 0 else 0), L * (i + 1) / n - .005 + (.05 if i == n - 1 else 0), z1 - .13, z1 + .03, -.10, .055, LIME, ctx.sd("sc"), hewn=True, step=.6, r=.014, grime=.5, moss=.1) for i in range(n)]
            # floors
            ri = (r[0] + (0 if "W" in w["attach"] else t), r[1] - (0 if "E" in w["attach"] else t), r[2] + (0 if "S" in w["attach"] else t), r[3] - (0 if "N" in w["attach"] else t)); holes = [f["hole"] for f in stairs]
            if k == 0 and ent and w.get("ground_floor_slab", True):
                if on_piles or w.get("floor") == "boards": board_floor(ctx, *ri, 0., (), "x" if ri[1] - ri[0] > ri[3] - ri[2] else "y")
                else: flag_floor(ctx, *ri, 0.)
            if k == 0 and not ent: ctx.hbox(*r, base, .0)
            if k > 0 and ent:
                rr = rect_at(w, k - 1); q = (max(ri[0], rr[0] + t) if False else ri[0], ri[1], ri[2], ri[3]); board_floor(ctx, *q, z0, holes, "x" if q[1] - q[0] > q[3] - q[2] else "y")
                for f in stairs:
                    if f.get("rail", True): stair_guard(ctx, f, z0)
            info["floors"].append(dict(wing=nm, k=k, z=z0, inner=ri))
            for f in stairs:
                if (k < nf - 1 or f.get("top")) and ent: n, tr, run, sw = f["dims"]; (x, y), ud = f["fr"]; ud = np.array(ud, float); R = np.stack([ud, (0, 0, 1), np.cross(ud, (0, 0, 1))], 1); stair(ctx, (np.array([x, y, z0], float), R), sw, n - 1, H / n, tr, f.get("kind", "timber"), solid=False)
        if ent and w.get("ceiling", True) and w["roof"] is not None and w["roof"]["style"] in ("gable", "hip", "shed", "flat"):
            t = STYLES[style(nf - 1)][1]; board_floor(ctx, rt[0] + (0 if "W" in w["attach"] else t), rt[1] - (0 if "E" in w["attach"] else t), rt[2] + (0 if "S" in w["attach"] else t), rt[3] - (0 if "N" in w["attach"] else t), ze - .02, hull=w["roof"]["style"] != "flat")
        if w["roof"] is None and ent:                                # stackable storey: closed by the next floor's boards and a levelled wall head
            t = STYLES[style(nf - 1)][1]; tp_ = [f for f in stairs if f.get("top")]; board_floor(ctx, rt[0] + t, rt[1] - t, rt[2] + t, rt[3] - t, ze, [f["hole"] for f in tp_]); [stair_guard(ctx, f, ze) for f in tp_ if f.get("rail", True)]
            for s in SIDES: fr, L = side_frame(rt, s); a, c = (0, L) if s in "SN" else (t, L - t); bx(ctx.b, fr, a, c, ze - .03, ze - .001, -t, .0, LIME, ctx.sd("cap"), r=.004, grime=.5)
        if not ent and any(w["recess"].values()):
            for s, dep in w["recess"].items(): r_ = rect_at(dict(w, recess={}, jetty={}), 0); board_floor(ctx, *dict(S=(r_[0], r_[1], r_[2], r_[2] + dep), N=(r_[0], r_[1], r_[3] - dep, r_[3]), E=(r_[1] - dep, r_[1], r_[2], r_[3]), W=(r_[0], r_[0] + dep, r_[2], r_[3]))[s], H)
        if any(w["jetty"].values()):
            for s, j in w["jetty"].items():                      # jetty: carried joist ends and brackets under the projecting floor
                fr, L = side_frame(rect_at(w, 0), s); fj, Lj = side_frame(rect_at(w, 1), s); board_floor(ctx, *jetty_strip(w, s, j), H, joists=False, hull=False)
                for i in range(int(L / .55) + 1): u = .1 + (L - .2) * i / int(L / .55); bx(ctx.b, fr, u - .05, u + .05, H - .20, H - .03, -.05, j - .01, TIMBER, ctx.sd("jj"), "w", r=.010)
                for u in np.linspace(.12, L - .12, max(2, int(round(L / 2)) + 1)): O, R = fr; strut(ctx.b, R @ np.array([u, H - .75, .0]) + O, R @ np.array([u, H - .20, j * .85]) + O, .11, .12, TIMBER, ctx.sd("jb"), up=R[:, 0], r=.012, jit=.003)
    for o in sp["openings"]:
        if o["type"] in ("hatch", "oculus"): blind_opening(ctx, sp, info["wings"][o["wing"]], o, paint)
    for f in sp["features"]: feature(ctx, sp, info, f, gz, base, paint)
    info["gz"] = gz; info["base"] = base; info["openings"] = sp["openings"]; info["spec"] = sp; return ctx, info

def jetty_strip(w, s, j): r0, r1 = rect_at(w, 0), rect_at(w, 1); return dict(S=(r1[0], r1[1], r1[2], r0[2]), N=(r1[0], r1[1], r0[3], r1[3]), E=(r0[1], r1[1], r1[2], r1[3]), W=(r1[0], r0[0], r1[2], r1[3]))[s]

def stair_guard(ctx, f, z):
    """Rail along the open long side and the head of a stair opening."""
    x0, x1, y0, y1 = f["hole"]; ax = f.get("dir", "+x")[1]; side = f.get("open", "+"); start = f.get("dir", "+x")[0] == "+"
    if ax == "x": y = y1 + .06 if side == "+" else y0 - .06; xs = x0 if start else x1; railing(ctx, (x0, y, z), (x1, y, z), .95, "baluster"); railing(ctx, (xs, y0 + .02, z), (xs, y1, z), .95, "baluster", posts=False)
    else: x = x1 + .06 if side == "+" else x0 - .06; ys = y0 if start else y1; railing(ctx, (x, y0, z), (x, y1, z), .95, "baluster"); railing(ctx, (x0 + .02, ys, z), (x1, ys, z), .95, "baluster", posts=False)

def blind_opening(ctx, sp, w, o, paint):
    """Loft hatch or round light mounted on the face of a gable (attic stays closed)."""
    fr, L = side_frame(rect_at(w, w["floors"] - 1), o["side"]); H = w["storey"]; sh = u_shift(w, w["floors"] - 1, o["side"]); u0, u1 = o["u"] - sh, o["u"] - sh + o["w"]; v0 = o["floor"] * H + o["sill"]; v1 = v0 + o["h"]; pm = MATS[o["paint"]] if "paint" in o else paint; b = ctx.b
    if o["type"] == "hatch":
        for a, c, d, e, gr in ((u0 - .12, u0, v0 - .02, v1 + .02, "v"), (u1, u1 + .12, v0 - .02, v1 + .02, "v"), (u0 - .16, u1 + .16, v1, v1 + .14, "u"), (u0 - .16, u1 + .16, v0 - .12, v0, "u")): bx(b, fr, a, c, d, e, -.04, .055 if gr == "v" else .07, TIMBER, ctx.sd("hf"), gr, r=.008, grime=.5)
        O, R = fr; W = (u1 - u0) / 2
        for mir in (False, True): f = rfr(fr, u1 - .002 if mir else u0 + .002, v0 + .005, .03, 0, mir); leaf(ctx, f, W - .004, v1 - v0 - .01, "plank", pm, .04); iron_hinges(b, f, W, v1 - v0, ctx.sd("hh"), -1 if mir else 1, .04)
    else:
        c, r_ = np.array([(u0 + u1) / 2, (v0 + v1) / 2]), o["w"] / 2; n = 12
        for k in range(n): a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n; q = np.array([c + rr * np.array([math.cos(t), math.sin(t)]) for rr, t in ((r_ - .01, a1), (r_ - .01, a0), (r_ + .19, a0), (r_ + .19, a1))]); q = q if poly_area(q) > 0 else q[::-1]; stone(b, inset_poly(q, .004), fr, .045, .12, LIME, ctx.sd("oc"), .06, rr=.014, dome=.003, amp=.003, corner=.012, back=False, grime=.5)
        t = np.linspace(0, 2 * math.pi, 24, endpoint=False); prism(b, np.stack([c[0] + r_ * np.cos(t), c[1] + r_ * np.sin(t)], 1), (fr[0] + fr[1][:, 2] * .012, fr[1]), .008, GLASS, 1, back=False)
        for q in range(4): a = math.pi * q / 4; O, R = fr; d = np.array([math.cos(a), math.sin(a)]) * (r_ - .005); strut(b, R @ np.array([*(c - d), .022]) + O, R @ np.array([*(c + d), .022]) + O, .02, .03, pm, ctx.sd("ob"), up=R[:, 2], r=0)

def feature(ctx, sp, info, f, gz, base, paint):
    b, w, T = ctx.b, info["wings"][f["wing"]], f["type"]; H = w["storey"]; r0 = rect_at(dict(w, recess={}, jetty={}), 0); pm = MATS[f["paint"]] if "paint" in f else paint
    fr, L = side_frame(r0, f["side"]) if "side" in f else (None, 0); P = (lambda u, v, q: fr[1] @ np.array([u, v, q]) + fr[0]) if fr is not None else None
    if T == "chimney": chimney(ctx, f["x"], f["y"], f.get("z0", 0. if sp["enterable"] else w["floors"] * H - .3), info["ridges"][w["name"]] + f.get("over", .75), f.get("w", .62), f.get("d", .50), MATS[f.get("mat", "rubble")], f.get("pots", 2))
    elif T == "gallery":
        z = f["floor"] * H + f.get("dz", 0); g = min(gz(*P(f["u0"], 0, f["dep"])[:2]), gz(*P(f["u1"], 0, f["dep"])[:2])); gallery(ctx, fr, f["u0"], f["u1"], z, f["dep"], None if f.get("brackets") else f.get("z_to", g), f.get("rail", "baluster"), f.get("gaps", ()), f.get("roofed", 0.), f.get("bays", 2.), f.get("ends", (True, True)), f.get("brackets", False), f.get("screen", ()))
    elif T == "ext_stair":
        z1 = f["to_floor"] * H; u = f["u0"]; W = f.get("w", 1.1); sg = 1 if f.get("dir", "+") == "+" else -1; tr = f.get("tread", .28); zg = gz(*P(u, 0, W / 2)[:2]); n = int(round((z1 - zg) / .175)); rise = (z1 - zg) / n; run = (n - 1) * tr; O, R = fr; gap = f.get("gap", .05); kd = f.get("kind", "stone")
        f2 = (P(u, zg, W + gap), R) if sg > 0 else (P(u, zg, gap), R @ np.diag([-1, 1, -1.])); stair(ctx, f2, W, n - 1, rise, tr, kd, True, rail=["out" if sg > 0 else "in"]); u2 = u + sg * run; a, c = sorted((u2, u2 + sg * f.get("landing", 1.3))); gt = gz(*P((a + c) / 2, 0, W / 2)[:2]); info.setdefault("stairs", []).append(dict(rise=rise, tread=tr, run=run, u=(min(u, a), max(u, c)), side=f["side"], wing=w["name"]))
        if kd == "stone": bx(b, fr, a, c, gt - .4, z1 - .16, .0, W + gap, RUBBLE, ctx.sd("lb"), r=.01, grime=.5, moss=.1); [bx(b, fr, a + (c - a) * i / 2 - .02, a + (c - a) * (i + 1) / 2 + .015, z1 - .16, z1, -.01, W + gap + .04, LIME, ctx.sd("lt"), hewn=True, step=.4, r=.016) for i in range(2)]; ctx.hull(fr, a, c, gt - .4, z1, 0, W + gap); far = c if sg > 0 else a; railing(ctx, P(a, z1, W + gap - .06), P(c, z1, W + gap - .06), 1.0, "baluster"); railing(ctx, P(far - sg * .05, z1, .02), P(far - sg * .05, z1, W + gap - .06), 1.0, "baluster", posts=False)
        else: gallery(ctx, fr, a, c, z1, W + gap, gt, "baluster", (), ends=(sg < 0, sg > 0), bays=1.3)
    elif T == "buttress":
        for u in f["at"]:
            h, dp, bw = f.get("h", 2.4), f.get("dep", .50), f.get("w", .55); g = gz(*P(u, 0, dp)[:2]); bx(b, fr, u - bw / 2 - .05, u + bw / 2 + .05, g - .4, g + .45, -.05, dp + .06, LIME, ctx.sd("bp"), hewn=True, step=.35, r=.018, moss=.3, grime=.6); nb = max(2, int((h - .45) / .34))
            for i in range(nb): z0, z1 = g + .45 + (h - .45) * i / nb, g + .45 + (h - .45) * (i + 1) / nb; d2 = dp * (1 - .12 * i / nb); bx(b, fr, u - bw / 2 + .01 * (i % 2), u + bw / 2 - .01 * (i % 2), z0 + .003, z1 - .003, -.05, d2, LIME, ctx.sd("bb"), hewn=True, step=.3, r=.014, moss=.2 if i == 0 else .05, grime=.5)
            O, R = fr; c = np.array([(0, g + h), (dp * .86, g + h), (0, g + h + .55)]); W_ = R @ np.stack([(0, 0, 1), (0, 1, 0), (-1, 0, 0)], 1); prism(b, c, (P(u - bw / 2 - .04, 0, 0), W_), -(bw + .08) if False else bw + .08, LIME, ctx.sd("bc"), grime=.4) if False else [bx(b, (P(u, g + h, dp * .90), R @ rot("x", -math.atan2(.55, dp * .9))), -bw / 2 - .05, bw / 2 + .05, -.02, math.hypot(.55, dp * .9) + .02, -.14, .0, LIME, ctx.sd("bc"), "u", hewn=True, step=.35, r=.014, grime=.45)]; ctx.hull(fr, u - bw / 2, u + bw / 2, g - .4, g + h, 0, dp)
    elif T == "hoist":
        u, z, d = f["u"], f["z"], f.get("dep", 1.05); bx(b, fr, u - .08, u + .08, z - .10, z + .10, -.10, d, TIMBER, ctx.sd("ho"), "w", r=.012, grime=.5); strut(b, P(u, z - .75, .02), P(u, z - .08, d * .62), .09, .11, TIMBER, ctx.sd("hk"), up=fr[1][:, 0], r=.01); c = P(u, z - .24, d - .16); O, R = fr
        tube(b, [c + R @ np.array([0, .10 * math.sin(t), .10 * math.cos(t)]) for t in np.linspace(0, 2 * math.pi, 16, endpoint=False)], .022, IRON, 6, ctx.sd("pw"), closed=True); bx(b, fr, u - .035, u - .022, z - .30, z - .08, d - .20, d - .12, IRON, 1, "v", r=.002); bx(b, fr, u + .022, u + .035, z - .30, z - .08, d - .20, d - .12, IRON, 2, "v", r=.002); tube(b, [P(u, zz, d - .06) for zz in np.linspace(z - .24, f.get("rope_to", z - 2.2), 8)], .012, ROPE, 6, ctx.sd("rp")); hz = f.get("rope_to", z - 2.2); tube(b, [P(u + .05 * math.sin(t), hz - .05 - .05 * (1 - math.cos(t)) + .05, d - .06) for t in np.linspace(0, 4.4, 9)], .010, IRON, 6, ctx.sd("hk2"))
    elif T == "pent":
        z, d, u0, u1 = f["z"], f.get("dep", 1.1), f["u0"], f["u1"]; O, R = fr; pt = math.radians(f.get("pitch_deg", 24)); e = R[:2, 0]; up = -R[:2, 2]; pl = Plane(np.r_[(O + R @ np.array([u0, 0, d]))[:2], z], e, up, math.tan(pt)); pp = [P(u0, 0, d)[:2], P(u1, 0, d)[:2], P(u1, 0, 0)[:2], P(u0, 0, 0)[:2]]; lay_plane(ctx, pl, pp, f.get("cover", "clay"), tails=d / math.cos(pt) - .05); bx(b, fr, u0 + .02, u1 - .02, z - .06, z + .09, d - .16, d - .05, TIMBER, ctx.sd("pp"), r=.008); zt = z + d * math.tan(pt); bx(b, fr, u0, u1, zt + .05, zt + .16, -.01, .05, COPPER, ctx.sd("pf"), r=.004)
        for u in (np.linspace(u0 + .12, u1 - .12, f.get("brackets", max(2, int(round((u1 - u0) / 2.2)) + 1)))):
            if f.get("posts"): bx(b, fr, u - .07, u + .07, gz(*P(u, 0, d)[:2]) - .05, z - .05, d - .18, d - .04, TIMBER, ctx.sd("pq"), "v", r=.012); ctx.hull(fr, u - .07, u + .07, gz(*P(u, 0, d)[:2]), z, d - .18, d - .04)
            else: strut(b, P(u, z - .55, .03), P(u, z - .02, d - .16), .08, .10, TIMBER, ctx.sd("pb"), up=R[:, 0], r=.01); bx(b, fr, u - .05, u + .05, z - .70, zt, -.01, .06, TIMBER, ctx.sd("pc"), "v", r=.008)
    elif T == "turret":
        x, y, s_, h = f["x"], f["y"], f.get("size", 1.5), f.get("h", 1.7); zr = info["ridges"][w["name"]]; z0 = zr - f.get("sink", s_ / 2 * math.tan(math.radians(w["roof"]["pitch_deg"])) + .1); z1 = zr + h; r = (x - s_ / 2, x + s_ / 2, y - s_ / 2, y + s_ / 2)
        for s in SIDES:
            q, l = side_frame(r, s); zb = zr + .35; bx(b, q, -.02, l + .02, z0, zb, -.06, .02, COPPER, ctx.sd("tb"), r=.006); bx(b, q, -.05, l + .05, zb, zb + .09, -.08, .06, TIMBER, ctx.sd("ts"), r=.008); [bx(b, q, a, a + .11, zb + .08, z1, -.11, .0, TIMBER, ctx.sd("tp"), "v", r=.008) for a in (0, l - .11)]; bx(b, q, 0, l, z1 - .14, z1, -.10, .02, TIMBER, ctx.sd("tt"), r=.008)
            if f.get("louvers", True): n = int((z1 - zb - .24) / .11); [box(b, (l - .20, .13, .014), q[1] @ np.array([l / 2, zb + .15 + .11 * i, -.06]) + q[0], q[1] @ rot("x", math.radians(42)), pm, ctx.sd("tl"), r=0) for i in range(n)]
        roof(ctx, *r, z1, dict(style="hip", cover=f.get("cover", "copper"), pitch_deg=f.get("pitch_deg", 48), eave=.16, gutters=False)); ctx.hbox(*r, z0, z1)
        if f.get("bell"): bell(ctx, x, y, z1 - .25, .30)
    elif T == "partition":
        k, t = f.get("floor", 0), .12; ri = next(q for q in info["floors"] if q["wing"] == w["name"] and q["k"] == k)["inner"]; fp, Lp = (frame((f["at"] + t / 2, ri[2], 0), (1, 0, 0)), ri[3] - ri[2]) if f["axis"] == "y" else (frame((ri[0], f["at"] - t / 2, 0), (0, -1, 0)), ri[1] - ri[0]); o = dict(type="opening", x0=f["door_at"], x1=f["door_at"] + f.get("door_w", 1.05), z0=k * H, z1=k * H + 2.15); _need(f["door_at"] >= 0 and o["x1"] <= Lp, f"partition door at {f['door_at']} does not fit a {Lp:.2f} m partition")
        wall(ctx, fp, Lp, k * H, (k + 1) * H - .20, "partition", [o], t); [bx(b, fp, a, c, k * H, k * H + 2.15 + .07, -t - .02, .02, TIMBER, ctx.sd("pj"), "v", r=.005) for a, c in ((o["x0"] - .07, o["x0"] + .015), (o["x1"] - .015, o["x1"] + .07))]; bx(b, fp, o["x0"] - .07, o["x1"] + .07, k * H + 2.135, k * H + 2.22, -t - .02, .02, TIMBER, ctx.sd("pj"), r=.005); ctx.clear_box("partition", fp, o["x0"] + .02, o["x1"] - .02, k * H + .02, k * H + 2.12, -t - .1, .1)
    elif T == "arcade":                                    # open arches on the street line under a recessed ground floor
        s, dep = f["side"], w["recess"].get(f["side"], 0); _need(dep >= 1.2, f"arcade on {w['name']}.{s}: set wing.recess.{s} to at least 1.2 m"); n = f["n"]; pw = f.get("pier", .55); aw = (L - pw * (n + 1)) / n; _need(aw >= 1.2, f"arcade on {w['name']}: {n} arches of {aw:.2f} m are under the 1.2 m passage minimum"); top = f.get("h", H - .35); rise = min(f.get("arch", aw / 2), aw / 2); st = w["walls"][0]; tt = .42; ops = [dict(type="arch_open", x0=pw + i * (aw + pw), x1=pw + i * (aw + pw) + aw, z0=0., z1=top, arch=rise, id=f"arcade.{i}") for i in range(n)]
        wall(ctx, fr, L, 0, H, st, ops, tt, inner=STYLES[st][0], z_ground=gz(*P(L / 2, 0, 0)[:2]), trim_rev=LIME)
        for o in ops: surround(ctx, fr, o, "stone"); ctx.clear_box(o["id"], fr, o["x0"] + .03, o["x1"] - .03, .02, top - rise - .02, -tt - .02, .3)
        lo = base; g0 = gz(*P(L / 2, 0, 0)[:2])
        for i in range(n + 1): a = i * (aw + pw); bx(b, fr, a - .04, a + pw + .04, lo, .32, -tt - .04, .05, LIME, ctx.sd("ap"), hewn=True, step=.4, r=.018, moss=.25, grime=.55)
        for s2, uu in ((_P[s], "end"), (_N[s], "start")):
            q, l = side_frame(r0, s2); a0, a1 = (l - dep, l) if uu == "end" else (0, dep); f3 = (q[0] + q[1] @ np.array([a0, 0, 0]), q[1]); oo = [dict(type="arch_open", x0=(.42 if uu == "start" else .10), x1=dep - (.10 if uu == "start" else .42), z0=0., z1=min(top, 2.3 + .4), arch=min(.4, (dep - .52) / 2), id=f"arcade.{s2}")] if dep >= 1.75 and f.get("ends", "open") == "open" else []
            wall(ctx, f3, dep, 0, H, st, oo, .30, inner=STYLES[st][0], z_ground=g0, trim_rev=LIME); [surround(ctx, f3, o, "stone") if not o.get("x") else 0 for o in [dict(o, no_jambs=True) for o in oo]]; [ctx.clear_box(o["id"], f3, o["x0"] + .03, o["x1"] - .03, .02, 2.1, -.32, .3) for o in oo]
        x = {"S": (r0[0], r0[1], r0[2], r0[2] + dep), "N": (r0[0], r0[1], r0[3] - dep, r0[3]), "E": (r0[1] - dep, r0[1], r0[2], r0[3]), "W": (r0[0], r0[0] + dep, r0[2], r0[3])}[s]; flag_floor(ctx, *x, 0., .70); bx(b, fr, -.03, L + .03, base, -.02, -.5, .06, LIME, ctx.sd("ab"), hewn=True, step=.6, r=.02, moss=.3)
        if w["floors"] > 1: q = side_frame(r0, s); [bx(b, q[0], u - .07, u + .07, H - .42, H - .20, -dep, -.10, TIMBER, ctx.sd("ax"), "w", r=.01) for u in np.linspace(pw / 2, L - pw / 2, n + 1)]
    elif T == "sign":
        u, z = f["u"], f["z"]; tube(b, [P(u, z, .0), P(u, z, .45), P(u, z, .95)], .014, IRON, 7, ctx.sd("sg")); tube(b, [P(u, z - .42 + .42 * math.sin(t), .02 + .62 * (1 - math.cos(t))) for t in np.linspace(0, math.pi / 2, 9)], .010, IRON, 6, ctx.sd("sg")); q = (P(u, z - .68, .22), fr[1] @ np.stack([(0, 0, 1), (0, 1, 0), (-1, 0, 0)], 1)); bx(b, q, 0, .66, 0, .56, -.02, .02, P_CREAM, ctx.sd("sb"), r=.006, shade=.6); [bx(b, q, a, c, d, e, -.028, .028, pm, ctx.sd("sf"), g_, r=.004) for a, c, d, e, g_ in ((-.02, .04, -.02, .58, "v"), (.62, .68, -.02, .58, "v"), (.04, .62, -.02, .04, "u"), (.04, .62, .52, .58, "u"))]; [tube(b, [P(u, z - .10, .32 + d), P(u, z, .32 + d)], .006, IRON, 5, ctx.sd("sh")) for d in (0, .46)]
    elif T == "tie_plates":
        for u in f["at"]:
            for a in (math.pi / 4, -math.pi / 4): O, R = fr; d = np.array([math.cos(a), math.sin(a)]) * .24; strut(b, R @ np.array([u - d[0], f["z"] - d[1], .018]) + O, R @ np.array([u + d[0], f["z"] + d[1], .018]) + O, .06, .022, IRON, ctx.sd("tp"), up=R[:, 2], r=.004, grime=.7)
            c = P(u, f["z"], .035); blob(b, c, (.04, .04, .04), IRON, ctx.sd("tn"), 2, amp=.05)
    elif T == "piles": e = f.get("inset", .35); piles(ctx, r0[0] + e - f.get("out_w", 0), r0[1] - e + f.get("out_e", 0), r0[2] + e - f.get("out_s", 0), r0[3] - e + f.get("out_n", 0), -.20, f.get("bottom", -3.0), f["nx"], f["ny"], f.get("rad", .14), water=f.get("water"))
    elif T == "truss":
        ze = w["floors"] * H; ax = f.get("axis", "x"); t = STYLES[w["walls"][-1]][1]; rs = w["roof"]; run = ((r0[1] - r0[0]) if ax == "x" else (r0[3] - r0[2])); rise = run / 2 * math.tan(math.radians(rs["pitch_deg"]))
        for q in f["at"]: truss(ctx, *(((r0[0] + .05, q), (r0[1] - .05, q)) if ax == "x" else ((q, r0[2] + .05), (q, r0[3] - .05))), ze - f.get("drop", .0) - .02, rise - .16, f.get("sect", .17))
    elif T == "columns":                                     # interior posts with longitudinal beams under each upper floor
        ri = next(q for q in info["floors"] if q["wing"] == w["name"] and q["k"] == 0)["inner"]; al = f.get("along", "y") == "y"
        for k in range(f.get("floors", w["floors"])):
            zc = (k + 1) * H - .20 if k < w["floors"] - 1 or w.get("ceiling", True) else (k + 1) * H - .05
            for y in f["ys"]:
                for x in f["xs"]:
                    box(b, (zc - .24 - k * H, .22, .22), (x, y, (k * H + zc - .24) / 2), np.stack([(0, 0, 1), (1, 0, 0), (0, 1, 0)], 1).astype(float), TIMBER, ctx.sd("col"), r=.018, jit=.004, grime=.5); ctx.hbox(x - .11, x + .11, y - .11, y + .11, k * H, zc)
                    if k == 0: hew(b, (.40, .40, .16), (x, y, k * H + .06), I3, LIME, ctx.sd("cb"))
                    for s in (-1, 1): d = np.array([0, s, 0]) if al else np.array([s, 0, 0]); strut(b, np.array([x, y, zc - .85]) + d * .06, np.array([x, y, zc - .26]) + d * .68, .11, .12, TIMBER, ctx.sd("ck"), up=(1, 0, 0) if al else (0, 1, 0), r=.01)
            for q in (f["xs"] if al else f["ys"]): p0, p1 = ((q, ri[2] - .1, zc - .12), (q, ri[3] + .1, zc - .12)) if al else ((ri[0] - .1, q, zc - .12), (ri[1] + .1, q, zc - .12)); strut(b, p0, p1, .22, .24, TIMBER, ctx.sd("cm"), r=.014, jit=.004)
    elif T == "staddles":                                    # mushroom stones keep rats and damp out of the store
        for x in np.linspace(r0[0] + .4, r0[1] - .4, f["nx"]):
            for y in np.linspace(r0[2] + .4, r0[3] - .4, f["ny"]):
                g = gz(x, y); top = -.42; zz = [g - .3, g + .02, top - .16, top - .15, top - .06, top]; tube(b, [(x, y, z) for z in zz], np.array([.26, .23, .15, .30, .33, .16]), LIME, 12, ctx.sd("sd"), amp=.012, freq=4, grime=.5, moss=.18); ctx.hbox(x - .22, x + .22, y - .22, y + .22, g - .3, top)
            strut(b, (x, r0[2] - .06, -.32), (x, r0[3] + .06, -.32), .22, .22, TIMBER, ctx.sd("sb"), r=.014, jit=.004, grime=.5)
    elif T == "terrace":                                     # retained terrace against one side of the house
        u0, u1, d, z = f["u0"], f["u1"], f["dep"], f.get("z", -.15); O, R = fr; lo = base; q = (P(u0, 0, d), R); wf = damp(ctx, q, gz(*P(u0, 0, d)[:2]), 99.); surf(ctx, q, 0, u1 - u0, lo, z - .10, [], RUBBLE, .016, .3, wf)
        for o_, out in ((P(u0, 0, 0), -1), (P(u1, 0, d), 1)): surf(ctx, frame(o_, R[:, 0] * out), 0, d, lo, z - .10, [], RUBBLE, .016, .3, wf)
        n = max(2, int(round((u1 - u0) / .8))); [bx(b, fr, u0 + (u1 - u0) * i / n - (.05 if i == 0 else 0), u0 + (u1 - u0) * (i + 1) / n - .006 + (.05 if i == n - 1 else 0), z - .12, z + .004, d - .34, d + .05, LIME, ctx.sd("tc"), hewn=True, r=.018, moss=.2) for i in range(n)]
        m = max(1, int(round((d - .34) / .8))); [bx(b, fr, a, c, z - .12, z + .004, (d - .34) * i / m, (d - .34) * (i + 1) / m - .006, LIME, ctx.sd("tc"), hewn=True, r=.018, moss=.2) for i in range(m) for a, c in ((u0 - .05, u0 + .30), (u1 - .30, u1 + .05))]
        x = sorted([P(u0 + .30, 0, 0)[0], P(u1 - .30, 0, d - .34)[0]]); y = sorted([P(u0 + .30, 0, 0)[1], P(u1 - .30, 0, d - .34)[1]]); flag_floor(ctx, *x, *y, z, .60, hull=False, moss=.2); ctx.hull(fr, u0, u1, lo, z, 0, d)
    elif T == "bench": u0, u1 = f["u0"], f["u1"]; g = gz(*P(u0, 0, .3)[:2]); bx(b, fr, u0, u1, g + .38, g + .46, .08, .50, TIMBER if f.get("mat") == "timber" else LIME, ctx.sd("bn"), hewn=f.get("mat") != "timber", step=.4); [bx(b, fr, u - .11, u + .11, g - .2, g + .385, .12, .46, LIME, ctx.sd("bl"), hewn=True, step=.4) for u in (u0 + .25, u1 - .25)]; ctx.hull(fr, u0, u1, g, g + .46, .05, .5)
    elif T == "louver_vent":
        for u in f["at"]: W, h, z = f.get("w", .7), f.get("h", .5), f["z"]; q = (P(u - W / 2, z, .012), fr[1]); [bx(b, q, a, c, d, e, -.03, .03, pm, ctx.sd("lv"), g_, r=.004) for a, c, d, e, g_ in ((-.06, 0, -.06, h + .06, "v"), (W, W + .06, -.06, h + .06, "v"), (0, W, -.06, 0, "u"), (0, W, h, h + .06, "u"))]; bx(b, q, 0, W, 0, h, -.028, -.018, GRIT, 4, r=0, grime=1.); [box(b, (W, .07, .010), q[1] @ np.array([W / 2, h * (i + .5) / int(h / .07), -.002]) + q[0], q[1] @ rot("x", math.radians(42)), pm, ctx.sd("ll"), r=0) for i in range(int(h / .07))]

def bell(ctx, x, y, z, r):
    """Cast bell hung from a yoke: outer and inner skin swept from a profile."""
    p = np.array([(.10, 0), (.34, -.03), (.44, -.16), (.50, -.45), (.62, -.78), (.92, -1.02), (1., -1.08), (.93, -1.08), (.56, -.76), (.44, -.45), (.30, -.10), (.02, -.08)]) * r; n = 20; th = np.arange(n) * 2 * np.pi / n; m = len(p); V = np.array([[x + a * math.cos(t), y + a * math.sin(t), z + h] for a, h in p for t in th]); i, j = np.meshgrid(np.arange(m - 1), np.arange(n), indexing="ij"); i, j = i.ravel(), j.ravel(); j1 = (j + 1) % n; s = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    F = np.stack([i * n + j, (i + 1) * n + j, (i + 1) * n + j1, i * n + j1], 1); U = np.stack([np.c_[j / n * 2 * np.pi * r, s[i]], np.c_[j / n * 2 * np.pi * r, s[i + 1]], np.c_[(j + 1) / n * 2 * np.pi * r, s[i + 1]], np.c_[(j + 1) / n * 2 * np.pi * r, s[i]]], 1); ctx.b.add(V, F, U, [.05, 0, .4, .5], COPPER); strut(ctx.b, (x - r * 1.6, y, z + .06), (x + r * 1.6, y, z + .06), .11, .13, TIMBER, ctx.sd("yk"), r=.01); tube(ctx.b, [(x, y, z), (x + .01, y, z - r * .6), (x + .02, y, z - r * 1.08)], np.array([.012, .014, .04]), IRON, 8, ctx.sd("clp"))

def as_result(ctx, info, **kw):
    """Adapter to the batch builder dict used by orra_core.Batch."""
    d = dict(buf=ctx.b, hulls=ctx.hulls, sharp=SHARP, module=None, pivot="front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes", clear=ctx.clear); d.update(kw); return d

def main():
    a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]; p = argparse.ArgumentParser(description="Build one Bellmouth building from a JSON spec"); p.add_argument("spec"); p.add_argument("--out", required=True); p.add_argument("--textures", default=""); p.add_argument("--preview", action="store_true"); p.add_argument("--detail", type=float, default=1.); p.add_argument("--samples", type=int, default=32); p.add_argument("--threads", type=int, default=2); p.add_argument("--blend", action="store_true"); a = p.parse_args(a); set_detail(a.detail)
    try: ctx, info = build(a.spec)
    except SpecError as e: print(f"SPEC ERROR: {e}", file=sys.stderr); return 2
    os.makedirs(a.out, exist_ok=True); tx = os.path.abspath(a.textures or os.path.join(a.out, "textures")); os.makedirs(tx, exist_ok=True)
    for m in sorted(set(ctx.b.mats) | {MOSS}):
        f = core.tex_files(m)
        if f and not all(os.path.exists(f"{tx}/{x}") for x in f.values()): print("texture", m, flush=True); TEXTURE_BUILDERS[m.replace("M_BM_", "", 1)](tx)
    bpy.ops.wm.read_factory_settings(use_empty=True); nm = info["name"]; me = to_mesh(nm, ctx.b, tx, (), SHARP); o = bpy.data.objects.new(nm, me); bpy.context.scene.collection.objects.link(o); hs = []
    for k, pts in enumerate(ctx.hulls): hm = hull_mesh(f"UCX_{nm}_{k:02d}", pts); h = bpy.data.objects.new(hm.name, hm); h.hide_render = True; h.display_type = "WIRE"; bpy.context.scene.collection.objects.link(h); hs.append(h)
    export_fbx(os.path.abspath(f"{a.out}/{nm}.fbx"), [o] + hs); v, t, gh = mesh_stats(me); lo, hi = v.min(0), v.max(0); r3 = lambda q: [round(float(x), 3) for x in q]
    json.dump(dict(tool="ORRA building_generator", version=TOOL_VERSION, name=nm, spec=info["spec"], enterable=info["enterable"], triangles=t, hulls=len(hs), bounds_min_m=r3(lo), bounds_max_m=r3(hi), geometry_sha256=gh, material_slots=list(ctx.b.mats), clear_openings=[dict(name=n, min=r3(p), max=r3(q)) for n, p, q in ctx.clear], ridge_m={k: round(z, 3) for k, z in info["ridges"].items()}, unverified=["Unreal import"]), open(f"{a.out}/{nm}.json", "w", encoding="utf-8"), indent=1, default=lambda q: q.tolist() if hasattr(q, "tolist") else str(q))
    if a.blend: bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f"{a.out}/{nm}.blend"), compress=True)
    if a.preview: setup_render(1280, 860, a.samples, a.threads); arch_preview([o], os.path.abspath(f"{a.out}/{nm}.png"), **dict(dict(ground_z=min(info["spec"]["ground"].values())), **info["spec"].get("view", {})))
    print(f"{nm}: {t} tris, {len(hs)} hulls, {r3(hi - lo)} m"); return 0

if __name__ == "__main__": sys.exit(main())
