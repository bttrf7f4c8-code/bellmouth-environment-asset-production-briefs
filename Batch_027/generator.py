#!/usr/bin/env python3
"""ORRA Batch_027 - Roads, stairs and bridges, narrow footpath versions ORRA-0601 to 0620 (V2) and wide service versions ORRA-1101 to 1120 (V3).
ORRA-0602, 0610 and 1101 were made for the measured Bellmouth streets and are in Batch_011.

    python generator.py --previews --closeups                        # bpy as a module
    blender -b --factory-startup -P generator.py -- --previews       # or inside Blender 5.2 LTS
Options: --only 601,1116  --skip-textures  --detail 0.5  --samples 40  --threads 2  --out DIR
"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from way_base import *
MODS = ["way_narrow", "way_wide", "way_bridges"]
for m_ in MODS:
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), m_ + ".py")): globals().update({k: v for k, v in vars(importlib.import_module(m_)).items() if not k.startswith("_")})
B = FBatch("Batch_027", CAT + ", narrow and wide versions", __file__, grid=.5)
NAMES = ["Uneven cobblestone road tile", "Flat stone pedestrian path tile", "Wet setts street crossing", "Compacted gravel lane tile", "Packed earth footpath tile", "Mossy stairs path tile", "Curved curb segment", "Corner curb segment", "Curb cut accessibility ramp",
         "Roadside drainage channel", "Cast drainage grate", "Covered culvert entrance", "Low retaining wall", "Tall terraced retaining wall", "Timber boardwalk section", "Stone footbridge span", "Suspended footbridge deck", "Covered bridge entrance",
         "Switchback trail landing", "Public stair rest landing"]
def add(num, desc, fn, role="primary", **kw): B.add(num, desc, NAMES[(num - 101) % 500], CAT, globals()[fn], role=role, priority="P1_Map_Core" if num <= 1000 else "P2_Map_Variation", **kw)
C = "companion"
add(601, "LaneCobble_CentreGutter", "lane_cobble")
add(603, "SteppingStones_LaneCrossing", "stepping_stones")
add(604, "GravelWalk_BoardEdge", "gravel_walk")
add(605, "GrassPath_TroddenLine", "grass_path")
add(606, "GardenSteps_SingleSlabs", "slab_steps")
add(607, "EdgeStones_CurveR1", "edge_stones", R=1.)
add(607, "EdgeStones_Straight1m", "edge_stones", C)
add(608, "CornerCurb_GuardStone", "guard_corner")
add(609, "CurbCut_GroovedSlab", "groove_ramp")
add(611, "DrainGrate_StoneRosette", "rose_drain")
add(612, "Culvert_SlabCrossing", "slab_culvert")
add(613, "DryWall_LeaningCoping", "dry_wall")
add(614, "TerraceWall_FlyingSteps", "flying_steps")
add(615, "PlankWalk_OneRail", "duck_walk")
add(616, "ClapperBridge_ThreeSlabs", "clapper")
add(617, "WireBridge_Span10m", "wire_bridge")
add(618, "CoveredWalk_Entrance", "covered_entry")
add(618, "CoveredWalk_Bay2m", "covered_bay", C)
add(619, "PathHairpin_LogSteps", "switch_logs")
add(620, "LaneStair_SeatNiche", "bench_landing")
add(1102, "FlagRoad_CartTracks", "cart_flags")
add(1103, "TramCrossing_FlaggedWalk", "tram_crossing")
add(1104, "GravelRoad_GrassCentre", "grass_centre_road")
add(1105, "EarthTrack_LogGutters", "rut_track")
add(1106, "SteppedStreet_CartRamps", "cart_steps")
add(1107, "HeavyKerb_CurveR6", "heavy_kerb", R=6.)
add(1107, "HeavyKerb_Straight2m", "heavy_kerb", C)
add(1108, "CornerKerb_ThreeBollards", "bollard_corner")
add(1109, "CurbCut_CartEntry", "cart_entry")
add(1110, "DeepChannel_StoneCovers", "deep_channel")
add(1110, "DeepChannel_Open", "deep_channel", C, cover=False)
add(1111, "DrainGrate_TwinFrame", "twin_grate")
add(1112, "Culvert_TwinArch", "twin_culvert")
add(1113, "PromenadeWall_PierAndRails", "pier_wall")
add(1114, "TerraceWall_BlindArch", "arch_wall")
add(1115, "CargoBoardwalk_IronFrame", "cargo_deck")
add(1116, "StoneBridge_RiverSpan9m", "river_span")
add(1116, "StoneBridge_RiverPier", "river_pier", C)
add(1116, "StoneBridge_FloodArch_RoundDoor", "flood_abutment", C)
add(1116, "StoneBridge_ClampedPipe", "bridge_pipe", C)
add(1117, "PipeBridge_Span_1of3", "pipe_span")
add(1117, "PipeBridge_Span_2of3", "pipe_span", C, k=1)
add(1117, "PipeBridge_Span_3of3", "pipe_span", C, k=2)
add(1117, "PipeBridge_Tower", "pipe_tower", C)
add(1117, "PipeBridge_Approach_Anchors", "pipe_anchor", C)
add(1118, "CoveredCartBridge_StoneGate", "cart_portal")
add(1118, "CoveredCartBridge_LatticeBay3m", "cart_bay", C)
add(1119, "HairpinLanding_CartTurn", "cart_hairpin")
add(1120, "StairLanding_LampPillars", "lamp_landing")
def main():
    import cut_caps; cut_caps.wrap(B, ("LaneCobble_CentreGutter", "FlagRoad_CartTracks", "DeepChannel_Open", "DeepChannel_StoneCovers",))
    return B.run()
if __name__ == "__main__": main()
