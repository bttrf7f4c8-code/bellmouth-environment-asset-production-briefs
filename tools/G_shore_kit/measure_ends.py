"""Measures the end sections of all water and shore pieces in the finished meshes and writes ends.json: which end fits which.   python tools/G_shore_kit/measure_ends.py   (needs bpy, a few minutes)
Two ends fit if every surface point of one lies within 12 mm of the other. "a" sees the section in flow direction, "m" is the same section seen against it, which is what a piece shows when it is laid the other way round."""
import glob, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); TOOLS = os.path.dirname(HERE); ROOT = os.path.dirname(TOOLS); sys.path[:0] = [os.path.join(TOOLS, "placement"), os.path.join(TOOLS, "seam_check")]; sys.dont_write_bytecode = True
import orra_place as O, seam_check as K
PAIRS = (("upstream", "downstream"), ("start", "end"), ("x-", "x+")); LIMIT = .012


def section(p, name, into):
    c, v = p.links[name]; a = np.degrees(np.arctan2(v[1], v[0])) + (180 if into else 0); P = K.outline([p.batch, p.name[5:], c[0], c[1], a], dz=-c[2]); return P if len(P) else None
def fits(A, B):
    r = []
    for P, Q in ((A, B), (B, A)): d = K.dist(P[:, 0], Q); far = d > .12; r.append((d[~far].max() if (~far).any() else 9, far.mean()))
    d, f = min(r); return d <= LIMIT and f < .35


def main():
    S = {}; P = O.Pieces()
    for p in sorted(P.values(), key=lambda p: p.name):
        n = ((p.number or 0) - 1) % 500 + 1
        if not (141 <= n <= 160 or n in (121, 126, 130)) or "WaterSurface" in p.short or "WaterSheet" in p.short: continue
        for a, b in PAIRS:
            if a in p.links and b in p.links:
                K.CACHE.clear() if len(K.CACHE) > 3 else None
                for k, into in ((a, True), (b, False)):
                    q = section(p, k, into)
                    if q is None: print("no end section", p.short, k); continue
                    S[p.name, k, "a"] = q; m = q.copy(); m[..., 0] *= -1; S[p.name, k, "m"] = m
                break
    kinds = []; out = {}
    for k, q in S.items():
        w = next((i for i, r in enumerate(kinds) if abs(np.ptp(r[..., 0]) - np.ptp(q[..., 0])) < .6 and fits(q, r)), None)
        if w is None: kinds.append(q); w = len(kinds) - 1
        out.setdefault(k[0], {}).setdefault(k[1], {})[k[2]] = w
    with open(os.path.join(HERE, "ends.json"), "w", encoding="utf-8") as f: f.write("{\n" + ",\n".join(' "%s": %s' % (k, json.dumps(v)) for k, v in out.items()) + "\n}\n")
    by = {}; [by.setdefault(v["a"], []).append("%s.%s" % (k[5:22], l)) for k, d in out.items() for l, v in d.items()]
    for w, L in sorted(by.items()): print(w, "%.2f m wide" % np.ptp(kinds[w][..., 0]), len(L), " ".join(L)[:400])


if __name__ == "__main__": main()
