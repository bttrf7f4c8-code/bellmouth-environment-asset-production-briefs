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
from site_parts import *
from town_stone import *
from town_stone import block_skin, balcony, remat, P_TEAL, TOWN, TOWNWALL, BLACK

TOOL_VERSION = "1.1.0"
class SpecError(ValueError): pass

MATS = dict(white=PLASTER, ochre=W_OCHRE, rose=W_ROSE, seagrey=W_GREY, rubble=RUBBLE, brick=BRICK, timber=TIMBER, blue=P_BLUE, red=P_RED, sage=P_SAGE, cream=P_CREAM, limestone=LIME, green=P_GREEN, teal=P_TEAL)
OPENINGS = dict(door=(1.12, 2.24, 0.), double_door=(2.0, 2.5, 0.), window=(1.0, 1.30, .90), shopfront=(2.4, 2.15, .55), arch_open=(2.0, 2.7, 0.), opening=(1.05, 2.15, 0.), hatch=(1.2, 1.5, .1), oculus=(.8, .8, 1.0), blocked=(1.0, 1.30, .90))
ROOFS, COVERS, SIDES = ("gable", "hip", "shed", "flat", "sawtooth"), ("clay", "slate", "shingle", "copper"), "SENW"
FEATURES = ("chimney", "gallery", "ext_stair", "inner_stair", "buttress", "hoist", "pent", "turret", "partition", "arcade", "sign", "tie_plates", "piles", "truss", "bench", "louver_vent", "columns", "staddles", "terrace", "porch_steps", "bellcote", "emblem", "winder_stair", "balcony") + tuple(SITE)
WING_KEYS = {"name", "x", "y", "w", "d", "floors", "storey", "walls", "colors", "attach", "roof", "quoins", "jetty", "recess", "string", "ceiling", "omit", "plinth", "floor", "bays", "ground_floor_slab", "party", "open_floors", "front", "bricks"}
SPEC_KEYS = {"name", "title", "seed", "enterable", "sun_direction", "ground", "wings", "openings", "features", "paint", "notes", "footprint", "_comment", "view", "old"}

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
    _need(len(sp["sun_direction"]) == 3 and np.linalg.norm(sp["sun_direction"]) > 1e-3, "sun_direction must be a non-zero [x,y,z] pointing towards the sun"); g.setdefault("front", -.15); g.setdefault("back", g["front"]); _need(max(g["front"], g["back"]) < 4 and min(g["front"], g["back"]) > -4, "ground heights must lie between -4 and +4 m of the ground floor"); names = {}
    for i, w in enumerate(sp["wings"]):
        bad = set(w) - WING_KEYS; _need(not bad, f"wing {i}: unknown keys {sorted(bad)}"); w.setdefault("name", f"wing{i}"); n = w["name"]; _need(n not in names, f"duplicate wing name {n!r}"); names[n] = w
        for k in "xywd": _need(isinstance(w.get(k), (int, float)), f"wing {n}: '{k}' must be a number")
        _need(w["w"] >= 1.8 and w["d"] >= 1.8, f"wing {n}: {w['w']} x {w['d']} m is too small to be a room (min 1.8 m)"); w.setdefault("floors", 1); w.setdefault("storey", 3.0); _need(1 <= w["floors"] <= 5, f"wing {n}: floors must be 1-5"); _need(2.4 <= w["storey"] <= 6, f"wing {n}: storey height {w['storey']} m is outside 2.4-6.0"); w.setdefault("walls", ["plaster"]); w.setdefault("colors", []); w.setdefault("attach", []); w.setdefault("omit", []); w.setdefault("party", []); w.setdefault("quoins", True); w.setdefault("jetty", {}); w.setdefault("recess", {}); w.setdefault("roof", {}); w["walls"] = [w["walls"]] if isinstance(w["walls"], str) else w["walls"]
        for s in w["walls"]: _need(s in STYLES, f"wing {n}: unknown wall style {s!r}; use {sorted(STYLES)}")
        r = w["roof"]
        if r is not None: r.setdefault("style", "gable"); r.setdefault("cover", "clay"); r.setdefault("pitch_deg", 38); _need(r["style"] in ROOFS, f"wing {n}: unknown roof style {r['style']!r}; use {ROOFS}"); _need(r["cover"] in COVERS, f"wing {n}: unknown roof cover {r['cover']!r}; use {COVERS}"); _need(8 <= r["pitch_deg"] <= 62, f"wing {n}: roof pitch {r['pitch_deg']} deg is outside 8-62"); _need(not (r["cover"] == "clay" and r["pitch_deg"] < 18), f"wing {n}: clay tiles need at least 18 deg pitch (got {r['pitch_deg']}); use copper for low roofs")
    ws = sp["wings"]
    for i, a in enumerate(ws):
        for b_ in ws[i + 1:]: _need(min(a["x"] + a["w"], b_["x"] + b_["w"]) - max(a["x"], b_["x"]) < .01 or min(a["y"] + a["d"], b_["y"] + b_["d"]) - max(a["y"], b_["y"]) < .01, f"wings {a['name']} and {b_['name']} overlap in plan")
        for s in a["attach"]: _need(any(touches(a, s, b_) for b_ in ws if b_ is not a), f"wing {a['name']}: side {s} is marked attached but touches no other wing")
    ops = []
    for o in sp["openings"]:
        o = dict(o); _need(o.get("type") in OPENINGS, f"unknown opening type {o.get('type')!r}; use {sorted(OPENINGS)}"); dw, dh, ds = OPENINGS[o["type"]]; o.setdefault("w", dw); o.setdefault("h", dh); o.setdefault("sill", ds); o.setdefault("floor", 0); o.setdefault("wing", ws[0]["name"]); rp = o.pop("repeat", None); _need(o["wing"] in names, f"opening refers to unknown wing {o['wing']!r}"); _need(o.get("side") in tuple(SIDES) and "u" in o, f"opening {o['type']} on {o['wing']} needs side (S/E/N/W) and u")
        for k in range(rp["n"] if rp else 1): q = dict(o); q["u"] = o["u"] + k * (rp["step"] if rp else 0); q["id"] = f"{q['wing']}.{q['side']}.f{q['floor']}.{q['type']}@{q['u']:.2f}"; ops.append(q)
    for o in ops:
        w = names[o["wing"]]; L = w["w"] if o["side"] in "SN" else w["d"]; _need(0 <= o["floor"] < w["floors"] or o["type"] in ("hatch", "oculus"), f"{o['id']}: wing {w['name']} has only {w['floors']} floor(s)"); _need(o["u"] >= .3 and o["u"] + o["w"] <= L - .3, f"{o['id']}: runs {o['u']:.2f}-{o['u'] + o['w']:.2f} m on a {L:.2f} m wall; keep 0.30 m clear at each corner")
        _need(o["side"] not in w["attach"], f"{o['id']}: side {o['side']} of {w['name']} is attached to another wing and has no wall")
        if o["type"] in ("door", "double_door", "opening", "arch_open"): fr_ = {"door": .156, "double_door": .212}.get(o["type"], 0); hh = o["h"] - o.get("arch", 0) - (.05 if "door" in o["type"] else 0); _need(o["w"] - fr_ >= .95, f"{o['id']}: clear width {o['w'] - fr_:.2f} m is under the 0.95 m minimum"); _need(hh + (o.get("arch", 0) * .8 if o["type"] == "arch_open" else 0) >= 2.10, f"{o['id']}: clear height {hh:.2f} m is under the 2.10 m minimum")
        if o["type"] not in ("hatch", "oculus"): _need(o["sill"] + o["h"] <= w["storey"] - .20, f"{o['id']}: top at {o['sill'] + o['h']:.2f} m does not fit a {w['storey']:.2f} m storey with its floor structure"); _need(o.get("arch", 0) <= o["w"] / 2 + 1e-6, f"{o['id']}: arch rise {o.get('arch')} exceeds half the width (max {o['w'] / 2:.2f})")
    for i, a in enumerate(ops):
        for b_ in ops[i + 1:]:
            if (a["wing"], a["side"], a["floor"]) == (b_["wing"], b_["side"], b_["floor"]) and "hatch" not in (a["type"], b_["type"]) and "oculus" not in (a["type"], b_["type"]): gap = max(a["u"], b_["u"]) - min(a["u"] + a["w"], b_["u"] + b_["w"]); _need(gap >= .30, f"{a['id']} and {b_['id']} leave {gap:.2f} m of wall between them; need 0.30 m")
    for f in sp["features"]:
        _need(f.get("type") in FEATURES, f"unknown feature {f.get('type')!r}; use {FEATURES}"); f.setdefault("wing", ws[0]["name"]); _need(f["wing"] in names, f"feature {f['type']} refers to unknown wing {f['wing']!r}")
        if f["type"] == "inner_stair":
            w = names[f["wing"]]; _need(w["floors"] > 1 or f.get("top"), f"inner_stair in {w['name']}: only one floor"); n, tr, run = stair_dims(w["storey"], f.get("tread", .27), f.get("rise", .175)); sx, sy = (run, f.get("w", 1.0)) if f.get("dir", "+x")[1] == "x" else (f.get("w", 1.0), run); t = STYLES[w["walls"][0]][1]
            _need(f["x"] >= w["x"] + t - .01 and f["y"] >= w["y"] + t - .01 and f["x"] + sx <= w["x"] + w["w"] - t + .01 and f["y"] + sy <= w["y"] + w["d"] - t + .01, f"inner_stair in {w['name']}: a {run:.2f} m run at ({f['x']},{f['y']}) does not fit inside the walls"); _need(f.get("w", 1.0) >= .85, "inner_stair: width must be at least 0.85 m")
            head = {"+x": w["x"] + w["w"] - t - f["x"] - sx, "-x": f["x"] - w["x"] - t, "+y": w["y"] + w["d"] - t - f["y"] - sy, "-y": f["y"] - w["y"] - t}[f.get("dir", "+x")]          # a stair that ends at a wall leads nowhere
            _need(head >= .90 or {"+x": "E", "-x": "W", "+y": "N", "-y": "S"}[f.get("dir", "+x")] in w["attach"], f"inner_stair in {w['name']}: only {head:.2f} m between the top step and the wall; leave a landing of at least 0.90 m")
            d = f.get("dir", "+x"); foot = {"+x": f["x"] - w["x"] - t, "-x": w["x"] + w["w"] - t - f["x"] - sx, "+y": f["y"] - w["y"] - t, "-y": w["y"] + w["d"] - t - f["y"] - sy}[d]; _need(foot >= .50, f"inner_stair in {w['name']}: only {foot:.2f} m between the wall and the first step; nobody can step onto it. Leave at least 0.50 m")
            a0, a1, c0, c1 = (f["x"], f["x"] + run, f["y"], f["y"] + sy) if d[1] == "x" else (f["y"], f["y"] + run, f["x"], f["x"] + sx); a0, a1 = (a0 - .50, a1 + .96) if d[0] == "+" else (a0 - .96, a1 + .50); under = (a0, a1 - .96) if d[0] == "+" else (a0 + .96, a1)          # on the ground floor the landing is overhead
            for q in sp["features"]:                                                        # a partition across the stair or its landing closes it
                if q.get("type") == "partition" and q.get("wing", ws[0]["name"]) == w["name"] and q["axis"] != d[1]: a, c = under if q.get("floor", 0) == 0 else (a0, a1); _need(not a < q["at"] < c, f"partition at {q['axis']} line {q['at']} on floor {q.get('floor', 0)} stands across the stair or its landing ({a:.2f} to {c:.2f})")
                if q.get("type") == "chimney" and q.get("wing", ws[0]["name"]) == w["name"] and (sp["enterable"] or "z0" in q): hw, hd = q.get("w", .62) / 2, q.get("d", .50) / 2; sh, al = ((q["y"], hd), (q["x"], hw)) if d[1] == "x" else ((q["x"], hw), (q["y"], hd)); _need(sh[0] + sh[1] < c0 + .02 or sh[0] - sh[1] > c1 - .02 or al[0] + al[1] < a0 or al[0] - al[1] > a1, f"chimney at ({q['x']},{q['y']}) stands in the stair or on its landing")
    sp["openings"] = ops; return sp

