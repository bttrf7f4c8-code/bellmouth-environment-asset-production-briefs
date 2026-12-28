#!/usr/bin/env python3
"""ORRA Batch_082 - second pass on the twelve concept pictures: far woods and hills made of tree pictures, wide bakery awning, running water in the street channel, white outfall cascade, net gallery, torn market cloth.

    python bake_tree_cards.py                             first: paints the tree pictures from the trees of the library
    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only NetGallery --previews
"""
import csv, importlib, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from go_base import *
import orra_core as core, water_base
_c = f"{HERE}/../catalog/Orra_Bellmouth_3000_Asset_Catalog.csv"; ROWS = {int(q["asset_id"][-4:]): (q["asset_name"], q["category"], q["priority"]) for q in csv.DictReader(open(_c, encoding="utf-8-sig"))} if os.path.exists(_c) else {}
B = WaterBatch("Batch_082", "Second pass on the concept pictures: far woods made of tree pictures, wide awning, running water, cascade, net gallery", __file__, grid=.5)
SETS = (("sp_cards", ((162, "TreePicture_BroadOak", "t_oak"), (168, "TreePicture_LowSpreading", "t_spread"), (173, "TreePicture_PaleShadeTree", "t_pale"), (662, "TreePicture_SlimYoungOak", "t_young"), (1164, "TreePicture_RockPine", "t_rockpine"), (164, "TreePicture_SaltPine", "t_saltpine"), (165, "TreePicture_Cypress", "t_cypress"), (171, "TreePicture_WetlandShrub", "t_shrub"),
                      (1162, "FarWood_Patch44m", "patch"), (1162, "FarWood_Edge60m", "edge"), (1140, "FarHill_WoodedTrees300m", "wooded300"), (1140, "FarHill_WoodedRidge420m", "ridge420"), (1140, "FarHill_ValleySide160m", "valley"))),
        ("sp_town", ((1010, "FarTown_LooseHillside176m", "hillside"), (1010, "FarTown_LowShore200m", "shore"), (1010, "FarTown_FlatQuarter190m", "flat"))),
        ("sp_street", ((1063, "BakeryFront_AwningFullWidth", "awning_full"), (110, "DrainageChannel_RunningWater2m", "channel_run"), (110, "DrainageChannel_RunningWater_IntoGrate", "channel_grate"), (1241, "WashFountain_ArcadeStart", "arcade_start"))),
        ("sp_ground", ((101, "PaleSettRoad_4m_A", "road_a"), (101, "PaleSettRoad_4m_B", "road_b"))),
        ("sp_rill", ((641, "GardenStream_StoneKerb_Straight2m", "straight"), (641, "GardenStream_StoneKerb_CurveR4_22", "curve"))),
        ("sp_shore", ((1260, "PumpHall_OutfallCascade", "cascade"), (91, "NetGallery_Bay3m", "gallery_bay"), (91, "NetGallery_EndPost", "gallery_end"), (91, "NetGallery_Cloth3m", "gallery_cloth"), (91, "NetGallery_HangingNetPale", "net_cream"), (91, "NetGallery_HangingNetRed", "net_red"), (379, "MarketCloth_TornCream", "torn_cloth"))),
        ("sp_basin", ((1260, "PumpHall_WideBasin_CurtainBay", "curtain_bay"), (1260, "PumpHall_WideBasin_MainBay", "inlet_bay"), (1260, "PumpHall_WalkBay_OpenStart", "walk_start"), (1260, "PumpHall_WideBasin_EndWall", "basin_end"))),
        ("sp_hall", ((1260, "PumpHall_BellLamp_GreenCage", "bell_lamp"), (271, "TableCloth_BlueStripes_OverTheEdge", "table_cloth"))),
        ("sp_fish", ((362, "FishCounter_SilverMackerelInLumpIce", "counter"), (362, "LumpIce_Heap", "heap"))))
def main():
    for m, items in SETS:
        M = importlib.import_module(m)
        for num, desc, fn, *mate in items:
            t, c, p = ROWS.get(num, (desc, "Terrain", "P2_Map_Variation")); B.add(num, desc, t, c, getattr(M, fn), role="companion", priority=p)
            if mate: B.pairs[desc] = mate[0]
    plain = water_base.shot
    def shot(objs, path, lo, hi, gz, under, **v):
        """Water pieces keep the picture of the water batches; everything else is framed by its size."""
        if "fill" not in v: return plain(objs, path, lo, hi, gz, under, **v)
        grey = [o for o in bpy.context.scene.objects if o not in objs and o.type == "MESH" and not o.name.startswith("PV_")]; [setattr(o, "hide_render", True) for o in grey]; e = v.pop("pitch", None)
        if e is not None: v.update(eye=float(max(hi[0] - lo[0], hi[1] - lo[1])) * .8 * math.tan(math.radians(e)) + float(hi[2]) * .35, refs=False)          # hills: seen from high up and far away
        core.frame_preview([objs[0]], path, ground_z=v.pop("ground_z", gz), **v)
    water_base.shot = shot
    return B.run()
if __name__ == "__main__": main()
