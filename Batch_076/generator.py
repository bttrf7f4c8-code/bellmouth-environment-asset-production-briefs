#!/usr/bin/env python3
"""ORRA Batch_076 - the town in the distance: light-weight far views of houses, harbour, landmarks and hills for the backgrounds of the concept pictures.

    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only HillBlock_Dense --previews
    python scenes.py                                       assembly pictures (needs the .blend of a full build)
"""
import csv, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from ft_base import *
from ft_base import FT, PT, LEAF, SMOKE, GLOW, RIDGE
import ft_town, ft_harbour, ft_land
_c = f"{HERE}/../catalog/Orra_Bellmouth_3000_Asset_Catalog.csv"; ROWS = {int(q["asset_id"][-4:]): (q["asset_name"], q["category"], q["priority"]) for q in csv.DictReader(open(_c, encoding="utf-8-sig"))} if os.path.exists(_c) else {}
class ConceptBatch(Batch):
    def write(s, entries, partial):
        super().write(entries, partial)
        if any(SMOKE in a["material_slots"] for a in s.manifest["assets"]): s.manifest["two_sided"] = [SMOKE]; json.dump(s.manifest, open(f"{s.out}/manifest.json", "w", encoding="utf-8"), indent=1)
B = ConceptBatch("Batch_076", "The town in the distance: far views of hillside houses, harbour, landmarks, bridges, trees and hills for the backgrounds of the concept pictures", __file__)
def add(num, desc, mod, fn): t, c, p = ROWS.get(num, (desc, "Architecture", "P2_Map_Variation")); B.add(num, desc, t, c, getattr(mod, fn), role="companion", priority=p, lod="One LOD; no collision; keep the distance named in the notes")
add(1009, "FarTown_QuayRow72m", ft_town, "quay_row")
add(1010, "FarTown_HillBlock_Dense", ft_town, "block_dense")
add(1010, "FarTown_HillBlock_Square", ft_town, "block_square")
add(1010, "FarTown_HillBlock_Gardens", ft_town, "block_gardens")
add(1010, "FarTown_HillEdge_Right", ft_town, "edge_right")
add(1010, "FarTown_HillEdge_Left", ft_town, "edge_left")
add(1013, "FarTown_Warehouses54m", ft_town, "warehouses")
add(1012, "FarTown_CouncilHall", ft_town, "council_hall")
add(1014, "FarTown_Farm", ft_town, "farm")
add(1093, "FarHarbour_Crane_JibUp", ft_harbour, "crane_up")
add(1093, "FarHarbour_Crane_JibOut", ft_harbour, "crane_out")
add(1260, "FarHarbour_EngineHall", ft_harbour, "engine_hall")
add(1094, "FarHarbour_ShipHall", ft_harbour, "yard_hall")
add(1405, "FarHarbour_Steamer", ft_harbour, "steamer")
add(1406, "FarHarbour_FishingFleet", ft_harbour, "fleet")
add(1406, "FarHarbour_BoatUnderSail", ft_harbour, "sailer")
add(1098, "FarHarbour_Mole72m", ft_harbour, "mole")
add(1280, "FarLandmark_ClockTower", ft_land, "clock_tower")
add(1096, "FarLandmark_HeadlandBell", ft_land, "headland_bell")
add(1116, "FarBridge_StoneFiveArches", ft_land, "stone_bridge")
add(1116, "FarBridge_IronArch", ft_land, "iron_bridge")
add(1117, "FarBridge_PipeSuspension", ft_land, "pipe_bridge")
add(1162, "FarTrees_BroadGroup", ft_land, "grove")
add(1165, "FarTrees_NarrowRow48m", ft_land, "cypresses")
add(1140, "FarHill_Wooded300m", ft_land, "hill_wood")
add(1140, "FarHill_Fields280m", ft_land, "hill_fields")
add(1207, "FarFields_Terraces64m", ft_land, "terraces")
add(1216, "FarFields_Glasshouses", ft_land, "glasshouses")
add(1260, "FarSmoke_Stack30m", ft_land, "smoke_stack")
if __name__ == "__main__": B.run()
