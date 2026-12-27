"""Shows the sign faces in place: writes examples/street/layout.json for tools/placement/layout_view.py.

    python tools/K_wayfinding/street_example.py --out examples/street          then      python tools/placement/layout_view.py examples/street

Four finished signs without words get paint (words from examples/street.json), and one house gets two free boards."""
import argparse, json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..", "placement")]; import orra_place as O, sign_maker as S


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("--out", required=True); a = p.parse_args(); L = O.Layout(O.Pieces(), "sign_street", 1); P = []
    with open(os.path.join(HERE, "examples", "street.json"), encoding="utf-8") as f: E = json.load(f)
    for q in E["pieces"]: L.put(q["piece"], q["at"], q.get("yaw", 0.), "piece")
    for q in E["signs"]:
        d = S.save_sign(q["sign"], a.out, 700); x, y, z = q["at"]; t = math.radians(q.get("yaw", 0.)); u, v, w = d["place_in_frame"]["from_pivot_m"] if q["sign"].get("frame") else (0, 0, 0)
        if q["sign"].get("frame"): L.put(q["sign"]["frame"], q["at"], q.get("yaw", 0.), "sign")
        P.append(dict(image="T_BM_Sign_%s_BC.png" % d["name"], at=[round(x + u * math.cos(t) - v * math.sin(t), 4), round(y + u * math.sin(t) + v * math.cos(t), 4), round(z + w, 4)], yaw=q.get("yaw", 0.), size=d["size_m"]))
    L.write(a.out, extra=dict(view=dict(ground=E["ground"], cameras=E["cameras"], paint=P))); print("%d pieces, %d sign faces" % (len(L.items), len(P)))


if __name__ == "__main__": main()