def touches(a, s, b):
    ax0, ax1, ay0, ay1, bx0, bx1, by0, by1 = a["x"], a["x"] + a["w"], a["y"], a["y"] + a["d"], b["x"], b["x"] + b["w"], b["y"], b["y"] + b["d"]; e = .02
    if s == "S": return abs(ay0 - by1) < e and min(ax1, bx1) - max(ax0, bx0) > .5
    if s == "N": return abs(ay1 - by0) < e and min(ax1, bx1) - max(ax0, bx0) > .5
    if s == "E": return abs(ax1 - bx0) < e and min(ay1, by1) - max(ay0, by0) > .5
    return abs(ax0 - bx1) < e and min(ay1, by1) - max(ay0, by0) > .5

def stair_dims(H, tread=.27, target=.175): n = int(round(H / target)); return n, tread, (n - 1) * tread
def stair_edge(H, n, tr, slab=.2, body=1.94):
    """Where the opening above a flight begins, measured from the first step: early enough for a 1.92 m tall body to pass under its edge."""
    return max(0., min(.75, math.floor((H - slab - body) / (H / n)) * tr - .22))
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
    x00, x11 = min(w["x"] for w in sp["wings"]), max(w["x"] + w["w"] for w in sp["wings"]); fall = lambda x: g.get("side", 0.) * float(np.clip((x - x00) / max(x11 - x00, .1), 0, 1))          # side = rise of the street along the front; step = y of a retaining wall between two levels
    gz = lambda x, y: fall(x) + ((g["front"] if y < g["step"] else g["back"]) if "step" in g else g["front"] + (g["back"] - g["front"]) * float(np.clip((y - y00) / max(D_all - y00, .1), 0, 1))); base = min(g["front"], g["back"]) + min(0., g.get("side", 0.)) - .45; info = dict(name=sp["name"], enterable=ent, floors=[], ridges={}, walls=[], roofs={}, wings={w["name"]: w for w in sp["wings"]}); planes = {}; feats = lambda t, n=None: [f for f in sp["features"] if f["type"] == t and (n is None or f["wing"] == n)]
    on_piles = bool(feats("piles") or feats("staddles"))
    for wi, w in enumerate(sp["wings"]):
        ctx.tile_patch = (w["roof"] or {}).get("new_tiles", ()); nm, H, nf = w["name"], w["storey"], w["floors"]; uvo = tuple(np.random.default_rng(ctx.sd("uv")).random(2)); ze = nf * H; rt = rect_at(w, nf - 1); style = lambda k: w["walls"][min(k, len(w["walls"]) - 1)]; colr = lambda k: MATS[w["colors"][min(k, len(w["colors"]) - 1)]] if w["colors"] else None; tops = dict.fromkeys(SIDES)
        if w["roof"] is not None:
            against = None
            for s in w["attach"]:
                for o_, pls in planes.items():
                    ow = info["wings"][o_]
                    if touches(w, s, ow) and pls and abs(ow["floors"] * ow["storey"] - ze) < .6 and w["roof"]["style"] == "gable": against = [p for p in pls if p.u @ dict(S=(0, 1.), N=(0, -1.), E=(-1., 0), W=(1., 0))[s] < -.5] or against
            rs = dict(w["roof"], party=tuple(w["party"])); rs.setdefault("open_rafters", ent and not w.get("ceiling", True)); tops, zr, pls = roof(ctx, *rt, ze, rs, tuple(w["attach"]) + tuple(w["party"]), against, base + .45 if not on_piles else 0.); planes[nm] = pls; info.setdefault("planes", {})[nm] = pls; info["ridges"][nm] = zr; info["roofs"][nm] = dict(rect=rt, eave=ze, style=rs["style"], overhang={s: (-.08 if rs["style"] == "hip" else 0) if s in w["attach"] or s in w["party"] else 0 if rs["style"] in ("flat", "sawtooth") else .05 for s in SIDES})
        stairs = [dict(f) for f in feats("inner_stair", nm)]
        for f in stairs:
            n, tr, run = stair_dims(H, f.get("tread", .27), f.get("rise", .175)); sw = f.get("w", 1.0); d = f.get("dir", "+x"); x, y = f["x"], f["y"]; f["fr"] = {"+x": ((x, y), (1, 0, 0)), "-x": ((x + run, y + sw), (-1, 0, 0)), "+y": ((x + sw, y), (0, 1, 0)), "-y": ((x, y + run), (0, -1, 0))}[d]; f["dims"] = (n, tr, run, sw); a, c = stair_edge(H, n, tr), run
            f["hole"] = {"+x": (x + a, x + c, y, y + sw), "-x": (x + run - c, x + run - a, y, y + sw), "+y": (x, x + sw, y + a, y + c), "-y": (x, x + sw, y + run - c, y + run - a)}[d]
        for k in range(nf):
            r = rect_at(w, k); st0 = style(k); t = STYLES[st0][1]; z0, z1 = k * H, (k + 1) * H; mat = colr(k)
            for s in SIDES:
                st = st0 if st0 != "blocks" or s in w.get("front", "SENW") else "rubble"          # sides nobody comes near: the same stone as a texture
                if s in w["attach"] or f"{s}{k}" in w["omit"] or s in w["omit"]: continue
                fr, L = side_frame(r, s); sh = u_shift(w, k, s); ops = []
                for o in sp["openings"]:
                    if (o["wing"], o["side"], o["floor"]) != (nm, s, k) or o["type"] in ("hatch", "oculus"): continue
                    o["x0"], o["x1"], o["z0"], o["z1"] = o["u"] - sh, o["u"] - sh + o["w"], z0 + o["sill"], z0 + o["sill"] + o["h"]; ops.append(o)
                blk = [o for o in ops if o["type"] == "blocked"]; ops = [o for o in ops if o["type"] != "blocked"]; skin = [(o["x0"], o["x1"], o["z0"], o["z1"]) for o in blk] + [(f["u"] - sh, f["u"] - sh + f["w"], f["v"], f["v"] + f["h"]) for f in feats("bare", nm) if f["side"] == s and z0 - .01 < f["v"] < z1]
                il, ir = (0 if _P[s] in w["attach"] else t), (0 if _N[s] in w["attach"] else t); top = tops[s] if k == nf - 1 else None; xy = lambda u: (fr[0] + fr[1] @ np.array([u, 0, 0]))[:2]; gu = lambda u: gz(*xy(u)); corner = (True, True)
                if st == "blocks": block_info(ctx, w, k, s, L, H, o_ground=0. if on_piles or not w.get("plinth", True) else max(w["plinth"] if isinstance(w.get("plinth"), float) else .30, max(gu(0), gu(L)) + .10), sh=sh); [o.setdefault("no_jambs", True) for o in ops]
                wall(ctx, fr, L, z0, z1, st, ops, t, il, ir, inner=PLASTER if ent else None, mat=mat if st in ("plaster", "frame") else None, z_ground=gu(L / 2) if k == 0 else base, z_eave=ze if k == nf - 1 else 99., ztop=top, uvo=uvo, bays=w.get("bays", 2.), corner=corner, attic=not w.get("ceiling", True), skin=skin); info["walls"].append(dict(wing=nm, side=s, floor=k, t=t, frame=fr, L=L, z=(z0, z1), ops=ops))
                sun = sunlit(ctx, fr); trim = {"rubble": "stone", "blocks": "stone", "plaster": "stone", "brick": "brick", "frame": "none", "boards": "timber", "partition": "none"}[st]; off = -.03 if st in ("frame", "boards") else 0.
                for o in blk: blocked(ctx, fr, o, st, paint, o.get("trim", trim))
                for o in ops:
                    pm = MATS[o["paint"]] if "paint" in o else paint
                    if o["type"] != "opening": surround(ctx, fr, o, o.get("trim", trim))
                    if o["type"] == "window":
                        window(ctx, fr, o, pm, o.get("dep", .13 + .06 * (sun > .35)))
                        if not ent: dark_back(ctx, fr, o, .215)
                        sk = o.get("shutters", "auto"); sk = (("louver" if sun > .35 else "plank") if shutter_room(o, ops, L) else "none") if sk == "auto" else sk
                        if sk != "none": shutters(ctx, fr, o, sk, pm, .02 if st != "frame" else .015)
                        if o.get("hood", "auto") is True or (o.get("hood", "auto") == "auto" and sun > .35 and not o.get("arch")): hood(ctx, fr, o["x0"], o["x1"], o["z1"] + .34, o.get("hood_dep", .62))
                    elif o["type"] in ("door", "double_door"):
                        door(ctx, fr, o, t, MATS[o["leaf"]] if "leaf" in o else (P_RED if sp["paint"] != "red" else P_BLUE), enter=ent)
                    elif o["type"] == "shopfront":
                        o["base"] = max(gu(o["x0"]), base); shopfront(ctx, fr, o, pm)
                        if not ent: dark_back(ctx, fr, o, .215)
                    elif o["type"] in ("arch_open", "opening"): walk_box(ctx, o["id"], fr, o, t)
                    if k == 0 and o["type"] in ("door", "double_door", "arch_open") and not on_piles and not o.get("no_steps"):   # doorstep(s) down to the local ground
                        hh = z0 + o["sill"] - gu((o["x0"] + o["x1"]) / 2); ns = max(1, int(round(hh / .165)))
                        for q in range(1, ns): zt = -hh * q / ns; bx(ctx.b, fr, o["x0"] - .18, o["x1"] + .18, -hh - .30, zt, -.02 if q == 1 else .30 * (q - 1) - .02, .30 * q + .04, LIME, ctx.sd("step"), hewn=True, step=.4, r=.016, moss=.25, grime=.55); ctx.hull(fr, o["x0"] - .18, o["x1"] + .18, -hh - .3, zt, 0, .30 * q + .04)
                if k == 0 and on_piles and ent: ctx.hull(fr, 0, L, -.20, 0, -t, 0)          # walkable threshold; other houses have their plinth there
                if k == 0 and w.get("plinth", True) and not on_piles and s in w["party"]: surf(ctx, fr, 0, L, min(gu(0), gu(L)) - .4, 0, [], RUBBLE, 0., .6); ctx.hull(fr, 0, L, min(gu(0), gu(L)) - .4, 0, -t, 0)
                elif k == 0 and w.get("plinth", True) and not on_piles:
                    gaps = [(o["x0"] - .01, o["x1"] + .01) for o in ops if o["sill"] < .1]; bare_ = {o["x0"] - .01 for o in ops if o["sill"] < .1 and o["type"] in ("arch_open", "opening")}; high = [(o["u"] - .04, o["u"] + o["w"] + .04) for o in sp["openings"] if (o["wing"], o["side"], o["floor"]) == (nm, s, 1) and o["sill"] < .1 and gu(L / 2) > H - .5]; tp = w["plinth"] if isinstance(w.get("plinth"), (int, float)) and not isinstance(w.get("plinth"), bool) else .30; lo = min(gu(0), gu(L)) - .40; nop = w["attach"] + w["party"]; e = (0. if _P[s] in nop else .045, 0. if _N[s] in nop else .045)
                    plinth(ctx, fr, L, tp, lo, sorted(gaps + high), ground=gu, ends=e); [bx(ctx.b, fr, a, c, lo, -.007 if a in bare_ else -.095, -.12, .035, LIME, ctx.sd("ut"), hewn=True, step=.5, moss=.2) for a, c in gaps]          # an open arch has no threshold stone of its own: the wall base comes up to the floor; ctx.hull(fr, 0, L, lo, 0, -t, .02)
            sides_on = [s for s in SIDES if s not in w["attach"] and s not in w["omit"] and f"{s}{k}" not in w["omit"]]
            if w["quoins"] and st0 in ("rubble", "plaster", "brick"):
                for s in SIDES:
                    if s in sides_on and _N[s] in sides_on and s not in w["party"] and _N[s] not in w["party"]: fr, L = side_frame(r, s); f2, _ = side_frame(r, _N[s]); c = (fr[0] + fr[1] @ np.array([L, 0, 0]))[:2]; lo = z0 + (.30 if k == 0 and w.get("plinth", True) and not on_piles else 0); lo = max(lo, math.ceil((gz(*c) + .28) / .30) * .30) if k == 0 else lo; quoins(ctx, c, -fr[1][:2, 0], f2[1][:2, 0], lo, z1, LIME if st0 != "brick" or w.get("quoins") == "stone" else LIME, moss=.35 * (1 - max(sunlit(ctx, fr), sunlit(ctx, f2))) if k == 0 else 0) if z1 - lo > .12 else setattr(ctx, "k", ctx.k + 2)          # a storey that lies under the ground at this corner shows no corner stones; the count goes on, so that the stones above stay as they are
            if w.get("string") and k < nf - 1:
                for s in sides_on:
                    fr, L = side_frame(r, s); n = max(1, int(round(L / 1.1))); dr = [(o["u"] - .12, o["u"] + o["w"] + .12) for o in sp["openings"] if (o["wing"], o["side"], o["floor"]) == (nm, s, k + 1) and o["sill"] < .1]      # under a door the course stays flush with its threshold
                    [bx(ctx.b, fr, L * i / n - (.05 if i == 0 else 0), L * (i + 1) / n - .005 + (.05 if i == n - 1 else 0), z1 - .13, z1 + (0. if any(a < L * (i + 1) / n and c > L * i / n for a, c in dr) else .03), -.10, .055, LIME, ctx.sd("sc"), hewn=True, step=.6, r=.014, grime=.5, moss=.1) for i in range(n)]
            # floors
            ri = (r[0] + (0 if "W" in w["attach"] else t), r[1] - (0 if "E" in w["attach"] else t), r[2] + (0 if "S" in w["attach"] else t), r[3] - (0 if "N" in w["attach"] else t)); holes = [f["hole"] for f in stairs]
            if k == 0 and (ent or any(o["wing"] == nm and o["floor"] == 0 and o["type"] in ("arch_open", "opening") for o in sp["openings"])) and w.get("ground_floor_slab", True):          # an open arch shows the inside even where the house is a shell
                if on_piles or w.get("floor") == "boards": board_floor(ctx, *ri, 0., (), "x" if ri[1] - ri[0] > ri[3] - ri[2] else "y")
                else: flag_floor(ctx, *ri, 0.)
            if k == 0 and not ent: ctx.hbox(*r, base, .0)
            if k > 0 and ent and not w.get("open_floors"):
                board_floor(ctx, *ri, z0, holes, "x" if ri[1] - ri[0] > ri[3] - ri[2] else "y")
                for f in stairs:
                    if f.get("rail", True): stair_guard(ctx, f, z0, k < nf - 1 or bool(f.get("top")))
            info["floors"].append(dict(wing=nm, k=k, z=z0, inner=ri))
            for f in stairs:
                if (k < nf - 1 or f.get("top")) and ent: n, tr, run, sw = f["dims"]; (x, y), ud = f["fr"]; ud = np.array(ud, float); R = np.stack([ud, (0, 0, 1), np.cross(ud, (0, 0, 1))], 1); stair(ctx, (np.array([x, y, z0], float), R), sw, n - 1, H / n, tr, f.get("kind", "timber"), solid=False)
        if ent and w.get("ceiling", True) and w["roof"] is not None and w["roof"]["style"] in ("gable", "hip", "shed", "flat"):
            t = STYLES[style(nf - 1)][1]; board_floor(ctx, rt[0] + (0 if "W" in w["attach"] else t), rt[1] - (0 if "E" in w["attach"] else t), rt[2] + (0 if "S" in w["attach"] else t), rt[3] - (0 if "N" in w["attach"] else t), ze - .02, hull=w["roof"]["style"] != "flat")
        if w["roof"] is None and ent:                                # stackable storey: closed by the next floor's boards and a levelled wall head
            t = STYLES[style(nf - 1)][1]; tp_ = [f for f in stairs if f.get("top")]; board_floor(ctx, rt[0] + t, rt[1] - t, rt[2] + t, rt[3] - t, ze, [f["hole"] for f in tp_]); [stair_guard(ctx, f, ze) for f in tp_ if f.get("rail", True)]
            for s in SIDES: fr, L = side_frame(rt, s); e = lambda q: -.002 if q in w["party"] else .012; a, c = (-e(_P[s]), L + e(_N[s])) if s in "SN" else (t, L - t); bx(ctx.b, fr, a, c, ze - .03, ze - .001, -t - .004, e(s), LIME, ctx.sd("cap"), r=.004, grime=.5)
        if not ent and any(w["recess"].values()):
            for s, dep in w["recess"].items(): r_ = rect_at(dict(w, recess={}, jetty={}), 0); r_ = [q + i_ for q, i_ in zip(r_, (.16, -.16, .16, -.16))]; dep = dep - .16; board_floor(ctx, *dict(S=(r_[0], r_[1], r_[2], r_[2] + dep), N=(r_[0], r_[1], r_[3] - dep, r_[3]), E=(r_[1] - dep, r_[1], r_[2], r_[3]), W=(r_[0], r_[0] + dep, r_[2], r_[3]))[s], H)          # the beams bear on half the wall and never reach the outer face
        if any(w["jetty"].values()):
            for s, j in w["jetty"].items():                      # jetty: carried joist ends and brackets under the projecting floor
                fr, L = side_frame(rect_at(w, 0), s); fj, Lj = side_frame(rect_at(w, 1), s); board_floor(ctx, *jetty_strip(w, s, j), H - .031, joists=False, hull=False)          # soffit boards, just under the floor boards
                for i in range(int(L / .55) + 1): u = .1 + (L - .2) * i / int(L / .55); bx(ctx.b, fr, u - .05, u + .05, H - .194, H - .062, -.05, j - .01, TIMBER, ctx.sd("jj"), "w", r=.010)
                for u in np.linspace(.12, L - .12, max(2, int(round(L / 2)) + 1)): O, R = fr; strut(ctx.b, R @ np.array([u, H - .75, .0]) + O, R @ np.array([u, H - .20, j * .85]) + O, .11, .12, TIMBER, ctx.sd("jb"), up=R[:, 0], r=.012, jit=.003)
    for o in sp["openings"]:
        if o["type"] in ("hatch", "oculus"): blind_opening(ctx, sp, info["wings"][o["wing"]], o, paint)
    info["openings"] = sp["openings"]
    for f in sp["features"]: feature(ctx, sp, info, f, gz, base, paint)
    [ctx.b.add(*q) for q in getattr(ctx.b, "late", ())]; calm(ctx.b, *((.12, .88) if sp.get("old") else ())); sp.get("old") and remat(ctx.b, {LIME: TOWN, RUBBLE: TOWNWALL}); ctx.hulls[:] = merge_boxes(ctx.hulls); info["gz"] = gz; info["base"] = base; info["openings"] = sp["openings"]; info["spec"] = sp; return ctx, info

