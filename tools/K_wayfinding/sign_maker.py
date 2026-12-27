"""Sign faces, the icon sheet and the style sheet, all from the same shapes (Python 3 with numpy and Pillow).

    python tools/K_wayfinding/sign_maker.py sign examples/signs.json --out my_signs        every sign of a list: SVG, colour with alpha, paint mask, data
    python tools/K_wayfinding/sign_maker.py icons --out my_icons                            one SVG for each icon, one 2048 px mask with a table of places
    python tools/K_wayfinding/sign_maker.py sheet --out style_sheet                         the style sheet as SVG and PNG
    python tools/K_wayfinding/sign_maker.py quick --kind way --text "NORTH QUAY" --icon harbour --arrow right --frame ORRA-1983_MarketArrow_Blank --out my_signs

A sign has either "size" (metres, then its board is painted too) or "frame" (a finished sign without words from frames.csv; then only the paint is made, transparent around it, light or dark as the board needs)."""
import argparse, csv, json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import glyphs as G
KIND = {  # what the sign is about: board colour, colour of the writing, form of the board
    "way": ("directions, quarters, crossings", "#2f4552", "#efe7d2", "arrow board"), "public": ("open to everybody: water, clinic, school, library", "#2f4b3f", "#efe7d2", "board with round corners"), "trade": ("shops, workshops, harbour work", "#e8dcc0", "#2b2a26", "oval"),
    "care": ("take care", "#c99a3c", "#2b2a26", "board with cut corners"), "closed": ("closed, no way through", "#7d3a2b", "#efe7d2", "oval"), "land": ("farms, wood, plots, survey line", "#b9ad95", "#2b2a26", "stone or plain wood")}
SHAPE = dict(way="arrow", public="round_corners", trade="oval", care="cut_corners", closed="oval", land="plain")
QUARTER = ["#2f4552", "#7d3a2b", "#2f4b3f", "#8a6a2c", "#5b4a63", "#41687a", "#6d5a45", "#59702f", "#3c3b38"]          # third clue after number and notches
LIGHT = dict(sun=(1., .72, .46), shade=(.20, .245, .33))          # share of light that reaches the board: low amber sun, cool shadow
HARD = ["cross", "crescent", "star with five or six points", "wheel with eight spokes", "hooked cross", "hand with an eye"]


