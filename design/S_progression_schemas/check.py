"""python design/S_progression_schemas/check.py [examples folder]          (plain Python 3)
Tests the example data against the schemas and against each other. Design files only: no game reads them."""
import csv, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); KINDS = "material item blueprint settlement_upgrade standing contract reward".split()
TYPES = dict(object=dict, array=list, string=str, integer=int, boolean=bool, null=type(None))


def fits(v, s, at=""):
    """The part of JSON Schema that these files use."""
    t = s.get("type")
    if t:
        t = t if isinstance(t, list) else [t]
        if not any(isinstance(v, TYPES[k]) and not (k == "integer" and isinstance(v, bool)) for k in t): return ["%s: %r is not %s" % (at, v, " or ".join(t))]
    e = []
    if "enum" in s and v not in s["enum"]: e.append("%s: %r is not one of %s" % (at, v, s["enum"]))
    if isinstance(v, str):
        if len(v) < s.get("minLength", 0): e.append("%s: empty" % at)
        if "pattern" in s and not re.search(s["pattern"], v): e.append("%s: %r does not look like %s" % (at, v, s["pattern"]))
    if isinstance(v, int) and not isinstance(v, bool) and not s.get("minimum", v) <= v <= s.get("maximum", v): e.append("%s: %d is outside %s to %s" % (at, v, s.get("minimum"), s.get("maximum")))
    if isinstance(v, list):
        if len(v) < s.get("minItems", 0): e.append("%s: needs at least %d" % (at, s["minItems"]))
        for i, x in enumerate(v): e += fits(x, s.get("items", {}), "%s[%d]" % (at, i))
    if isinstance(v, dict):
        P = s.get("properties", {}); e += ["%s: %s is missing" % (at, k) for k in s.get("required", ()) if k not in v]
        for k, x in v.items(): e += fits(x, P[k], at + "." + k) if k in P else ["%s: unknown field %s" % (at, k)] if s.get("additionalProperties") is False else []
    return e


def load(folder):
    D = {}
    for k in KINDS + ["places"]:
        with open(os.path.join(folder, k + ".json"), encoding="utf-8") as f: D[k] = json.load(f)
    return D


def schemas():
    S = {}
    for k in KINDS:
        with open(os.path.join(HERE, "schemas", k + ".schema.json"), encoding="utf-8") as f: S[k] = json.load(f)
    return S


def words(x):
    if isinstance(x, dict):
        for k, v in x.items(): yield k; yield from words(v)
    elif isinstance(x, list):
        for v in x: yield from words(v)
    elif isinstance(x, str): yield x


def obtainable(D):
    """Everything a player can get, starting with empty hands."""
    R = {r["id"]: r for r in D["reward"]}; have = set(); grew = True
    while grew:
        n = len(have)
        for m in D["material"]:
            if m["tool"] is None or m["tool"] in have: have.add(m["id"])
        for b in D["blueprint"]:
            if all(q["id"] in have for q in b["needs"]): have.add(b["makes"]["id"])
        for j in D["contract"]:
            if all(g.get("target", "place.").startswith("place.") or g["target"] in have for g in j["goals"]): have |= {q["id"] for r in j["rewards"] for q in R.get(r, {}).get("gives", ())}
        grew = len(have) > n
    return have


def check(D):
    out = []; say = lambda n, bad, t="": out.append((n, not bad, "; ".join(bad[:4]) if bad else t)); S = schemas(); say("files follow the schemas", [e for k in KINDS for i, x in enumerate(D[k]) for e in fits(x, S[k], x.get("id", "%s %d" % (k, i)) if isinstance(x, dict) else k)], "%d entries" % sum(len(D[k]) for k in KINDS))
    if not out[0][1]: return out
    ids = [x["id"] for k in KINDS for x in D[k]]; say("every name is used once", sorted({i for i in ids if ids.count(i) > 1})); known = set(ids) | set(D["places"]); ref = re.compile(r"^(mat|item|plan|up|inst|rew|job|place)\.[a-z0-9_]+$"); say("every reference exists", sorted({"%s names %s" % (x["id"], w) for k in KINDS for x in D[k] for w in words(x) if ref.match(w) and w not in known}))
    have = obtainable(D); goods = [x["id"] for k in ("material", "item") for x in D[k]]; say("everything can be reached with empty hands at the start", [g for g in goods if g not in have], "%d materials and items" % len(goods))
    used = {q["id"] for b in D["blueprint"] for q in b["needs"]} | {q["id"] for u in D["settlement_upgrade"] for q in u["needs"]} | {g.get("target") for j in D["contract"] for g in j["goals"]}; say("every material is good for something", [m["id"] for m in D["material"] if m["id"] not in used])
    U = {u["id"]: u for u in D["settlement_upgrade"]}; done = set()
    while True:
        q = [i for i, u in U.items() if i not in done and all(a in done for a in u["after"])]
        if not q: break
        done |= set(q)
    say("settlement steps can be built in order", sorted(set(U) - done) + ["%s is an earlier step than %s" % (i, a) for i, u in U.items() for a in u["after"] if U[a]["step"] > u["step"]])
    given = {s["id"] for r in D["reward"] for s in r.get("standing", ())}; say("standing with every institution can be earned", [i["id"] for i in D["standing"] if i["id"] not in given]); say("steps of standing rise and never lock a player out", [i["id"] for i in D["standing"] if [s["at"] for s in i["steps"]] != sorted({s["at"] for s in i["steps"]}) or i["steps"][0]["at"] != 0 or i.get("can_fall")])
    say("all work can be done alone and pays something", [j["id"] for j in D["contract"] if j["players"]["min"] != 1 or not j["rewards"] or j["minutes"]["low"] > j["minutes"]["high"]]); say("every reward is given somewhere", [r["id"] for r in D["reward"] if not any(r["id"] in j["rewards"] for j in D["contract"])])
    bad = re.compile(r"\b(price|coins?|gold|gems?|premium|loot ?box|gacha|usd|eur|dollars?)\b", re.I); say("no money, prices or chance rewards", sorted({w for k in KINDS for x in D[k] for w in words(x) if bad.search(w)})); spoil = re.compile(r"brotherhood|\bnine\b|\btenth\b|\btala\b|\bthe lock\b", re.I); say("no plot words", sorted({w for k in KINDS for x in D[k] for w in words(x) if spoil.search(w)}))
    with open(os.path.join(HERE, "..", "..", "catalog", "Orra_Bellmouth_3000_Asset_Catalog.csv"), encoding="utf-8-sig") as f: rows = {r["asset_id"] for r in csv.DictReader(f)}
    A = [a for k in KINDS for x in D[k] for a in x.get("assets", ())]; say("named catalogue rows exist", [a for a in A if a not in rows], "%d references" % len(A)); return out


def main():
    C = check(load(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "examples")))
    for n, ok, t in C: print("   %s %s%s" % ("ok  " if ok else "FAIL", n, " - " + t if t else ""))
    return 0 if all(c[1] for c in C) else 1


if __name__ == "__main__": sys.exit(main())