def block_info(ctx, w, k, s, L, H, o_ground, sh):
    """What block_skin() needs: which corners carry corner stones (drawn by the side whose right end it is), courses shared by all sides, brick mends."""
    has = lambda q: q not in w["attach"] and q not in w["party"] and q not in w["omit"] and f"{q}{k}" not in w["omit"]; key = key_seed(ctx.seed, w["name"], k); z0 = k * H
    ctx.block = dict(key=key, side=s, n=len(course_heights(key, H)), j0=0, right=key_seed(key, "corner", s) if has(_N[s]) else None, left=key_seed(key, "corner", _P[s]) if has(_P[s]) else None, low=o_ground if k == 0 else -9., bricks=[dict(f, u=f["u"] - sh) for f in w.get("bricks", ()) if f["side"] == s and z0 - .01 <= f["v"] < z0 + H])

def blocked(ctx, fr, o, st, pm, trim):
    """Opening that was walled up long ago: the dressed frame stays, the filling sits back in it."""
    dp = o.get("dep", .075); O, R = fr; reveal(ctx, fr, dict(o, type="panel"), dp + .02, STYLES[st][0] if st != "boards" else TIMBER, inner=False); q = (O - R[:, 2] * dp, R); rise = o.get("arch", 0); top = (lambda u: float(arch_z(np.array(np.clip(u, o["x0"] + 1e-6, o["x1"] - 1e-6)), o["x0"], o["x1"], o["z1"] - rise, rise))) if rise else None
    bx(ctx.b, q, o["x0"] - .01, o["x1"] + .01, o["z0"] - .01, o["z1"] + .01, -.06, -.012, PLASTER, ctx.sd("bf"), r=0, grime=.6); surround(ctx, fr, o, trim, sill=o["sill"] > .1) if trim != "none" else None
    if o.get("fill", "brick") == "brick": brick_fill(ctx, q, o["x0"] + .002, o["x1"] - .002, o["z0"], o["z1"], 0., ctx.sd("bq"), 0., BRICKFACE if o.get("old", True) else BRICK_NEW, PLASTER, top=top)
    elif o["fill"] == "stone": surf(ctx, q, o["x0"], o["x1"], o["z0"], o["z1"], [], RUBBLE, .012, .12, lambda P_: np.broadcast_to([.05, .05, .5, .5], (len(P_), 4)))
    else:                                                    # boarded up
        xs = o["z0"] + np.r_[0, np.cumsum(split_len(o["z1"] - o["z0"], .15, .21, np.random.default_rng(ctx.sd("bu"))))]; [bx(ctx.b, fr, o["x0"] - .06, o["x1"] + .06, a + .004, c - .006, .0 + .026, .052, TIMBER_NEW if i % 3 == 1 else TIMBER, ctx.sd("bv"), r=.004, jit=.003, grime=.4) for i, (a, c) in enumerate(zip(xs[:-1], xs[1:]))]