class Wrong(Exception): pass
def rgb(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
def linear(v): v /= 255; return v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4
def bright(h, light=(1, 1, 1)): return sum(k * linear(v) * l for k, v, l in zip((.2126, .7152, .0722), rgb(h), light))
def contrast(a, b, light=(1, 1, 1), glare=.05): x, y = sorted((bright(a, light), bright(b, light))); return (y + glare * max(light)) / (x + glare * max(light))
def reads_to(cap_m, wide=2560, fov=90, px=12): return cap_m * wide / (2 * math.tan(math.radians(fov / 2))) / px          # metres at which a capital is still px pixels high in the middle of the picture


class Face:
    """Shapes in metres, origin in the middle of the sign."""
    def __init__(s, w, h): s.w, s.h, s.layers = w, h, []
    def layer(s, name, color): s.layers.append((name, color, [], [])); return s.layers[-1]
    def icon(s, L, name, x, y, size, turn=0., mirror=False):
        if name not in G.G: raise Wrong("no icon %r; there are %s" % (name, ", ".join(sorted(G.G))))
        c, d = math.cos(math.radians(turn)), math.sin(math.radians(turn)); f = lambda p: (x + size * ((-p[0] if mirror else p[0]) * c - p[1] * d), y + size * ((-p[0] if mirror else p[0]) * d + p[1] * c)); st, ar = G.G[name](); L[2].extend(([f(p) for p in q], w * size) for q, w in st); L[3].extend([f(p) for p in q] for q in ar)
    def text(s, L, t, x, y, cap, left=True):
        try: st, w = G.text(t)
        except ValueError as e: raise Wrong(str(e))
        x0 = x if left else x - w * cap / 2; L[2].extend(([(x0 + a * cap, y + (b - .5) * cap) for a, b in q], lw * cap) for q, lw in st); return w * cap


def board(shape, w, h):
    a, b = w / 2, h / 2; r = min(w, h) * .14; c = lambda x, y, d: [(x + r * math.cos(math.radians(d + i * 15)), y + r * math.sin(math.radians(d + i * 15))) for i in range(7)]
    if shape == "arrow": t = min(h * .42, w * .3); return [(-a, -b), (a - t, -b), (a, 0), (a - t, b), (-a, b)]
    if shape == "arrow_left": return [(-x, y) for x, y in board("arrow", w, h)][::-1]
    if shape == "round_corners": return c(a - r, b - r, 0) + c(-a + r, b - r, 90) + c(-a + r, -b + r, 180) + c(a - r, -b + r, 270)
    if shape == "cut_corners": k = min(w, h) * .22; return [(-a + k, -b), (a - k, -b), (a, -b + k), (a, b - k), (a - k, b), (-a + k, b), (-a, b - k), (-a, -b + k)]
    if shape == "oval": return [(a * math.copysign(abs(math.cos(t)) ** .75, math.cos(t)), b * math.copysign(abs(math.sin(t)) ** .75, math.sin(t))) for t in (2 * math.pi * i / 96 for i in range(96))]
    if shape == "plain": return [(-a, -b), (a, -b), (a, b), (-a, b)]
    raise Wrong("no board form " + shape)


def quarter(F, n, x, y, s, name="quarter"):
    """Tile of a quarter: number, and as many notches along its lower edge, so that it can also be felt and told apart without colours."""
    if n not in range(1, 10): raise Wrong("quarters go from 1 to 9")
    R = F.layer(name + " rim", "#efe7d2"); L = F.layer(name + " tile", QUARTER[n - 1]); P = [(-.46, .5), (.46, .5), (.5, .46), (.5, -.5)]; g = 1 / 9.; k = [(-n / 2 + .5 + i) * g for i in range(n)][::-1]
    for c in k: P += [(c + .032, -.5), (c + .032, -.39), (c - .032, -.39), (c - .032, -.5)]
    P += [(-.5, -.5), (-.5, .46)]; U = [(-.54, .56), (.54, .56), (.56, .54), (.56, -.56), (-.56, -.56), (-.56, .54)]; L[3].append([(x + a * s, y + b * s) for a, b in P]); R[3].append([(x + a * s, y + b * s) for a, b in U]); T = F.layer(name + " number", "#efe7d2"); F.text(T, str(n), x, y + .055 * s, .56 * s, False)


def frames():
    p = os.path.join(HERE, "frames.csv")
    if not os.path.exists(p): return {}
    with open(p, encoding="utf-8") as f: return {r["frame"]: r for r in csv.DictReader(f)}


def make(q):
    """One sign from its description. Rows are set from the top; each has arrow, icon, quarter and text, all optional."""
    unknown = set(q) - {"name", "kind", "frame", "size", "rows", "note", "color", "text_color"}
    if unknown: raise Wrong("unknown words in the sign: " + ", ".join(sorted(unknown)))
    if not re.fullmatch(r"[A-Za-z0-9_]+", q.get("name", "")): raise Wrong("a sign needs a name of letters, digits and _")
    if q.get("kind") not in KIND: raise Wrong("kind must be one of " + ", ".join(KIND))
    if ("frame" in q) == ("size" in q): raise Wrong("give either a frame or a size")
    fr = None
    if "frame" in q:
        fr = frames().get(q["frame"])
        if not fr: raise Wrong("frame %s is not in frames.csv" % q["frame"])
        w, h = float(fr["field_w_m"]), float(fr["field_h_m"])
    else: w, h = q["size"]
    rows = q.get("rows") or []
    if not rows: raise Wrong("a sign without rows says nothing")
    bg = fr["board_color"] if fr else q.get("color", KIND[q["kind"]][1]); fg = q.get("text_color") or (max(("#efe7d2", "#2b2a26"), key=lambda c: contrast(c, bg)) if fr else KIND[q["kind"]][2]); F = Face(w, h); left = any(r.get("arrow") in ("left", "bend_left") for r in rows); right = any(r.get("arrow") in ("right", "bend_right") for r in rows); shape = SHAPE[q["kind"]]; x0, x1 = -w / 2, w / 2
    if not fr:
        if shape == "arrow": shape = "arrow_left" if left and not right else "arrow" if right and not left else "plain"
        F.layer("board", bg)[3].append(board(shape, w, h)); b = F.layer("rim", fg); P = board(shape, w - .05 * min(w, h) * 2, h - .05 * min(w, h) * 2); b[2].append((P + P[:2], .022 * min(w, h)))
        if shape.startswith("arrow"): t = min(h * .42, w * .3) * .55; x0, x1 = (x0 + t, x1) if shape == "arrow_left" else (x0, x1 - t)
        if shape == "oval": x0, x1 = x0 * .86, x1 * .86
    pad = .06 * min(w, h) if fr else .13 * min(w, h); side = pad if fr else .19 * min(w, h); x0, x1 = x0 + side, x1 - side; rh = (h - 2 * pad) / len(rows); P = F.layer("writing", fg); caps = []; W = x1 - x0; many = len(rows) > 1
    for r in rows:
        bad = set(r) - {"arrow", "icon", "quarter", "text"}
        if bad: raise Wrong("unknown words in a row: " + ", ".join(sorted(bad)))
        if r.get("arrow") not in (None, "left", "right", "up", "down", "bend_left", "bend_right"): raise Wrong("no arrow " + str(r["arrow"]))
        if r.get("icon") and r.get("quarter"): raise Wrong("a row has an icon or a quarter, not both")
    first = lambda r: r.get("arrow") in ("left", "bend_left", "up", "down"); last = lambda r: r.get("arrow") in ("right", "bend_right"); pic = lambda r: r.get("icon") or r.get("quarter")          # columns: arrow, picture, words, arrow
    try: words = [G.text(r["text"])[1] * .62 if r.get("text") else 0. for r in rows]
    except ValueError as e: raise Wrong(str(e))
    A, B, C, E = 1.25 * any(map(first, rows)), 1.25 * any(map(pic, rows)), max(words), 1.25 * any(map(last, rows)); need = A + B + C + E - (0. if C else .25); s = min(.84 * rh, W / need); X = (x0 + x1 - need * s) / 2; Y = X + need * s
    for i, r in enumerate(rows):
        y = h / 2 - pad - rh * (i + .5); a = r.get("arrow")
        if a: F.icon(P, "arrow_bend" if "bend" in a else "arrow", X + s / 2 if first(r) else Y - s / 2, y, s * .86, dict(up=90, down=-90).get(a, 0), "left" in a)
        x = X + A * s
        if r.get("icon"): F.icon(P, r["icon"], x + s / 2, y, s * .94)
        if r.get("quarter"): quarter(F, r["quarter"], x + s / 2, y, s * .90, "quarter %d" % r["quarter"])
        if r.get("text"): F.text(P, r["text"], x + B * s, y, s * .62); caps.append(s * .62)
    low = min(contrast(fg, bg, LIGHT[l]) for l in LIGHT); d = dict(name=q["name"], kind=q["kind"], frame=q.get("frame"), size_m=[round(w, 3), round(h, 3)], text=[r["text"] for r in rows if r.get("text")], capital_height_m=round(min(caps), 4) if caps else None, icon_height_m=round(s * .94, 4), contrast=round(contrast(fg, bg), 2), contrast_worst_light=round(low, 2), readable_to_m={"2560 px wide": round(reads_to(min(caps) if caps else s * .5), 1), "3440 px wide": round(reads_to(min(caps) if caps else s * .5, 3440), 1)}, board="part of the frame, material " + fr["material"] if fr else shape, note=q.get("note", ""))
    if fr: d["place_in_frame"] = dict(from_pivot_m=[float(fr["x_m"]), round(float(fr["y_m"]) - .002, 4), float(fr["z_m"])], unreal_cm=[round(100 * float(fr["x_m"]), 1), round(-100 * float(fr["y_m"]) + .2, 2), round(100 * float(fr["z_m"]), 1)], faces="-Y, in Unreal +Y")
    e = []
    if caps and min(caps) < .02: e.append("letters are only %.0f mm high" % (1000 * min(caps)))
    if low < 3.5: e.append("contrast in the worst light is only %.1f" % low)
    d["remarks"] = e; return F, d


def svg(F, title, ground=None):
    k = 1000; pt = lambda P: " ".join("%.1f,%.1f" % ((x + F.w / 2) * k, (F.h / 2 - y) * k) for x, y in P); o = ['<svg xmlns="http://www.w3.org/2000/svg" width="%.0fmm" height="%.0fmm" viewBox="0 0 %.0f %.0f">' % (F.w * k, F.h * k, F.w * k, F.h * k), "<title>%s</title>" % title]
    if ground: o.append('<rect width="100%%" height="100%%" fill="%s"/>' % ground)
    for n, c, st, ar in F.layers: o.append('<g id="%s" fill="none" stroke="%s" stroke-linecap="round" stroke-linejoin="round">' % (n.replace(" ", "_"), c)); o += ['<polygon points="%s" fill="%s" stroke="none"/>' % (pt(P), c) for P in ar] + ['<polyline points="%s" stroke-width="%.1f"/>' % (pt(P), w * k) for P, w in st] + ["</g>"]
    return "\n".join(o + ["</svg>\n"])


def paint(F, w, h, only=None):
    """RGBA picture, four times finer inside. Colour runs on under the clear parts, so that small mips get no dark rim."""
    from PIL import Image, ImageDraw
    k = 4; M = Image.new("L", (w * k, h * k), 0); C = Image.new("RGB", (w * k, h * k), rgb(F.layers[-1][1])); sx, sy = w * k / F.w, h * k / F.h; f = lambda P: [((x + F.w / 2) * sx, (F.h / 2 - y) * sy) for x, y in P]
    for n, c, st, ar in F.layers:
        if only and not only(n): continue
        m = Image.new("L", M.size, 0); d = ImageDraw.Draw(m)
        for P in ar: d.polygon(f(P), fill=255)
        for P, lw in st:
            Q = f(P); r = lw * sx / 2; d.line(Q, fill=255, width=max(1, round(2 * r)))
            for x, y in Q: d.ellipse((x - r, y - r, x + r, y + r), fill=255)
        C.paste(rgb(c), mask=m); M.paste(255, mask=m)
    return C.resize((w, h), Image.LANCZOS), M.resize((w, h), Image.LANCZOS)


def pixels(w, h, per_m=512, top=2048): k = min(per_m, top / max(w, h)); return tuple(max(16, int(math.ceil(v * k / 4)) * 4) for v in (w, h))


def save_sign(q, out, per_m=1024):
    F, d = make(q); os.makedirs(out, exist_ok=True); b = os.path.join(out, "T_BM_Sign_" + d["name"]); W, H = pixels(F.w, F.h, per_m); C, A = paint(F, W, H); C.putalpha(A); C.save(b + "_BC.png", optimize=True); _, M = paint(F, W, H, lambda n: n != "board"); M.save(b + "_M.png", optimize=True); d["pixels"] = [W, H]
    with open(b + ".svg", "w", encoding="utf-8", newline="\n") as f: f.write(svg(F, d["name"]))
    with open(b + ".json", "w", encoding="utf-8", newline="\n") as f: json.dump(d, f, indent=1, ensure_ascii=False); f.write("\n")
    return d


def icons(out):
    from PIL import Image
    os.makedirs(os.path.join(out, "svg"), exist_ok=True); N = sorted(G.G, key=lambda n: (["way", "public", "trade", "care", "land"].index(G.GROUP[n]), list(G.G).index(n))); n = 8; c = 256; A = Image.new("L", (n * c, n * c), 0); R = []
    if len(N) > n * n: raise Wrong("more than %d icons" % (n * n))
    for i, g in enumerate(N):
        F = Face(1.25, 1.25); L = F.layer("icon", "#2b2a26"); F.icon(L, g, 0, 0, 1.); _, M = paint(F, c, c); A.paste(M, (i % n * c, i // n * c)); R.append(dict(index=i, name=g, group=G.GROUP[g], u0=i % n / n, v0=i // n / n, u1=(i % n + 1) / n, v1=(i // n + 1) / n, meaning=G.ABOUT[g]))
        with open(os.path.join(out, "svg", g + ".svg"), "w", encoding="utf-8", newline="\n") as f: f.write(svg(F, g + ": " + G.ABOUT[g]))
    A.save(os.path.join(out, "T_BM_WayfindingIcons_M.png"), optimize=True)
    with open(os.path.join(out, "icons.csv"), "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, list(R[0]), lineterminator="\n"); w.writeheader(); w.writerows(R)
    return R


def sheet(out):
    """The style sheet: one page, drawn with the same shapes."""
    F = Face(2.10, 2.36); ink = F.layer("ink", "#2b2a26"); X, Y = -.97, 1.09; T = lambda t, x, y, cap, L=None: F.text(L or ink, t, x, y, cap)
    T("BELLMOUTH - SIGNS AND ICONS", X, Y, .042); T("STYLE SHEET, WORKING DRAFT. ORIGINAL DRAWINGS, NO FONT FILE.", X, Y - .06, .014); y = Y - .15; T("1 WHAT THE COLOUR AND FORM OF A BOARD MEAN", X, y, .018); y -= .115
    for i, (k, (about, bg, fg, form)) in enumerate(KIND.items()):
        x = X + .155 + (i % 6) * .326; B = F.layer("board " + k, bg); s = "arrow" if k == "way" else SHAPE[k]; B[3].append([(x + a, y + b) for a, b in board(s, .27, .13)]); L = F.layer("on " + k, fg); F.icon(L, dict(way="arrow", public="water", trade="bread", care="deep_water", closed="no_entry", land="farm")[k], x, y, .085); F.text(ink, k, x, y - .095, .016, False); F.text(ink, form, x, y - .122, .0085, False); F.text(ink, "CONTRAST %.1f" % min(contrast(bg, fg, l) for l in LIGHT.values()), x, y - .142, .0085, False)
    y -= .215; T("2 ICONS", X, y, .018); y -= .085; N = list(G.G)
    for i, g in enumerate(N): x = X + .065 + (i % 13) * .1505; v = y - (i // 13) * .165; F.icon(ink, g, x, v, .092); F.text(ink, g.replace("_", " "), x, v - .072, .0085, False)
    y -= .165 * math.ceil(len(N) / 13) - .02; T("3 QUARTERS: NUMBER, NOTCHES, THEN COLOUR", X, y, .018); y -= .10
    for n in range(1, 10): quarter(F, n, X + .08 + (n - 1) * .155, y, .125, "quarter %d" % n)
    ink = F.layer("ink 2", "#2b2a26"); T("AS MANY NOTCHES AS THE NUMBER,", X + 1.42, y + .03, .0105); T("CAN BE FELT IN THE DARK AND READ", X + 1.42, y + .005, .0105); T("WITHOUT SEEING COLOURS", X + 1.42, y - .02, .0105); y -= .135; T("4 LETTERS", X, y, .018); y -= .065; T("ABCDEFGHIJKLMNOPQRSTUVWXYZ", X, y, .048); T("0123456789 - . , : / '", X + 1.18, y, .048); y -= .09; T("5 LAYOUT", X, y, .018); y -= .115
    demo = [dict(name="a", kind="way", size=[.62, .15], rows=[dict(arrow="right", icon="harbour", text="NORTH QUAY")]), dict(name="b", kind="way", size=[.56, .15], rows=[dict(arrow="left", quarter=3, text="LANE 12")]), dict(name="c", kind="care", size=[.62, .15], rows=[dict(icon="tide", text="COVERED AT HIGH TIDE")])]; x = X
    for q in demo: f, _ = make(q); x += f.w / 2; F.layers += [(q["name"] + n, c, [([(a + x, b + y) for a, b in P], w) for P, w in st], [[(a + x, b + y) for a, b in P] for P in ar]) for n, c, st, ar in f.layers]; x += f.w / 2 + .06
    ink = F.layer("ink 3", "#2b2a26"); y -= .12
    for t in ("THE ARROW STANDS ON THE SIDE IT POINTS TO. ICON BEFORE WORD. ONE ROW, ONE PLACE. AT MOST FOUR ROWS.", "CAPITALS ARE 0.62 OF THE ROW, LINES ARE 0.135 OF A CAPITAL. FREE RIM, 0.13 OF THE SHORT SIDE ABOVE AND BELOW, 0.19 LEFT AND RIGHT.", "A CAPITAL OF 10 CM CAN BE READ FROM %.0F M AT 2560 PIXELS AND %.0F M AT 3440 PIXELS WIDTH.".replace("F", "f") % (reads_to(.1), reads_to(.1, 3440))): T(t.upper(), X, y, .0125); y -= .032
    y -= .035; T("6 DIRECTIONS IN A PLACE WHERE THE SUN NEVER MOVES", X, y, .018); y -= .095
    for i, (g, t) in enumerate((("sunward", "SUNWARD"), ("leeward", "LEEWARD"), ("arrow", "ALONG THE SHORE"), ("shift_bell", "SHIFT BELL"), ("quiet", "PEOPLE ARE ASLEEP"))): F.icon(ink, g, X + .06 + i * .39, y, .10); T(t, X + .13 + i * .39, y, .0125)
    y -= .115; T("NEVER USED: " + ", ".join(HARD).upper() + ".", X, y, .010); os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "style_sheet.svg"), "w", encoding="utf-8", newline="\n") as f: f.write(svg(F, "Bellmouth signs and icons", "#f4efe3"))
    from PIL import Image
    C, A = paint(F, 1680, 1888); P = Image.new("RGB", C.size, "#f4efe3"); P.paste(C, mask=A); P.quantize(128).save(os.path.join(out, "style_sheet.png"), optimize=True); return y


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); q = p.add_subparsers(dest="do", required=True); c = q.add_parser("sign"); c.add_argument("list"); c.add_argument("--out", required=True); c.add_argument("--per-m", type=int, default=1024)
    for n in ("icons", "sheet"): c = q.add_parser(n); c.add_argument("--out", required=True)
    c = q.add_parser("quick"); [c.add_argument("--" + n) for n in ("text", "icon", "arrow", "frame", "name")]; c.add_argument("--kind", default="way"); c.add_argument("--quarter", type=int); c.add_argument("--size", help="0.9x0.2"); c.add_argument("--out", required=True); a = p.parse_args(argv)
    try:
        if a.do == "sign":
            with open(a.list, encoding="utf-8") as f: L = json.load(f)
        if a.do == "quick": r = {k: v for k, v in dict(text=a.text, icon=a.icon, arrow=a.arrow, quarter=a.quarter).items() if v}; L = [dict(name=a.name or re.sub(r"\W+", "_", a.text or a.icon or "sign").title(), kind=a.kind, rows=[r], **(dict(frame=a.frame) if a.frame else dict(size=[float(v) for v in (a.size or "0.9x0.2").split("x")])))]
        if a.do in ("sign", "quick"):
            for s in L: d = save_sign(s, a.out, getattr(a, "per_m", 1024)); print("%-28s %.2f x %.2f m  capitals %s mm  contrast %.1f  %s" % (d["name"], *d["size_m"], round(1000 * d["capital_height_m"]) if d["capital_height_m"] else "-", d["contrast_worst_light"], "; ".join(d["remarks"])))
        if a.do == "icons": print("%d icons" % len(icons(a.out)))
        if a.do == "sheet": sheet(a.out); print("style sheet written")
    except (Wrong, OSError, json.JSONDecodeError) as e: print("STOP: %s" % e, file=sys.stderr); return 2
    return 0


if __name__ == "__main__": sys.exit(main())
