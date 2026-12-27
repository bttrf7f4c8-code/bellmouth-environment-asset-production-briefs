#!/usr/bin/env python3
"""Batch_051 - Water, shore and wet ground: high water (ORRA-1641 to 1660), low water and sediment (2141 to 2160), overgrown and eroded (2641 to 2660).

    python generator.py [--only 1641,2153] [--skip-textures] [--previews] [--closeups]        needs: pip install bpy==5.2.6 numpy
Structures and their water sheets are separate FBX files with the same origin (the second one has role "companion").
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from water_fam import *
import importlib
NM = ["Shallow stream bed mesh", "Meandering river bend mesh", "Rock-lined drainage ditch", "Small ornamental pond basin", "Village cistern pool surface", "Harbor water plane with edge mask", "Tidal pool rock rim", "Foam edge decal proxy", "Wet shoreline sand strip", "Shallow flooded path patch",
      "Puddle ripple plane", "Rainwater runoff channel", "Stone spring emergence surround", "River ford stone cluster", "Reed-fringed marsh edge", "Stream gravel sediment bed", "Weathered canal retaining edge", "Waterfall cliff spill mesh", "Waterwheel millrace section", "Stone weir crest module"]
B = WaterBatch("Batch_051", "Water, shore and wet ground: high water, low water and overgrown forms", __file__, grid=.5)
def main():
    for first, m in ((1641, "water_high"), (2141, "water_low"), (2641, "water_green")):
        try: M = importlib.import_module(m)
        except ModuleNotFoundError as e:
            if e.name != m: raise
            continue
        for num, desc, fn, *mate in M.ITEMS:
            k = dict(priority="P2_Map_Variation", lod=LOD_); B.add(num, desc, NM[num - first], CAT, fn, **k)
            for i in range(0, len(mate), 2): B.add(num, mate[i], NM[num - first], CAT, mate[i + 1], role="companion", **k); B.pairs.update({desc: mate[i]} if i == 0 and mate[i] not in M.OWN else {})
        B.pairs.update(getattr(M, "PAIRS", {}))
    import cut_caps; cut_caps.wrap(B, ("ChuteHigh_Torrent", "CanalHigh_OverflowWeir", "MillraceHigh_SpillGate", "WeirHigh_Drowned", "ChuteLow_SiltSteps", "CanalLow_ExposedFooting", "FallLow_ThreadOnRock", "MillraceLow_DryRepair", "WeirLow_DryCrest", "ChuteGreen_RootLifted", "CanalGreen_TurfBank", "FallGreen_FernCliff", "MillraceGreen_Abandoned"))
    return B.run()
if __name__ == "__main__": main()