def jetty_strip(w, s, j): r0, r1 = rect_at(w, 0), rect_at(w, 1); return dict(S=(r1[0], r1[1], r1[2], r0[2]), N=(r1[0], r1[1], r0[3], r1[3]), E=(r0[1], r1[1], r1[2], r1[3]), W=(r1[0], r0[0], r1[2], r1[3]))[s]

def stair_guard(ctx, f, z, up=False):
    """Rail along the open long side and the foot end of a stair opening. up: another flight climbs across the foot end, so no rail there."""
    x0, x1, y0, y1 = f["hole"]; ax = f.get("dir", "+x")[1]; side = f.get("open", "+"); start = f.get("dir", "+x")[0] == "+"
    if ax == "x": y = y1 + .06 if side == "+" else y0 - .06; xs = x0 if start else x1; railing(ctx, (x0, y, z), (x1, y, z), .95, "baluster"); up or railing(ctx, (xs, y0 + .02, z), (xs, y1, z), .95, "baluster", posts=False)
    else: x = x1 + .06 if side == "+" else x0 - .06; ys = y0 if start else y1; railing(ctx, (x, y0, z), (x, y1, z), .95, "baluster"); up or railing(ctx, (x0 + .02, ys, z), (x1, ys, z), .95, "baluster", posts=False)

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
    if T == "balcony": balcony(ctx, fr, f["u0"], f["u1"], f["floor"] * H + f.get("dz", 0.), f.get("dep", .95), key_seed(ctx.seed, "balcony", f["u0"], f["floor"]), n=f.get("brackets", 3))
    elif T in SITE: SITE[T](ctx, f, fr, L, P, gz, pm, w, info)
    elif T == "chimney": chimney(ctx, f["x"], f["y"], f.get("z0", 0. if sp["enterable"] else w["floors"] * H - .3), info["ridges"][w["name"]] + f.get("over", .75), f.get("w", .62), f.get("d", .50), MATS[f.get("mat", "rubble")], f.get("pots", 2))
    elif T == "gallery":
        z = f["floor"] * H + f.get("dz", 0); g = min(gz(*P(f["u0"], 0, f["dep"])[:2]), gz(*P(f["u1"], 0, f["dep"])[:2])); gallery(ctx, fr, f["u0"], f["u1"], z, f["dep"], None if f.get("brackets") or f.get("on_piles") else f.get("z_to", g), f.get("rail", "baluster"), f.get("gaps", ()), f.get("roofed", 0.), f.get("bays", 2.), f.get("ends", (True, True)), f.get("brackets", False), f.get("screen", ()))
    elif T == "ext_stair":
        z1 = f["to_floor"] * H; u = f["u0"]; W = f.get("w", 1.1); sg = 1 if f.get("dir", "+") == "+" else -1; tr = f.get("tread", .28); zg = gz(*P(u, 0, W / 2)[:2]); n = int(round((z1 - zg) / .175)); rise = (z1 - zg) / n; run = (n - 1) * tr; O, R = fr; gap = f.get("gap", .05); kd = f.get("kind", "stone")
        f2 = (P(u, zg, W + gap), R) if sg > 0 else (P(u, zg, gap), R @ np.diag([-1, 1, -1.])); stair(ctx, f2, W, n - 1, rise, tr, kd, True, rail=["out" if sg > 0 else "in"]); u2 = u + sg * run; a, c = sorted((u2, u2 + sg * f.get("landing", 1.3))); gt = gz(*P((a + c) / 2, 0, W / 2)[:2]); info.setdefault("stairs", []).append(dict(rise=rise, tread=tr, run=run, u=(min(u, a), max(u, c)), side=f["side"], wing=w["name"]))
        if kd == "stone": bx(b, fr, a, c, gt - .4, z1 - .16, .0, W + gap, RUBBLE, ctx.sd("lb"), r=.01, grime=.5, moss=.1); [bx(b, fr, a + (c - a) * i / 2 - .02, a + (c - a) * (i + 1) / 2 + .015, z1 - .16, z1, -.01, W + gap + .04, LIME, ctx.sd("lt"), hewn=True, step=.4, r=.016) for i in range(2)]; ctx.hull(fr, a, c, gt - .4, z1, 0, W + gap); far = c if sg > 0 else a; railing(ctx, P(a, z1, W + gap - .06), P(c, z1, W + gap - .06), 1.0, "baluster"); railing(ctx, P(far - sg * .05, z1, .02), P(far - sg * .05, z1, W + gap - .06), 1.0, "baluster", posts=False)
        else: gallery(ctx, fr, a, c, z1, W + gap, gt, "baluster", (), ends=(sg < 0, sg > 0), bays=1.3)
    elif T == "buttress":
        for u in f["at"]:
            h, dp, bw = f.get("h", 2.4), f.get("dep", .50), f.get("w", .55); g = gz(*P(u, 0, dp)[:2]); bx(b, fr, u - bw / 2 - .05, u + bw / 2 + .05, g - .4, g + .45, -.05, dp + .06, LIME, ctx.sd("bp"), hewn=True, step=.35, r=.018, moss=.3, grime=.6); nb = max(2, int((h - .45) / .34))
            for i in range(nb): z0, z1 = g + .45 + (h - .45) * i / nb, g + .45 + (h - .45) * (i + 1) / nb; d2 = dp * (1 - .12 * i / nb); bx(b, fr, u - bw / 2 + .01 * (i % 2), u + bw / 2 - .01 * (i % 2), z0 + .003, z1 - .003, -.05, d2, LIME, ctx.sd("bb"), hewn=True, step=.3, r=.014, moss=.2 if i == 0 else .05, grime=.5)
            O, R = fr; prism(b, [(-.05, -.01), (dp * .90 - .05, -.01), (-.05, .53)], (P(u - bw / 2 + .012, g + h, 0), np.stack([R[:, 2], R[:, 1], -R[:, 0]], 1)), bw - .024, LIME, ctx.sd("bw"), grime=.5)          # masonry under the sloped cap
            bx(b, (P(u, g + h, dp * .90), R @ rot("x", -math.atan2(.55, dp * .9))), -bw / 2 - .05, bw / 2 + .05, -.02, math.hypot(.55, dp * .9) + .02, -.14, .0, LIME, ctx.sd("bc"), "u", hewn=True, step=.35, r=.014, grime=.45); ctx.hull(fr, u - bw / 2, u + bw / 2, g - .4, g + h, 0, dp)
    elif T == "hoist":
        u, z, d = f["u"], f["z"], f.get("dep", 1.05); bx(b, fr, u - .08, u + .08, z - .10, z + .10, -.10, d, TIMBER, ctx.sd("ho"), "w", r=.012, grime=.5); strut(b, P(u, z - f.get("brace", .75), .02), P(u, z - .08, d * .62), .09, .11, TIMBER, ctx.sd("hk"), up=fr[1][:, 0], r=.01); c = P(u, z - .24, d - .16); O, R = fr
        tube(b, [c + R @ np.array([0, .10 * math.sin(t), .10 * math.cos(t)]) for t in np.linspace(0, 2 * math.pi, 16, endpoint=False)], .022, IRON, 6, ctx.sd("pw"), closed=True); bx(b, fr, u - .035, u - .022, z - .30, z - .08, d - .20, d - .12, IRON, 1, "v", r=.002); bx(b, fr, u + .022, u + .035, z - .30, z - .08, d - .20, d - .12, IRON, 2, "v", r=.002); tube(b, [P(u, zz, d - .06) for zz in np.linspace(z - .24, f.get("rope_to", z - 2.2), 8)], .012, ROPE, 6, ctx.sd("rp")); hz = f.get("rope_to", z - 2.2); tube(b, [P(u + .05 * math.sin(t), hz - .05 - .05 * (1 - math.cos(t)) + .05, d - .06) for t in np.linspace(0, 4.4, 9)], .010, IRON, 6, ctx.sd("hk2"))
    elif T == "pent":
        z, d, u0, u1 = f["z"], f.get("dep", 1.1), f["u0"], f["u1"]; O, R = fr; pt = math.radians(f.get("pitch_deg", 24)); e = R[:2, 0]; up = -R[:2, 2]; pl = Plane(np.r_[(O + R @ np.array([u0, 0, d]))[:2], z], e, up, math.tan(pt)); pp = [P(u0, 0, d)[:2], P(u1, 0, d)[:2], P(u1, 0, 0)[:2], P(u0, 0, 0)[:2]]; lay_plane(ctx, pl, pp, f.get("cover", "clay"), tails=d / math.cos(pt) - .05); bx(b, fr, u0 + .02, u1 - .02, z - .06, z + .09, d - .16, d - .05, TIMBER, ctx.sd("pp"), r=.008); zt = z + d * math.tan(pt); bx(b, fr, u0, u1, zt + .05, zt + .16, -.01, .05, COPPER, ctx.sd("pf"), r=.004)
        for u in (np.linspace(u0 + .12, u1 - .12, f.get("brackets", max(2, int(round((u1 - u0) / 2.2)) + 1)))):
            if f.get("posts"): bx(b, fr, u - .07, u + .07, gz(*P(u, 0, d)[:2]) - .05, z - .05, d - .18, d - .04, TIMBER, ctx.sd("pq"), "v", r=.012); ctx.hull(fr, u - .07, u + .07, gz(*P(u, 0, d)[:2]), z, d - .18, d - .04)
            else: strut(b, P(u, z - .55, .03), P(u, z - .02, d - .16), .08, .10, TIMBER, ctx.sd("pb"), up=R[:, 0], r=.01); bx(b, fr, u - .05, u + .05, z - .70, zt, -.01, .06, TIMBER, ctx.sd("pc"), "v", r=.008)
    elif T == "turret":
        x, y, s_, h = f["x"], f["y"], f.get("size", 1.5), f.get("h", 1.7); zr = info["ridges"][w["name"]]; z0 = zr - f.get("sink", s_ / 2 * math.tan(math.radians(w["roof"]["pitch_deg"])) + .1); z1 = zr + h; r = (x - s_ / 2, x + s_ / 2, y - s_ / 2, y + s_ / 2)
        for i_, s in enumerate(SIDES):          # each side a hair higher, so the corners do not share a plane
            q, l = side_frame(r, s); q = (q[0] + np.array([0, 0, .0015 * i_]), q[1]); zb = zr + .35; bx(b, q, -.018, l - .06, z0, zb, -.06, .02, COPPER, ctx.sd("tb"), r=.006); bx(b, q, -.058, l - .08, zb, zb + .09, -.08, .06, TIMBER, ctx.sd("ts"), r=.008); [bx(b, q, a, a + .11, zb + .08, z1 - .012, -.11, .0, TIMBER, ctx.sd("tp"), "v", r=.008) for a in (0,)]; bx(b, q, -.018, l - .10, z1 - .14, z1, -.10, .02, TIMBER, ctx.sd("tt"), r=.008)
            if f.get("louvers", True): n = int((z1 - zb - .24) / .11); [box(b, (l - .20, .13, .014), q[1] @ np.array([l / 2, zb + .15 + .11 * i, -.06]) + q[0], q[1] @ rot("x", math.radians(42)), pm, ctx.sd("tl"), r=0) for i in range(n)]
        roof(ctx, *r, z1, dict(style="hip", cover=f.get("cover", "copper"), pitch_deg=f.get("pitch_deg", 48), eave=.16, gutters=False)); ctx.hbox(*r, z0, z1)
        if f.get("bell"): bell(ctx, x, y, z1 - .25, .30)
    elif T == "partition":
        k, t = f.get("floor", 0), .12; ri = next(q for q in info["floors"] if q["wing"] == w["name"] and q["k"] == k)["inner"]; fp, Lp = (frame((f["at"] + t / 2, ri[2], 0), (1, 0, 0)), ri[3] - ri[2]) if f["axis"] == "y" else (frame((ri[0], f["at"] - t / 2, 0), (0, -1, 0)), ri[1] - ri[0]); o = dict(type="opening", x0=f["door_at"], x1=f["door_at"] + f.get("door_w", 1.05), z0=k * H, z1=k * H + 2.15); _need(f["door_at"] >= 0 and o["x1"] <= Lp, f"partition door at {f['door_at']} does not fit a {Lp:.2f} m partition")
        wall(ctx, fp, Lp, k * H, (k + 1) * H - .20, "partition", [o], t); [bx(b, fp, a, c, k * H, k * H + 2.14, -t - .02, .02, TIMBER, ctx.sd("pj"), "v", r=.005) for a, c in ((o["x0"] - .07, o["x0"] + .015), (o["x1"] - .015, o["x1"] + .07))]; bx(b, fp, o["x0"] - .09, o["x1"] + .09, k * H + 2.135, k * H + 2.22, -t - .026, .026, TIMBER, ctx.sd("pj"), r=.005); ctx.clear_box("partition", fp, o["x0"] + .02, o["x1"] - .02, k * H + .02, k * H + 2.12, -t - .1, .1)
    elif T == "arcade":                                    # open arches on the street line under a recessed ground floor
        s, dep = f["side"], w["recess"].get(f["side"], 0); _need(dep >= 1.2, f"arcade on {w['name']}.{s}: set wing.recess.{s} to at least 1.2 m"); n = f["n"]; pw = f.get("pier", .55); aw = (L - pw * (n + 1)) / n; _need(aw >= 1.2, f"arcade on {w['name']}: {n} arches of {aw:.2f} m are under the 1.2 m passage minimum"); top = f.get("h", H - .35); rise = min(f.get("arch", aw / 2), aw / 2); st = w["walls"][0]; tt = .42; ops = [dict(type="arch_open", x0=pw + i * (aw + pw), x1=pw + i * (aw + pw) + aw, z0=0., z1=top, arch=rise, no_sill=f.get("paved", False), id=f"arcade.{i}") for i in range(n)]
        wall(ctx, fr, L, 0, H, st, ops, tt, inner=STYLES[st][0], z_ground=gz(*P(L / 2, 0, 0)[:2]), trim_rev=LIME)
        for o in ops: surround(ctx, fr, o, "stone"); walk_box(ctx, o["id"], fr, o, tt)
        lo = base; g0 = gz(*P(L / 2, 0, 0)[:2])
        for i in range(n + 1): a = i * (aw + pw); bx(b, fr, a - .04, a + pw + .04, lo, .32, -tt - .04, .05, LIME, ctx.sd("ap"), hewn=True, step=.4, r=.018, moss=.25, grime=.55)
        for s2, uu in ((_P[s], "end"), (_N[s], "start")):
            q, l = side_frame(r0, s2); a0, a1 = (l - dep, l) if uu == "end" else (0, dep); f3 = (q[0] + q[1] @ np.array([a0, 0, 0]), q[1]); oo = [dict(type="arch_open", x0=(.43 if uu == "start" else .10), x1=dep - (.10 if uu == "start" else .43), z0=0., z1=min(top, 2.3 + .4), arch=min(.4, (dep - .52) / 2), no_sill=f.get("paved", False), id=f"arcade.{s2}")] if dep >= 1.75 and f.get("ends", "open") == "open" else []
            wall(ctx, f3, dep, 0, H, st, oo, .30, inner=STYLES[st][0], z_ground=g0, trim_rev=LIME); [surround(ctx, f3, o, "stone") if not o.get("x") else 0 for o in [dict(o, no_jambs=True) for o in oo]]; [walk_box(ctx, o["id"], f3, o, .30) for o in oo]
        x = {"S": (r0[0], r0[1], r0[2], r0[2] + dep), "N": (r0[0], r0[1], r0[3] - dep, r0[3]), "E": (r0[1] - dep, r0[1], r0[2], r0[3]), "W": (r0[0], r0[0] + dep, r0[2], r0[3])}[s]; flag_floor(ctx, *x, 0., .70); bx(b, fr, -.03, L + .03, base, -.02, -.5, .06, LIME, ctx.sd("ab"), hewn=True, step=.6, r=.02, moss=.3)
        if w["floors"] > 1: q = side_frame(r0, s); [bx(b, q[0], u - .07, u + .07, H - .42, H - .20, -dep, -.10, TIMBER, ctx.sd("ax"), "w", r=.01) for u in np.linspace(pw / 2, L - pw / 2, n + 1)]
    elif T == "sign":
        u, z = f["u"], f["z"]; tube(b, [P(u, z, .0), P(u, z, .45), P(u, z, .95)], .014, IRON, 7, ctx.sd("sg")); tube(b, [P(u, z - .42 + .42 * math.sin(t), .02 + .62 * (1 - math.cos(t))) for t in np.linspace(0, math.pi / 2, 9)], .010, IRON, 6, ctx.sd("sg")); q = (P(u, z - .68, .22), fr[1] @ np.stack([(0, 0, 1), (0, 1, 0), (-1, 0, 0)], 1)); bx(b, q, 0, .66, 0, .56, -.02, .02, P_CREAM, ctx.sd("sb"), r=.006, shade=.6); [bx(b, q, a, c, d, e, -.028, .028, pm, ctx.sd("sf"), g_, r=.004) for a, c, d, e, g_ in ((-.02, .04, -.02, .58, "v"), (.62, .68, -.02, .58, "v"), (.04, .62, -.02, .04, "u"), (.04, .62, .52, .58, "u"))]; [tube(b, [P(u, z - .10, .32 + d), P(u, z, .32 + d)], .006, IRON, 5, ctx.sd("sh")) for d in (0, .46)]
    elif T == "tie_plates":
        for u in f["at"]:
            for a in (math.pi / 4, -math.pi / 4): O, R = fr; d = np.array([math.cos(a), math.sin(a)]) * .24; strut(b, R @ np.array([u - d[0], f["z"] - d[1], .018 + (a < 0) * .004]) + O, R @ np.array([u + d[0], f["z"] + d[1], .018 + (a < 0) * .004]) + O, .06, .022, IRON, ctx.sd("tp"), up=R[:, 2], r=.004, grime=.7)
            c = P(u, f["z"], .035); blob(b, c, (.04, .04, .04), IRON, ctx.sd("tn"), 2, amp=.05)
    elif T == "piles": e = f.get("inset", .35); piles(ctx, r0[0] + e - f.get("out_w", 0), r0[1] - e + f.get("out_e", 0), r0[2] + e - f.get("out_s", 0), r0[3] - e + f.get("out_n", 0), -.20, (lambda x, y: gz(x, y) - .5) if f.get("bottom") == "ground" else f.get("bottom", -3.0), f["nx"], f["ny"], f.get("rad", .14), water=f.get("water"), new=f.get("new", ()))
    elif T == "truss":
        ze = w["floors"] * H; ax = f.get("axis", "x"); run = (r0[1] - r0[0]) if ax == "x" else (r0[3] - r0[2]); p_ = math.radians(w["roof"]["pitch_deg"]); sc = f.get("sect", .17); apex = ze + run / 2 * math.tan(p_) - (.13 + sc * .55) / math.cos(p_)          # under the deck and the common rafters
        for q in f["at"]: truss(ctx, *(((r0[0] + .05, q), (r0[1] - .05, q)) if ax == "x" else ((q, r0[2] + .05), (q, r0[3] - .05))), ze - f.get("drop", .0) - .02, apex, math.tan(p_), sc)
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
        for i_, x in enumerate(np.linspace(r0[0] + .4, r0[1] - .4, f["nx"])):
            for j_, y in enumerate(np.linspace(r0[2] + .4, r0[3] - .4, f["ny"])):
                if [i_, j_] in f.get("skip", ()): continue
                g = gz(x, y); top = -.42; zz = [g - .3, g + .02, top - .16, top - .15, top - .06, top]; tube(b, [(x, y, z) for z in zz], np.array([.26, .23, .15, .30, .33, .16]), LIME, 12, ctx.sd("sd"), amp=.012, freq=4, grime=.5, moss=.18); ctx.hbox(x - .22, x + .22, y - .22, y + .22, g - .3, top)
            strut(b, (x, r0[2] - .06, -.32), (x, r0[3] + .06, -.32), .22, .22, TIMBER, ctx.sd("sb"), r=.014, jit=.004, grime=.5)
    elif T == "terrace":                                     # retained terrace against one side of the house
        u0, u1, d, z = f["u0"], f["u1"], f["dep"], f.get("z", -.15); O, R = fr; lo = base; q = (P(u0, 0, d), R); wf = damp(ctx, q, gz(*P(u0, 0, d)[:2]), 99.); surf(ctx, q, 0, u1 - u0, lo, z - .10, [], RUBBLE, .016, .3, wf)
        for o_, out in ((P(u0, 0, 0), -1), (P(u1, 0, d), 1)): surf(ctx, frame(o_, R[:, 0] * out), 0, d, lo, z - .10, [], RUBBLE, .016, .3, wf)
        n = max(2, int(round((u1 - u0) / .8))); [bx(b, fr, u0 + (u1 - u0) * i / n - (.05 if i == 0 else 0), u0 + (u1 - u0) * (i + 1) / n - .006 + (.05 if i == n - 1 else 0), z - .12, z + .004, d - .34, d + .05, LIME, ctx.sd("tc"), hewn=True, r=.018, moss=.2) for i in range(n)]
        m = max(1, int(round((d - .34) / .8))); [bx(b, fr, a, c, z - .12, z + .004, (d - .34) * i / m, (d - .34) * (i + 1) / m - .006, LIME, ctx.sd("tc"), hewn=True, r=.018, moss=.2) for i in range(m) for a, c in ((u0 - .05, u0 + .30), (u1 - .30, u1 + .05))]
        x = sorted([P(u0 + .30, 0, 0)[0], P(u1 - .30, 0, d - .34)[0]]); y = sorted([P(u0 + .30, 0, 0)[1], P(u1 - .30, 0, d - .34)[1]]); flag_floor(ctx, *x, *y, z, .60, hull=False, moss=.2); ctx.hull(fr, u0, u1, lo, z, 0, d)
    elif T == "porch_steps":                                 # flight running straight out from a door or deck edge
        u, W, zt, off = f["u"], f.get("w", 1.2), f.get("top", 0.), f.get("off", 0.); tr = f.get("tread", .29); O, R = fr; run = 0.; zg = gz(*P(u, 0, off)[:2])
        for _ in range(3): zg = f.get("to", gz(*P(u, 0, off + run)[:2])); n = max(1, int(round((zt - zg) / .175))); run = (n - 1) * tr
        rise = (zt - zg) / n; ud = -R[:, 2]; stair(ctx, (P(u + W, zg, off + run), np.stack([ud, (0, 0, 1), np.cross(ud, (0, 0, 1))], 1)), W, n - 1, rise, tr, f.get("kind", "stone"), f.get("kind", "stone") == "stone", rail=f.get("rail")); info.setdefault("stairs", []).append(dict(rise=rise, tread=tr, run=run, u=(u, u + W), side=f["side"], wing=w["name"]))
        if f.get("kind", "stone") == "stone": bx(b, fr, u + .02, u + W - .02, zg - .4, zg + .06, off + .02, off + run - .02, RUBBLE, ctx.sd("pf"), r=0, grime=.6)
    elif T == "bellcote":                                    # stone gable bell frame standing on the wall head
        u, Wb, dp, op = f["u"], f.get("w", 1.5), .52, f.get("open", .74); zr = info["ridges"][w["name"]]; tn_ = math.tan(math.radians(w["roof"]["pitch_deg"])); zb = zr - Wb / 2 * tn_ - .25; zo = zr + .20; zs = zo + f.get("h", 1.15); w0, w1 = -.41, .11; K = dict(hewn=True, r=.015, grime=.5, moss=.08)
        n = max(2, int(round((zo - zb) / .30))); [bx(b, fr, u - Wb / 2, u + Wb / 2, zb + (zo - zb) * i / n + .002, zb + (zo - zb) * (i + 1) / n - .002, w0, w1 + (.03 if i == n - 1 else 0), LIME, ctx.sd("bcb"), **K) for i in range(n)]; m = max(3, int(round((zs - zo) / .28)))
        for s_ in (-1, 1): a, c = sorted((u + s_ * op / 2, u + s_ * Wb / 2)); [bx(b, fr, a + .012 * (i % 2), c - .012 * (i % 2), zo + (zs - zo) * i / m + .002, zo + (zs - zo) * (i + 1) / m - .002, w0 + .03, w1 - .02, LIME, ctx.sd("bcp"), **K) for i in range(m)]
        bx(b, fr, u - Wb / 2 - .05, u + Wb / 2 + .05, zs, zs + .26, w0, w1 + .02, LIME, ctx.sd("bcl"), **K); q = np.array([(u - Wb / 2 + .02, zs + .25), (u + Wb / 2 - .02, zs + .25), (u, zs + .25 + Wb * .36)]); O, R = fr; prism(b, q, (O + R[:, 2] * w1, R), w1 - w0, LIME, ctx.sd("bct"), grime=.45)
        for s_ in (-1, 1): strut(b, P(u + s_ * (Wb / 2 + .08), zs + .24, (w0 + w1) / 2), P(u - s_ * .03, zs + .30 + Wb * .38, (w0 + w1) / 2), w1 - w0 + .12, .075, LIME, ctx.sd("bcc"), up=(0, 0, 1), r=.010, grime=.5, moss=.15)
        c = P(u, zs - .10, (w0 + w1) / 2); bell(ctx, *c, f.get("r", .24), op / 2 + .06); ctx.hull(fr, u - Wb / 2, u + Wb / 2, zb, zs + .26, w0, w1)
    elif T == "emblem": emblem(ctx, fr, f["u"], f["z"], f.get("r", .55))
    elif T == "winder_stair" and f.get("turn") == "cw":                                # the same stair mirrored across the diagonal: up along the west side first
        sub = Ctx(ctx.sd("cw"), ctx.sun); r4 = info["floors"][0]["inner"]; i2 = dict(info, floors=[dict(info["floors"][0], inner=(r4[2], r4[3], r4[0], r4[1]))] + info["floors"][1:], stairs=[]); feature(sub, sp, i2, dict(f, turn="ccw"), gz, base, paint); info.setdefault("stairs", []).extend(i2["stairs"]); q = sub.b; sw = lambda p: (p[1], p[0], p[2])
        for i in range(len(q.V)):                                                      # a mirror image turns the faces inside out: reverse their corner order
            o_ = np.where(q.F[i][:, 3:4] < 0, [[2, 1, 0, 3]], [[3, 2, 1, 0]]); q.V[i], q.F[i], q.U[i] = q.V[i][:, [1, 0, 2]], np.take_along_axis(q.F[i], o_, 1), np.take_along_axis(q.U[i], o_[..., None], 1)
        b.merge(q); ctx.hulls += [[sw(p) for p in h] for h in sub.hulls]; ctx.clear += [(n_, list(sw(lo)), list(sw(hi))) for n_, lo, hi in sub.clear]; ctx.solids += sub.solids
    elif T == "winder_stair":
        ri = info["floors"][0]["inner"]; rv = f.get("revs", w["floors"] - 1); wd = f.get("w", 1.0); nt = f.get("treads", 3); rise, tr, nw = winder(ctx, *ri, 0., H, rv, wd, nt); info.setdefault("stairs", []).append(dict(rise=rise, tread=tr, run=tr * nt, side="in", wing=w["name"])); zt = rv * H; f0 = (np.zeros(3), np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0.]]))
        cut = .44                                                                       # the slab stops short over the last flight, so that a 1.92 m tall body passes below it
        for a, c, d, e_ in ((ri[0] + wd - .02, nw[1], ri[2] - .06, ri[2] + wd), (nw[1], ri[1] + .06, ri[2] - .06, ri[2] + wd - cut), (nw[0], nw[1], nw[2] - .01, nw[3])): bx(b, f0, a, c, zt - .12, zt, -e_, -d, LIME, ctx.sd("lk"), hewn=True, r=.012); ctx.hbox(max(a, ri[0]), min(c, ri[1]), max(d, ri[2]), e_, zt - .12, zt)      # lookout floor over the first flight and the newel
        for p, q in (((ri[1], nw[2] - cut - .05), (nw[1], nw[2] - cut - .05)), ((nw[1] - .05, nw[2] - cut), (nw[1] - .05, nw[3])), ((nw[1], nw[3] - .05), (nw[0], nw[3] - .05)), ((nw[0] + .05, nw[3]), (nw[0] + .05, nw[2]))): railing(ctx, (*p, zt), (*q, zt), .98, "baluster")
    elif T == "bench": u0, u1 = f["u0"], f["u1"]; g = gz(*P(u0, 0, .3)[:2]); bx(b, fr, u0, u1, g + .38, g + .46, .08, .50, TIMBER if f.get("mat") == "timber" else LIME, ctx.sd("bn"), hewn=f.get("mat") != "timber", step=.4); [bx(b, fr, u - .11, u + .11, g - .2, g + .385, .12, .46, LIME, ctx.sd("bl"), hewn=True, step=.4) for u in (u0 + .25, u1 - .25)]; ctx.hull(fr, u0, u1, g, g + .46, .05, .5)
    elif T == "louver_vent":
        for u in f["at"]: W, h, z = f.get("w", .7), f.get("h", .5), f["z"]; q = (P(u - W / 2, z, .012), fr[1]); [bx(b, q, a, c, d, e, -.03, .03, pm, ctx.sd("lv"), g_, r=.004) for a, c, d, e, g_ in ((-.06, 0, -.06, h + .06, "v"), (W, W + .06, -.06, h + .06, "v"), (0, W, -.06, 0, "u"), (0, W, h, h + .06, "u"))]; bx(b, q, 0, W, 0, h, -.028, -.018, GRIT, 4, r=0, grime=1.); [box(b, (W, .07, .010), q[1] @ np.array([W / 2, h * (i + .5) / int(h / .07), -.002]) + q[0], q[1] @ rot("x", math.radians(42)), pm, ctx.sd("ll"), r=0) for i in range(int(h / .07))]

