"""Runs INSIDE the Unreal editor (Python plugin). Written from the documentation, NEVER RUN BY ITS AUTHOR.

It moves the camera of the editor window, takes the pictures of a work list and writes date, engine and graphics card into the records.
It does not load, change or save levels or assets. Ask the person who owns the project before you run it there.

    import sys; sys.path.append(r"C:/path/to/P_matched_views"); import unreal_capture as c
    c.where()                                                                    # prints the present camera as a line for cameras.json
    c.run(r"C:/shots/before/worklist.json")                                      # shows what it would do
    c.run(r"C:/shots/before/worklist.json", really=True, settings="Epic, 100 % screen percentage", note="before new cobbles")"""
import datetime, json, os, re

try: import unreal
except ImportError: unreal = None          # lets the tests read this file outside Unreal


def clean(t): return re.sub(r"_+", "_", re.sub(r"[^a-z0-9]+", "_", t.lower())).strip("_")
def editor(): return unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
def level(): return clean(editor().get_editor_world().get_name())


def where(name="new_camera", kind="street", fov_deg=90.):
    p, r = editor().get_level_viewport_camera_info(); d = dict(id=clean(name), kind=kind, ue_cm=[round(p.x, 1), round(p.y, 1), round(p.z, 1)], ue_yaw_deg=round(r.yaw, 3), ue_pitch_deg=round(r.pitch, 3), fov_deg=fov_deg); print(json.dumps(d)); return d


def problems(W, folder, name, shots):
    """Everything that speaks against starting. Plain Python, so it can be tested without Unreal."""
    e = []
    if W.get("schema") != "orra-worklist/1": e.append("this is not a work list")
    if W.get("map") != name: e.append("the open level is called %s, the work list is for %s" % (name, W.get("map")))
    e += ["picture exists already: " + d["picture"] for d in shots if os.path.exists(os.path.join(folder, d["picture"]))]
    e += ["not for the editor: " + d["picture"] for d in shots if d["origin"] != "unreal_editor"]; return e


def run(worklist, really=False, settings="", note="", wait_frames=240, graphics_card=""):
    folder = os.path.dirname(os.path.abspath(worklist))
    with open(worklist, encoding="utf-8") as f: W = json.load(f)
    paths = [os.path.join(folder, n) for n in W.get("shots", [])]; shots = []
    for p in paths:
        with open(p, encoding="utf-8") as f: shots.append(json.load(f))
    bad = problems(W, folder, level(), shots)
    if really and not graphics_card: bad.append("give the name of the graphics card: graphics_card=\"...\"")
    for d in shots: print("%s  camera %s at %s" % (d["picture"], d["camera"]["id"], d["camera"]["ue_cm"]))
    if bad: print("STOP:\n  " + "\n  ".join(bad)); return False
    if not really: print("Nothing done. Add really=True to take %d pictures." % len(shots)); return True
    S = dict(i=0, wait=0, task=None, handle=None)

    def tick(_):
        try:
            if S["wait"] > 0: S["wait"] -= 1; return
            if S["task"] is None:
                if S["i"] >= len(shots): unreal.unregister_slate_post_tick_callback(S["handle"]); print("done: %d pictures" % len(shots)); return
                c = shots[S["i"]]["camera"]; editor().set_level_viewport_camera_info(unreal.Vector(*c["ue_cm"]), unreal.Rotator(roll=0., pitch=c["ue_pitch_deg"], yaw=c["ue_yaw_deg"])); S["task"] = "stand"; S["wait"] = wait_frames; return          # textures and light settle first
            d = shots[S["i"]]; picture = os.path.join(folder, d["picture"])
            if S["task"] == "stand": unreal.AutomationLibrary.take_high_res_screenshot(d["size"][0], d["size"][1], picture); S["task"] = "write"; S["wait"] = 60; return
            if not os.path.exists(picture): S["wait"] = 30; S["tries"] = S.get("tries", 0) + 1; assert S["tries"] < 40, "no picture was written: " + picture; return
            d.update(taken_utc=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), engine=unreal.SystemLibrary.get_engine_version(), graphics_card=graphics_card, settings=settings or None, build_note=note or None)
            with open(paths[S["i"]], "w", encoding="utf-8", newline="\n") as f: json.dump(d, f, indent=1, ensure_ascii=False); f.write("\n")
            S.update(i=S["i"] + 1, task=None, tries=0)
        except Exception as x: unreal.unregister_slate_post_tick_callback(S["handle"]); print("STOP: %s" % x)
    S["handle"] = unreal.register_slate_post_tick_callback(tick); return True
