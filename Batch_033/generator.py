#!/usr/bin/env python3
"""Batch_033 - Water, shore and wet ground: narrow sheltered watercourses (ORRA-0641 to 0660) and wide river or harbour forms (ORRA-1141 to 1160).

    python generator.py [--only 641,1153] [--skip-textures] [--previews] [--closeups]        needs: pip install bpy==5.2.6 numpy
Structures and their water sheets are separate FBX files with the same origin (the second one has role "companion").
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from water_base import *
import water_narrow as N
try: import water_wide as W
except ImportError: W = None
NM = ["Shallow stream bed mesh", "Meandering river bend mesh", "Rock-lined drainage ditch", "Small ornamental pond basin", "Village cistern pool surface", "Harbor water plane with edge mask", "Tidal pool rock rim", "Foam edge decal proxy", "Wet shoreline sand strip", "Shallow flooded path patch",
      "Puddle ripple plane", "Rainwater runoff channel", "Stone spring emergence surround", "River ford stone cluster", "Reed-fringed marsh edge", "Stream gravel sediment bed", "Weathered canal retaining edge", "Waterfall cliff spill mesh", "Waterwheel millrace section", "Stone weir crest module"]
B = WaterBatch("Batch_033", "Water, shore and wet ground: narrow and wide forms", __file__, grid=.5)
def main():
    for first, M in ((641, N), (1141, W)):
        for num, desc, fn, *mate in (M.ITEMS if M else ()):
            k = dict(priority="P1_Map_Core" if num <= 1000 else "P2_Map_Variation", lod="Nanite on; without Nanite LOD1 50 % at 15 m, LOD2 20 % at 35 m"); B.add(num, desc, NM[num - first], CAT, fn, **k)
            for i in range(0, len(mate), 2): B.add(num, mate[i], NM[num - first], CAT, mate[i + 1], role="companion", **k); B.pairs.update({desc: mate[i]} if i == 0 and mate[i] not in M.OWN else {})
        if M: B.pairs.update(getattr(M, "PAIRS", {}))
    import cut_caps; cut_caps.wrap(B, ("Rill_TurfBanks", "RillBend_S", "SideDrain_CoverSlabs", "StepGutter_CutStone", "SpringHead_SlabLintel", "RillFord_WornBanks", "RillRiffle_GravelBar", "TimberEdge_Wattle", "RillCascade_Rock", "BoardWeir_Notch", "FloodDrain_SeatSteps", "SpringHouse_ThreeArches", "MillraceTwin_RackGates"))
    return B.run()
if __name__ == "__main__": main()