def emblem(ctx, fr, u, z, r):
    """Original civic mark of Bellmouth: half a sun standing on the water line, set in a stone roundel."""
    b = ctx.b; O, R = fr; t = np.linspace(0, 2 * math.pi, 28, endpoint=False); f = lambda w: (O + R[:, 2] * w, R); prism(b, np.stack([u + r * np.cos(t), z + r * np.sin(t)], 1), f(.035), .07, LIME, ctx.sd("em"), back=False, grime=.5); n = 16
    for k in range(n): a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n; q = np.array([(u + q_ * math.cos(a), z + q_ * math.sin(a)) for q_, a in ((r - .02, a0), (r + .13, a0), (r + .13, a1), (r - .02, a1))]); stone(b, inset_poly(q, .003), fr, .075, .10, LIME, ctx.sd("er"), .06, rr=.014, dome=.003, amp=.002, corner=.012, back=False, grime=.45)
    h = z - r * .22; t = np.linspace(0, math.pi, 17); prism(b, np.stack([u + r * .36 * np.cos(t), h + r * .36 * np.sin(t)], 1), f(.075), .05, COPPER, ctx.sd("es"), back=False, grime=.3)
    for k in range(7): a = math.pi * (k + .5) / 7; d = np.array([math.cos(a), math.sin(a)]); l = r * (.80 if k % 2 == 0 else .68); p, q = np.array([u, h]) + d * r * .46, np.array([u, h]) + d * min(l, r * .84); strut(b, R @ np.array([*p, .055]) + O, R @ np.array([*q, .055]) + O, .035, r * .085, LIME, ctx.sd("ey"), up=R @ np.array([-d[1], d[0], 0]), r=.006)
    for k, (dz, hw) in enumerate(((0, .86), (.17, .78), (.34, .62))): bx(b, fr, u - r * hw, u + r * hw, h - r * dz - r * .045, h - r * dz + r * .045, .02, .072 - .008 * k, LIME, ctx.sd("ew"), r=.006)

