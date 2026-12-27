"""Fills a "before" or "after" folder with Blender previews of a layout (needs bpy). Good for trying out a change before anybody opens Unreal.

    python blender_shots.py ../D_settlement_planner/examples/river_quarter --state before --without tree,yard,light --out shots/ [--size 1280x720] [--samples 24]

The records say origin = blender; the sheets then carry the words "Blender preview, not gameplay"."""
import argparse, datetime, glob, json, os, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import matched_views as M


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("layout"); p.add_argument("--state", required=True); p.add_argument("--without", default=""); p.add_argument("--out", required=True); p.add_argument("--size", default="1280x720"); p.add_argument("--samples", type=int, default=24); p.add_argument("--threads", type=int, default=2); p.add_argument("--note", default=""); p.add_argument("--views", help="JSON with cameras (name, eye, look, lens) to use in place of those of the layout"); a = p.parse_args()
    L = M.load(os.path.join(a.layout, "layout.json")); groups = {r["group"] for r in L["placements"]}; no = [g for g in a.without.split(",") if g]; bad = [g for g in no if g not in groups]
    if bad: print("STOP: no group %s; there are %s" % (", ".join(bad), ", ".join(sorted(groups)))); return 2
    C = M.cameras(a.views or os.path.join(a.layout, "layout.json"), L["name"]); size = M.read_size(a.size); t = tempfile.mkdtemp()
    if a.views: L.setdefault("view", {})["cameras"] = M.load(a.views)["cameras"]
    try:
        for f in glob.glob(os.path.join(a.layout, "*.json")): shutil.copy(f, t)
        L["placements"] = [r for r in L["placements"] if r["group"] not in no]; M.save(os.path.join(t, "layout.json"), L); M.plan(C, size, a.state, a.out, "blender"); subprocess.run([sys.executable, os.path.join(HERE, "..", "placement", "layout_view.py"), t, "--size", a.size, "--samples", str(a.samples), "--threads", str(a.threads)], check=True, stdout=subprocess.DEVNULL)
        import bpy
        for c in L["view"]["cameras"]:
            n = M.file_name(C["map"], M.clean(c["name"]), size); f = os.path.join(a.out, a.state, n); shutil.copy(os.path.join(t, "view_%s.png" % c["name"]), f + ".png"); d = M.load(f + ".json"); d.update(taken_utc=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), engine="Blender %s, Cycles, %d samples" % (bpy.app.version_string, a.samples), settings="processor only", build_note=a.note or ("without " + ", ".join(no) if no else "whole layout")); M.save(f + ".json", d); print("picture", n)
    finally: shutil.rmtree(t, ignore_errors=True)
    return 0


if __name__ == "__main__": sys.exit(main())
