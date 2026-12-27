"""python design/R_world_atlas/make_atlas.py          (plain Python 3)
Reads atlas.json, tests it and writes atlas.svg and the tables of README.md. It draws a scheme for discussion: no terrain, no level."""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SQMI = 2.589988
KIND = dict(existing="#c9bfae", sea="#7f97a6", wet="#8fa79b", town="#c98f6b", home="#d9b08c", farm="#b8b878", wood="#6f8a63", upland="#a59f8c", river="#93b0b5", ruin="#9a8fa0")


def area(P): return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1])) / 2
def middle(P): A = area(P); return tuple(sum((a[i] + b[i]) * (a[0] * b[1] - b[0] * a[1]) for a, b in zip(P, P[1:] + P[:1])) / 6 / A for i in (0, 1))


def inside(p, P):
    r = False
    for a, b in zip(P, P[1:] + P[:1]):
        if (a[1] > p[1]) != (b[1] > p[1]) and p[0] < (b[0] - a[0]) * (p[1] - a[1]) / (b[1] - a[1]) + a[0]: r = not r
    return r


def check(A):
    out = []; say = lambda n, ok, t="": out.append((n, bool(ok), t)); V = A["points"]; D = A["districts"]; Q = {d["id"]: [V[p] for p in d["outline"]] for d in D}; w, h = A["extent_km"]
    total = sum(area(p) for p in Q.values()); say("areas add up to the whole", abs(total - w * h) < 1e-6 and min(area(p) for p in Q.values()) > 0, "%.2f km2 = %.2f sq mi" % (total, total / SQMI))
    E = {}
    for d in D:
        for a, b in zip(d["outline"], d["outline"][1:] + d["outline"][:1]): E[(a, b)] = E.get((a, b), 0) + 1
    edge = lambda a, b: any(abs(V[a][i] - v) < 1e-9 and abs(V[b][i] - v) < 1e-9 for i, v in ((0, 0), (0, w), (1, 0), (1, h)))
    say("districts neither overlap nor leave gaps", all(n == 1 and ((b, a) in E or edge(a, b)) for (a, b), n in E.items()), "%d districts, %d borders" % (len(D), sum((b, a) in E for a, b in E) // 2))
    x = [d for d in D if d["kind"] == "existing"]; say("the present map stays as it is", len(x) == 1 and abs(area(Q[x[0]["id"]]) / SQMI - 2) < .01, "%.2f sq mi, one block, no new buildings" % (area(Q[x[0]["id"]]) / SQMI))
    P = {p["id"]: p for p in A["places"]}; say("every place lies in its district", all(inside(p["at"], Q[p["district"]]) for p in P.values()), "%d places" % len(P))
    G = {}
    for r in A["routes"]:
        if r["type"] == "boat": continue
        for a, b in zip(r["via"], r["via"][1:]): l = math.dist(P[a]["at"], P[b]["at"]) * r.get("winding", 1.2); G.setdefault(a, {})[b] = G.setdefault(b, {})[a] = min(l, G.get(a, {}).get(b, 9e9))
    s = A["start"]; far = {s: 0.}; todo = [s]
    while todo:
        a = min(todo, key=far.get); todo.remove(a)
        for b, l in G.get(a, {}).items():
            if far[a] + l < far.get(b, 9e9): far[b] = far[a] + l; todo.append(b) if b not in todo else None
    say("every place can be reached by land", len(far) == len(P), "farthest: %s, %.1f km" % max(((P[k]["name"], v) for k, v in far.items()), key=lambda t: t[1]))
    ways = {k: len(v) for k, v in G.items()}; dead = [P[k]["name"] for k, n in ways.items() if n == 1]; say("few dead ends", len(dead) <= 3, ", ".join(dead) or "none")
    L = [p for p in P.values() if p.get("landmark") and p["district"] != x[0]["id"]]; gap = {p["id"]: min(math.dist(p["at"], q["at"]) for q in L if q is not p) for p in L}; say("the next landmark is never far", max(gap.values()) < 1.4, "greatest distance %.2f km between neighbours in the new area" % max(gap.values()))
    g = lambda k: sum(area(Q[d["id"]]) for d in D if d["kind"] in k) / total; new = total - area(Q[x[0]["id"]]); b = sum(d.get("quarters_ha", 0) for d in D) / 100
    say("buildings stay a small part of the new land", b / new < .05, "%.0f ha of building quarters = %.1f %% of the %.1f km2 of new area" % (b * 100, 100 * b / new, new)); say("every new district has a reason to go there", all(d.get("why") and d.get("daily") for d in D if d["kind"] != "existing"))
    say("rows of the catalogue are named for every new district", all(d.get("rows") and all(1 <= r <= 500 for r in d["rows"]) for d in D if d["kind"] not in ("existing",)))
    return out, Q, P, far


def svg(A, Q, P):
    w, h = A["extent_km"]; k = 260; W, H = w * k + 40, h * k + 120; X = lambda p: (20 + p[0] * k, 20 + (h - p[1]) * k); pt = lambda L: " ".join("%.1f,%.1f" % X(p) for p in L)
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="sans-serif" fill="#2b2b28">' % (W, H), '<rect width="%d" height="%d" fill="#f4f0e6"/>' % (W, H)]
    for d in A["districts"]: o.append('<polygon points="%s" fill="%s" stroke="#f4f0e6" stroke-width="3" stroke-linejoin="round"/>' % (pt(Q[d["id"]]), KIND[d["kind"]]))
    for r in A["routes"]:
        L = r.get("line") or [P[i]["at"] for i in r["via"]]; s = dict(road=("#4a4037", 5, ""), path=("#4a4037", 2.5, "8 5"), rail=("#2e4a3d", 4, "14 4"), boat=("#33505e", 3, "2 7"))[r["type"]]; o.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" stroke-dasharray="%s" stroke-linejoin="round" stroke-linecap="round"/>' % (pt(L), *s))
    o.append('<polyline points="%s" fill="none" stroke="#4f7380" stroke-width="9" stroke-linejoin="round" stroke-linecap="round" opacity=".75"/>' % pt(A["river"]))
    for d in A["districts"]:
        x, y = X(d.get("label", middle(Q[d["id"]]))); n = d["name"].split("|")
        for i, t in enumerate(n): o.append('<text x="%.1f" y="%.1f" font-size="17" font-weight="bold" text-anchor="middle" stroke="#f4f0e6" stroke-width="4" paint-order="stroke">%s</text>' % (x, y + 19 * i, t))
        o.append('<text x="%.1f" y="%.1f" font-size="13" text-anchor="middle" stroke="#f4f0e6" stroke-width="3" paint-order="stroke">%.2f sq mi</text>' % (x, y + 19 * len(n) - 2, area(Q[d["id"]]) / SQMI))
    for p in P.values():
        x, y = X(p["at"]); o.append('<path d="M%.1f %.1f l8 14 h-16z" fill="#7a2f22" stroke="#f4f0e6" stroke-width="1.5"/>' % (x, y - 9) if p.get("landmark") else '<circle cx="%.1f" cy="%.1f" r="5" fill="#2b2b28" stroke="#f4f0e6" stroke-width="1.5"/>' % (x, y)); dx, dy, an = p.get("text", [9, 4, "start"]); o.append('<text x="%.1f" y="%.1f" font-size="12.5" text-anchor="%s" stroke="#f4f0e6" stroke-width="3" paint-order="stroke">%s</text>' % (x + dx, y + dy, an, p["name"]))
    y = h * k + 48; o.append('<path d="M20 %d h%d" stroke="#2b2b28" stroke-width="4"/><text x="20" y="%d" font-size="14">0</text><text x="%d" y="%d" font-size="14">1 km</text>' % (y, k, y + 18, 20 + k - 10, y + 18)); x = 330
    for t, s in (("road", '<path d="M0 0h34" stroke="#4a4037" stroke-width="5"/>'), ("path", '<path d="M0 0h34" stroke="#4a4037" stroke-width="2.5" stroke-dasharray="8 5"/>'), ("rail", '<path d="M0 0h34" stroke="#2e4a3d" stroke-width="4" stroke-dasharray="14 4"/>'), ("boat", '<path d="M0 0h34" stroke="#33505e" stroke-width="3" stroke-dasharray="2 7"/>'), ("landmark", '<path d="M16 -9 l8 14 h-16z" fill="#7a2f22"/>'), ("north up; fixed sun from the lower right (assumption)", "")): o.append('<g transform="translate(%d %d)">%s</g><text x="%d" y="%d" font-size="14">%s</text>' % (x, y, s, x + (42 if s else 0), y + 5, t)); x += 60 + 9 * len(t)
    o.append('<text x="20" y="%d" font-size="15">Bellmouth, 10 sq mi: a scheme for discussion. Not surveyed, not a terrain map, working names, nothing here is canon.</text></svg>' % (h * k + 98)); return "\n".join(o)


def tables(A, Q, P, far, C):
    T = ["| District | Kind | sq mi | Building quarters | Buildings (estimate) | What brings you there |", "|---|---|---|---|---|---|"]; U = A["measured"]; tot = 0
    for d in A["districts"]:
        n = d.get("quarters_ha", 0) * U["buildings_per_ha"] * d.get("density", 1); tot += n; T.append("| **%s** | %s | %.2f | %s | %s | %s |" % (d["name"].replace("|", " "), d["kind"], area(Q[d["id"]]) / SQMI, "%g ha" % d["quarters_ha"] if d.get("quarters_ha") else "-", "%d" % round(n, -1) if n else "-", d.get("why", "unchanged")))
    T += ["", "About %d new buildings in all, at the density measured in the example of tool D (%d buildings on %.2f ha)." % (round(tot, -1), U["buildings"], U["area_ha"]), "", "| District | A normal shift there | Catalogue families to use (row 1 to 500; add 500, 1000 … for the other versions) |", "|---|---|---|"]
    T += ["| %s | %s | %s |" % (d["name"].replace("|", " "), d["daily"], ", ".join("%04d" % r for r in d["rows"])) for d in A["districts"] if d.get("daily")]
    v = A["speeds_m_s"]; T += ["", "| Place | Way from %s | Walking (%.1f m/s) | Running (%.1f m/s) |" % (P[A["start"]]["name"], v["walk"], v["run"]), "|---|---|---|---|"]; T += ["| %s%s | %.1f km | %d min | %d min |" % (P[k]["name"], " (landmark)" if P[k].get("landmark") else "", l, round(l * 1000 / v["walk"] / 60), round(l * 1000 / v["run"] / 60)) for k, l in sorted(far.items(), key=lambda t: t[1]) if k != A["start"]]
    T += ["", "| Check of the scheme | Result |", "|---|---|"] + ["| %s | %s%s |" % (n, "ok" if ok else "**FAILED**", ": " + t if t else "") for n, ok, t in C]; return "\n".join(T)


def main():
    with open(os.path.join(HERE, "atlas.json"), encoding="utf-8") as f: A = json.load(f)
    C, Q, P, far = check(A)
    for n, ok, t in C: print("   %s %s - %s" % ("ok  " if ok else "FAIL", n, t))
    with open(os.path.join(HERE, "atlas.svg"), "w", encoding="utf-8") as f: f.write(svg(A, Q, P))
    r = os.path.join(HERE, "README.md"); a, b = "<!-- tables: made by make_atlas.py -->", "<!-- end of tables -->"
    if os.path.exists(r):
        with open(r, encoding="utf-8") as f: t = f.read()
        if a in t:
            with open(r, "w", encoding="utf-8") as f: f.write(t[:t.index(a) + len(a)] + "\n" + tables(A, Q, P, far, C) + "\n" + t[t.index(b):])
    return 0 if all(c[1] for c in C) else 1


if __name__ == "__main__": sys.exit(main())