def bell(ctx, x, y, z, r, yoke=None):
    """Cast bell hung from a yoke: outer and inner skin swept from a profile."""
    p = np.array([(.10, 0), (.34, -.03), (.44, -.16), (.50, -.45), (.62, -.78), (.92, -1.02), (1., -1.08), (.93, -1.08), (.56, -.76), (.44, -.45), (.30, -.10), (.02, -.08)]) * r; n = 20; th = np.arange(n) * 2 * np.pi / n; m = len(p); V = np.array([[x + a * math.cos(t), y + a * math.sin(t), z + h] for a, h in p for t in th]); i, j = np.meshgrid(np.arange(m - 1), np.arange(n), indexing="ij"); i, j = i.ravel(), j.ravel(); j1 = (j + 1) % n; s = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    F = np.stack([i * n + j, (i + 1) * n + j, (i + 1) * n + j1, i * n + j1], 1); U = np.stack([np.c_[j / n * 2 * np.pi * r, s[i]], np.c_[j / n * 2 * np.pi * r, s[i + 1]], np.c_[(j + 1) / n * 2 * np.pi * r, s[i + 1]], np.c_[(j + 1) / n * 2 * np.pi * r, s[i]]], 1); ctx.b.add(V, F, U, [.05, 0, .4, .5], COPPER); yk = yoke or r * 1.6; strut(ctx.b, (x - yk, y, z + .06), (x + yk, y, z + .06), .11, .13, TIMBER, ctx.sd("yk"), r=.01); tube(ctx.b, [(x, y, z), (x + .01, y, z - r * .6), (x + .02, y, z - r * 1.08)], np.array([.012, .014, .04]), IRON, 8, ctx.sd("clp"))

