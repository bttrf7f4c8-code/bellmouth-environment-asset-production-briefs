#!/usr/bin/env python3
"""Batch_069 - joining pieces for the Bellmouth harbour: quay corners, ends and lengths, mole heads, cross floats, corner rails, street bends, iron bollards.

    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only QuayWall_OuterCorner90 --previews
    python scenes.py                                       assembly pictures (needs the .blend of a full build)
These are extra pieces for finished catalogue rows, not rows of their own. Each one carries the number of the piece that it joins.
Harbour datum of ORRA-0081..0100: z = 0 quay, high water -0.9, mean water -1.6, low water -2.4. Floating pieces have z = 0 at the waterline.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from hc_base import *
for _m in ("hj_quay", "hj_mole", "hj_float", "hj_street"):
    if os.path.exists(f"{HERE}/{_m}.py"): exec(f"from {_m} import *")
HARB, ROAD = "Harbor and coastal structures", "Roads, pathways and circulation"
class JoinBatch(Batch):
    def write(s, entries, partial):
        super().write(entries, partial)
        if any(WEED in a["material_slots"] for a in s.manifest["assets"]): s.manifest["two_sided"] = [WEED]; json.dump(s.manifest, open(f"{s.out}/manifest.json", "w", encoding="utf-8"), indent=1)
B = JoinBatch("Batch_069", "Joining pieces for harbour and quay streets", __file__)
def add(num, desc, title, fn, cat=HARB, **kw):
    if fn in globals(): B.add(num, desc, title, cat, globals()[fn], role="companion", priority="P1_Map_Core" if num <= 500 else "P2_Map_Variation", **kw)
add(82, "QuayWall_OuterCorner90", "Cut-stone quay wall", "outer90")
add(82, "QuayWall_OuterCorner45", "Cut-stone quay wall", "outer45")
add(82, "QuayWall_OuterCornerRound", "Cut-stone quay wall", "round90")
add(82, "QuayWall_InnerCorner90", "Cut-stone quay wall", "inner90")
add(82, "QuayWall_InnerCorner45", "Cut-stone quay wall", "inner45")
add(82, "QuayWall_Length2m", "Cut-stone quay wall", "short2")
add(82, "QuayWall_RunOutRight", "Cut-stone quay wall", "runout")
add(82, "QuayWall_RunOutLeft", "Cut-stone quay wall", "runout", start=True)
add(82, "QuayWall_JointPier", "Cut-stone quay wall", "pier")
add(98, "BreakwaterSegment_RoundHead", "Wave-battered breakwater segment", "round_head")
add(1098, "BreakwaterSegment_MoleHead", "Wave-battered breakwater segment", "mole_head")
add(85, "TimberBollard_IronMushroom", "Timber bollard", "mushroom")
add(85, "TimberBollard_IronPair", "Timber bollard", "iron_pair")
add(88, "FloatingPontoon_CrossFloat", "Small floating pontoon", "cross_float")
add(88, "FloatingPontoon_LinkPlate", "Small floating pontoon", "link_plate")
add(97, "PierRailing_OuterCorner90", "Pier safety railing", "rail_corner")
add(97, "PierRailing_InnerCorner90", "Pier safety railing", "rail_corner", turn=-1)
add(97, "PierRailing_EndPost", "Pier safety railing", "rail_end")
add(1602, "QuayStreet_BendLeft90", "Flat stone pedestrian path tile", "bend", ROAD, deg=90)
add(1602, "QuayStreet_BendRight90", "Flat stone pedestrian path tile", "bend", ROAD, deg=-90)
add(1602, "QuayStreet_BendLeft45", "Flat stone pedestrian path tile", "bend", ROAD, deg=45)
add(1602, "QuayStreet_BendRight45", "Flat stone pedestrian path tile", "bend", ROAD, deg=-45)
add(102, "FlagPath_Wedge45", "Flat stone pedestrian path tile", "flag_wedge", ROAD)
def main():
    import cut_caps; cut_caps.wrap(B, ("FlagPath_Wedge45",)); return B.run()
if __name__ == "__main__":
    _sr = core.setup_render; core.setup_render = lambda w=960, h=600, samples=24, threads=2: _sr(w, h, samples, threads); objs = main()
