#!/usr/bin/env python3
"""Batch_050 - Terrain and geological formations: wet and shaded (ORRA-1621 to 1640), dry and sun-facing (ORRA-2121 to 2140), broken-off (ORRA-2621 to 2640).

    python generator.py [--only 1621,2130] [--skip-textures] [--previews]        needs: pip install bpy==5.2.6 numpy
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geo_kit import *
import importlib
import geo_base as GB
from weld import ends
from ground_hulls import ground_hulls

B = Batch("Batch_050", "Terrain and geological formations: wet, sun-dried and broken-off forms", __file__, grid=.5)
NM = ["Layered coastal sandstone cliff module", "Fractured basalt outcrop", "Wind-rounded limestone boulder", "Small angular rock cluster", "Large talus slope scatter kit", "Riverbank eroded bluff", "Overhanging rock ledge", "Weathered cliff cave mouth", "Shallow rock shelter", "Stepped hillside terrace",
      "Low grassy mound", "Exposed bedrock slab", "Coastal shingle bank", "Silt bank with exposed roots", "Hexagonal cracked clay patch", "Damp soil depression", "Tidal rock shelf", "Gully wall transition module", "Terraced slope edge transition", "Far-distance coastal ridge silhouette"]
LOD = "Nanite on; without Nanite LOD1 50 % at 20 m, LOD2 20 % at 50 m"
C6, BK, TE, GU = "cliff6_end", "bank_end", "terrace_end", "gully_high_end"
def pair(k, L): return [(0, 0, 180, [(k, 0, 0)], 1), (L, 0, 0, [(k, 0, 0)], 0)]
FIT = {**{n: pair(C6, 8) for n in (1621, 1628, 2121, 2128, 2621, 2628)}, **{n: pair(BK, 6) for n in (1626, 2126, 2626)}, **{n: pair(TE, 8) for n in (1630, 2130, 2630)}, **{n: [(0, 0, 180, [(TE, 0, 0)], 1)] for n in (1639, 2139, 2639)}, **{n: [(6, 0, 0, [(GU, 0, 0)], 0)] for n in (1638, 2138, 2638)}}
# open ground: number -> (x0, x1, y0, y1, options); the hulls follow the visible surface
GROUND = {**{n: (0, 6, -1.4, 2.6, {}) for n in (1626, 2126, 2626)}, 2635: (-2, 2, -2, 2, {}), **{n: (0, 8, -.9, 4.9, dict(most=60, roof=44)) for n in (1628, 2128, 2628)}, **{n: None for n in (1627, 1629, 2129, 2627, 2629)}, 1630: (0, 8, -.5, 4, {}), 1631: None, 1632: None, 1633: (0, 8, 0, 4, {}), 1636: None, 1637: (0, 8, 0, 5, {}), 1638: (0, 6, 0, 4, {}), 1639: (0, 6, 0, 4, dict(most=64)), 2125: None, 2130: (0, 8, -.5, 4, {}), 2131: None, 2132: None, 2133: (0, 8, 0, 4, {}), 2136: None,
          2137: (0, 8, 0, 5, {}), 2139: (0, 6, 0, 4, dict(most=64)), 2630: (0, 8, -.35, 4, {}), 2631: None, 2633: (0, 8, 0, 4, {}), 2636: None, 2637: (0, 8, 0, 5, {}), 2638: (0, 6, 0, 4, {})}
TAMED = (1621, 1627, 1628, 1629, 2121, 2127, 2128, 2129, 2621, 2627, 2628)          # thin bed edges mended later (geo_base.tame): the collision stays as it was
def grounded(n, f):
    if n not in GROUND: return GB.mended(f) if n in TAMED else f
    def g(seed):
        GB.TAME = n in TAMED
        try: d = f(seed)
        finally: GB.TAME = False
        ref = d["buf"]
        if n in (2129, 2629, 1626, 1631, 1637, 1638, 2126, 2626, 2638) or n in TAMED: GB.FINS = False; ref = f(seed)["buf"]; GB.FINS = True          # thin ledges, roots and weed were mended later; the collision stays as it was
        V = ref.arrays()[0]; lo, hi = V.min(0), V.max(0); x0, x1, y0, y1, k = GROUND[n] or (lo[0], hi[0], lo[1], hi[1], {}); d["hulls"] = ground_hulls(ref, x0, x1, y0, y1, **k); return d
    return g
def fitted(n, f): return (lambda seed: dict(f(seed), post=ends(*FIT[n]))) if n in FIT else f
ITEMS = []
for mod in ("geo_wet", "geo_dry", "geo_broken"):
    try: M = importlib.import_module(mod)
    except ModuleNotFoundError as e:
        if e.name != mod: raise
        continue
    for n, d, f in M.PIECES: ITEMS.append((n, d, NM[(n - 1) % 500 - 120], fitted(n, grounded(n, f)) if "_Block" not in d else GB.mended(f) if d == "Rockfall_BlockC" else f, "companion" if "_Block" in d else "primary"))
def main():
    for n, d, nm, f, role in ITEMS: B.add(n, d, nm, CAT, f, role=role, lod="No Nanite needed, single LOD" if (n - 1) % 500 == 139 else LOD, priority="P2_Map_Variation")
    ends_, faces_ = ("SeepShingle_8m", "HighShingle_SandFan", "WashoverShingle_Breach", "PushedClay_Ridges_4m", "UndercutShelf_PoolRow", "SaltPanShelf_8m", "FaultShelf_8m", "SheetSlab_PeelingDome", "ArchShelter_RockBench"), ("SeepShingle_8m", "HighShingle_SandFan", "WashoverShingle_Breach", "UndercutShelf_PoolRow", "SaltPanShelf_8m", "FaultShelf_8m", "SeepGully_SteppedNotch", "CapStoneGully_FourPillars", "SlipGully_Tongue")
    import cut_caps; have = {it["desc"] for it in B.items}; cut_caps.wrap(B, tuple(n for n in ends_ if n in have), sections=tuple(n for n in faces_ if n in have)); return B.run()

if __name__ == "__main__": main()