def merge_boxes(H, eps=2e-3):
    """Join axis-parallel collision boxes that share a whole face (walls of stacked storeys, floors either side of a beam): fewer bodies, same solid."""
    B, rest = [], []
    for h in H:
        q = np.array(h, float); lo, hi = q.min(0), q.max(0); (B if len(q) == 8 and np.all((np.abs(q - lo) < 1e-6) | (np.abs(q - hi) < 1e-6)) else rest).append(np.stack([lo, hi]) if len(q) == 8 and np.all((np.abs(q - lo) < 1e-6) | (np.abs(q - hi) < 1e-6)) else h)
    i = 0
    while i < len(B):
        for j in range(i + 1, len(B)):
            a, b = B[i], B[j]; same = (np.abs(a - b) < eps).all(0)
            if same.sum() >= 2 and all(same[k] or (a[0, k] <= b[1, k] + eps and b[0, k] <= a[1, k] + eps) for k in range(3)): B[i] = np.stack([np.minimum(a[0], b[0]), np.maximum(a[1], b[1])]); B.pop(j); i = -1; break
        i += 1
    return rest + [[(x, y, z) for x in b[:, 0] for y in b[:, 1] for z in b[:, 2]] for b in B]

def walk_box(ctx, name, fr, o, t):
    """Clear volume of an open passage: full width when square, a 1.0 m wide lane up to the soffit when arched."""
    r = o.get("arch", 0); c, h = (o["x0"] + o["x1"]) / 2, (o["x1"] - o["x0"]) / 2 - .03; h = min(h, .5) if r else h; top = float(arch_z(np.array(c + h), o["x0"], o["x1"], o["z1"] - r, r)) if r else o["z1"]
    ctx.clear_box(name, fr, c - h, c + h, o["z0"] + .02, top - .03, -t - .02, .3)

