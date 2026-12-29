#!/usr/bin/env python3
"""ORRA Batch_011 - Bellmouth street fit set: pieces cut to the street and quay sizes measured in Unreal (map Reach123, December 2026).

    python generator.py --previews
    blender -b --factory-startup -P generator.py -- --previews
Options: --only 1101,2110 or --only RiseStreet_1m_A   --skip-textures   --samples 40   --threads 2   --out DIR

Libraries: roads_v1.py (first edition), roads_v2.py (Batch_006), street_parts.py (this set). street_fitter.py cuts sections to any measured length and pitch.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from orra_core import *
from street_parts import *
import roads_v1 as R1, roads_v2 as R2

CAT = "Roads, pathways and circulation"

import orra_core, orra_dock, dock_list
orra_dock.named(orra_core, dock_list.PARTS)          # parts that hung in the air (named one by one in dock_list.py)
def main():
    B = Batch("Batch_011", "Bellmouth street fit set (measured uphill street and quay)", __file__); A, C = "alternate", "companion"
    add = lambda n, d, a, f, **k: B.add(n, d, a, CAT, f, **{"priority": "P1_Map_Core" if n < 1001 else "P2_Map_Variation", **k})
    n = "Uneven cobblestone road tile"; add(1101, "RiseStreet_1m_A", n, rise_street); add(1101, "RiseStreet_1m_B", n, rise_street, role=A, var=1); add(1101, "RiseStreet_1m_C", n, rise_street, role=A, var=2)
    add(1101, "RiseStreet_1m_Grip", n, rise_street, role=A, var=3, grip=True); add(1101, "RiseStreet_050", n, rise_street, role=C, var=4, L=.5); add(1101, "RiseStreet_025", n, rise_street, role=C, var=5, L=.25)
    add(1101, "RiseStreet_Steep1055", n, rise_street, role=C, var=6, L=1.0546, grip=True, h1=math.radians(1.4404) / 2); add(1101, "RiseStreet_Foot521_050", n, rise_street, role=C, var=7, L=.5, bend=math.radians(5.2101)); add(1101, "RiseStreet_Crest5_050", n, rise_street, role=C, var=8, L=.5, bend=math.radians(-5.))
    add(1101, "RiseStreet_EntryTaper", n, rise_taper, role=C)
    n = "Flat stone pedestrian path tile"; add(602, "RiseWalk_W120_1m_A", n, rise_walk); add(602, "RiseWalk_W120_1m_B", n, rise_walk, role=A, var=1); add(602, "RiseWalk_W90_1m", n, rise_walk, role=A, var=2, W=.9); add(602, "RiseWalk_W60_1m", n, rise_walk, role=A, var=3, W=.6)
    add(602, "RiseWalk_W120_050", n, rise_walk, role=C, var=4, L=.5); add(602, "RiseWalk_W120_025", n, rise_walk, role=C, var=5, L=.25); add(602, "RiseWalk_W120_Foot521_050", n, rise_walk, role=C, var=6, L=.5, bend=math.radians(5.2101)); add(602, "RiseWalk_W120_Crest5_050", n, rise_walk, role=C, var=7, L=.5, bend=math.radians(-5.)); add(602, "RiseWalk_W120_EntryTaper", n, walk_taper, role=C)
    n = "Roadside drainage channel"; add(2110, "RiseEdge_1m_A", n, rise_edge); add(2110, "RiseEdge_1m_B", n, rise_edge, role=A, var=1); add(2110, "RiseEdge_050", n, rise_edge, role=C, var=2, L=.5)
    add(2111, "RiseStreet_Grate1m", "Cast drainage grate", rise_street, var=9, grate=True); add(2107, "RiseEdge_Return90", "Curved curb segment", rise_return)
    n = "Curb cut accessibility ramp"; add(2109, "RiseWalk_RampMid1m", n, walk_ramp); add(2109, "RiseWalk_RampFlareL", n, walk_ramp, role=C, side=-1); add(2109, "RiseWalk_RampFlareR", n, walk_ramp, role=C, side=1); add(2109, "RiseStreet_CrossWalk1m", n, rise_cross, role=C); add(2109, "RiseStreet_CrossEdge1m", n, rise_cross, role=C, edge=True)
    n = "Flat stone pedestrian path tile"; add(1602, "QuayStreet_1m_A", n, quay_street); add(1602, "QuayStreet_1m_B", n, quay_street, role=A, var=1); add(1602, "QuayStreet_Grate1m", n, quay_street, role=C, var=2, grate=True)
    n = "Roadside drainage channel"; add(610, "QuayDrain_Inset1m", n, quay_drain); add(610, "QuayDrain_LayOn1m", n, quay_drain, role=C, layon=True); add(610, "QuayDrain_LayOnEnd", n, quay_drain, role=C, layon=True, end=True)
    n = "Uneven cobblestone road tile"; add(2101, "PitchRoad_EntryTaper", n, kit_road_taper, role=C); add(2101, "PitchRoad_EntryTaper_W2", n, kit_road_taper, role=C, W=2.); add(2102, "PitchPave_EntryTaper", "Flat stone pedestrian path tile", walk_taper, role=C, W=2., drop=.17, kit=True)
    n = "Roadside drainage channel"; add(1610, "KerbDrain_EntryTaperL", n, kit_kerb_taper, role=C); add(1610, "KerbDrain_EntryTaperR", n, kit_kerb_taper, role=C, right=True)
    for num, d, a, f, dt in ((112, "CulvertEntrance", "Covered culvert entrance", R1.culvert, .35), (114, "TerracedWall", "Tall terraced retaining wall", R1.terraced_wall, .45), (119, "SwitchbackLanding", "Switchback trail landing", R1.switchback, .45)): add(num, d + "_Light", a, light(f, dt, num, d), role=A)
    R2.CULL.update(f"{catalog_ids(i['num'])[0]}_{i['desc']}" for i in B.items if i["desc"].endswith("_Light") or i["desc"].startswith(("RiseEdge", "KerbDrain", "RiseWalk_Ramp")))
    return B.run()

if __name__ == "__main__": main()
