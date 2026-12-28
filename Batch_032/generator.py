#!/usr/bin/env python3
"""Batch_032 - Terrain and geological formations: compact near-path forms (ORRA-0621 to 0640) and broad, extended forms (ORRA-1121 to 1140).

    python generator.py [--only 621,1130] [--skip-textures] [--previews]        needs: pip install bpy==5.2.6 numpy
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geo_base import *
import geo_near as N
from weld import ends
try: import geo_broad as W
except ImportError: W = None

B = Batch("Batch_032", "Terrain and geological formations: compact and broad forms", __file__, grid=.5)
NM = ["Layered coastal sandstone cliff module", "Fractured basalt outcrop", "Wind-rounded limestone boulder", "Small angular rock cluster", "Large talus slope scatter kit", "Riverbank eroded bluff", "Overhanging rock ledge", "Weathered cliff cave mouth", "Shallow rock shelter", "Stepped hillside terrace",
      "Low grassy mound", "Exposed bedrock slab", "Coastal shingle bank", "Silt bank with exposed roots", "Hexagonal cracked clay patch", "Damp soil depression", "Tidal rock shelf", "Gully wall transition module", "Terraced slope edge transition", "Far-distance coastal ridge silhouette"]
NEAR = [("LowCliff_4m", N.low_cliff), ("BasaltSteps_ThreeRises", N.basalt_steps), ("SeatStone_FlatTop", N.seat_stone), ("EdgeStones_2mRow", N.edge_stones), ("ScreeTongue_NarrowFan", N.scree_tongue), ("TurfBank_3m", N.bank_turf), ("DripLedge_OverPath", N.drip_ledge), ("CaveCell_LowCliff", N.cave_cell), ("LeaningSlab_ForOne", N.leaning_slab), ("TurfSteps_ThreeLedges", N.turf_steps),
        ("Hummocks_WithTrack", N.hummocks), ("PathSlab_Polished", N.path_slab), ("ShingleWedge_WallFoot", N.shingle_wedge), ("RootSteps_SmallBank", N.root_steps), ("ClayPan_DriedPuddle", N.clay_pan), ("RutHollow_CartTrack", N.rut_hollow), ("ShelfSteps_Landing", N.shelf_steps), ("CutBank_SunkenPath", N.cut_bank), ("TurfSteps_SlopeEnd", N.turf_steps_end), ("ArchHeadland_120m", N.arch_headland)]
ITEMS = [(621 + i, d, NM[i], f, "No Nanite needed, single LOD" if i == 19 else "Nanite on; without Nanite LOD1 50 % at 15 m, LOD2 20 % at 35 m") for i, (d, f) in enumerate(NEAR)]
if W: ITEMS += [(1121 + i, d, NM[i], f, "No Nanite needed, single LOD" if i == 19 else "Nanite on; without Nanite LOD1 50 % at 30 m, LOD2 20 % at 70 m") for i, (d, f) in enumerate(W.BROAD)]
CAT = "Terrain and geological formations"
# pieces that join a different module: their ends are fitted to the outline of that module (weld.py)
C6, C3, BK, TE, GU = "cliff6_end", "cliff3_end", "bank_end", "terrace_end", "gully_high_end"; q = 10.803795793885271, -3.85507874293668
FIT = {1121: [(0, 0, 180, [(C6, 0, 0)], 1), (16, 0, 0, [(C6, 0, 0)], 0)], 1128: [(0, 0, 180, [(C6, 0, 0)], 1), (8, 0, 0, [(C6, 0, 0)], 0)], 627: [(0, 0, 180, [(C3, 0, 0)], 1), (4, 0, 0, [(C3, 0, 0)], 0)],
       1126: [(0, 0, 180, [(BK, 0, 0)], 1), (*q, -45, [(BK, -.62, 0)], 0)], 1130: [(0, 0, 180, [(TE, 0, 0), (TE, -4, 2)], 1), (8, 0, 0, [(TE, 0, 0), (TE, 4, 2)], 0)],
       1138: [(0, 0, 180, [(GU, 0, 0)], 1), (0, -3.4, 180, [(GU, 0, 0)], 0)], 1139: [(0, 0, 180, [(TE, 0, 0)], 1), (4, 4, 90, [(TE, 0, 0)], 0)]}
def tile_seams(me): import cut_caps; [cut_caps.snap_seam(me, ax, 4.) for ax in (0, 1)]
TAMED = (627, 628, 1121, 1127, 1128, 1129)          # thin bed edges mended later (geo_base.tame): the collision stays as it was
def fitted(n, f):
    if n in TAMED: f = N.mended(f)
    return (lambda seed: dict(f(seed), post=ends(*FIT[n]))) if n in FIT else (lambda seed: dict(f(seed), post=tile_seams)) if n == 1135 else f
def main():
    for n, d, nm, f, l in ITEMS: B.add(n, d, nm, CAT, fitted(n, f), lod=l, priority="P1_Map_Core" if n <= 1000 else "P2_Map_Variation")
    import orra_ground_hulls; orra_ground_hulls.wrap(B, {"ScreeTongue_NarrowFan": (28, 16), "PathSlab_Polished": (6, 0), "BoulderField_WithTrack": (31, 30), "ScreeApron_8m_Path": (28, 0), "RiverBluff_Bend45": (48, 0, .10), "GrassRidge_14m": (28, 0), "StormBeach_ThreeRidges": (16, 0), "TidalPlatform_SurgeGullies": (24, 0), "TerraceNose_90deg": (24, 0)})      # collision fitted to the finished surface
    import cut_caps; cut_caps.wrap(B, ("ShingleWedge_WallFoot", "ScreeApron_8m_Path", "StormBeach_ThreeRidges", "MudFlat_8m_Channel",), sections=("LowCliff_4m", "CaveCell_LowCliff", "ShelfSteps_Landing", "TidalPlatform_SurgeGullies", "TwinCave_OneHall", "TurfSteps_ThreeLedges", "TurfSteps_SlopeEnd"), settle=("StormBeach_ThreeRidges", "MudFlat_8m_Channel"))
    return B.run()

if __name__ == "__main__": main()