def shutter_room(o, ops, L):
    """True when both open leaves (half the window width each) stay on the wall and clear of the neighbouring openings and their trim."""
    a, c = o["x0"] - (o["x1"] - o["x0"]) / 2, o["x1"] + (o["x1"] - o["x0"]) / 2
    return a > .02 and c < L - .02 and not any(q is not o and q["x0"] - .05 < c and q["x1"] + .05 > a and q["z0"] < o["z1"] and q["z1"] > o["z0"] for q in ops)

def door_points(info, doors=True):
    """Every walkable opening as a connection point: middle of the threshold on the outer wall face, direction pointing out of the building."""
    P = []; seen = {}
    for w in info["walls"]:
        for o in w["ops"]:
            if o["type"] in (("door", "double_door") if doors else ()) + ("opening", "arch_open"): O, R = w["frame"]; p = R @ np.array([(o["x0"] + o["x1"]) / 2, o["z0"], 0]) + O; k = f'{w["wing"]}_{w["side"]}_floor{w["floor"]}_{o["type"]}'; seen[k] = seen.get(k, 0) + 1; P.append((k + (f"_{seen[k]}" if seen[k] > 1 else ""), tuple(round(float(x), 3) for x in p), tuple(int(round(float(x))) for x in R[:, 2])))
    return P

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
