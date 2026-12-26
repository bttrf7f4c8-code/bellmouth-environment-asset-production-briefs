#!/usr/bin/env python3
"""ORRA Batch_039 - Containers, carryable and freight versions: ORRA-0881 to 0900 (V2) and ORRA-1381 to 1400 (V3).

    python generator.py --previews --closeups                        # bpy as a module
    blender -b --factory-startup -P generator.py -- --previews       # or inside Blender 5.2 LTS
Options: --only 881,1400  --skip-textures  --detail 0.5  --samples 40  --threads 2  --out DIR
"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cargo_base import *
MODS = ["cargo_small", "cargo_hand", "cargo_large", "cargo_freight"]
for m_ in MODS:
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), m_ + ".py")): globals().update({k: v for k, v in vars(importlib.import_module(m_)).items() if not k.startswith("_")})
B = FBatch("Batch_039", CAT + ", carryable and freight versions", __file__, grid=.5)
NAMES = ['Small closed wooden crate', 'Large reinforced shipping crate', 'Open empty crate', 'Split crate debris', 'Round wooden barrel', 'Metal-banded supply barrel', 'Open barrel container', 'Stackable ceramic jars', 'Clay storage amphora', 'Woven supply basket', 'Canvas drawstring sack', 'Flat sealed parcel', 'Rolled blanket cargo bundle', 'Wooden tool caddy', 'Small leather satchel', 'Weatherproof equipment case', 'Glass specimen jar', 'Mineral sample tray', 'Wrapped fabric supply roll', 'Tagged salvaged parts container']
def add(num, desc, fn, role="primary", **kw):
    if fn in globals(): B.add(num, desc, NAMES[(num - 381) % 500], CAT, globals()[fn], role=role, priority="P2_Settlement_Detail", **kw)
add(881, "PostBox_SlidingLid", "slide_box")
add(882, "BracedCrate_TwoPoles", "pole_crate")
add(883, "BottleCrate_TwelveCells", "cell_crate")
add(884, "BurstBox_OnStone", "burst_box")
add(885, "ShoulderKeg_BrassTap", "shoulder_keg")
add(886, "SupplyKeg_ScrewLid", "screw_keg")
add(887, "BackTub_ShoulderStraps", "back_tub")
add(888, "CrockStack_IronCarrier", "crock_carrier")
add(889, "HandAmphora_RopeNet", "net_amphora")
add(890, "PackBasket_BlanketRoll", "pack_basket")
add(891, "FloatPouch_BrassEyelets", "float_pouch")
add(892, "LetterBundle_WaxSeals", "letter_bundle")
add(893, "BedRoll_ShoulderSling", "bed_roll")
add(894, "NailTote_SixCells", "nail_tote")
add(895, "BeltPouch_Notebook", "belt_pouch")
add(896, "SurveyCase_OpenLid", "survey_case")
add(897, "VialRack_SixSamples", "vial_rack")
add(898, "PocketCabinet_TwentyStones", "pocket_cabinet")
add(899, "ClothBolts_StrapPair", "cloth_bolts")
add(900, "PartsTub_WireTags", "parts_tub")
add(1381, "CratePallet_RopeNet", "crate_pallet")
add(1382, "MachineCrate_ChainSling", "machine_crate")
add(1383, "BulkBin_DropSide", "bulk_bin")
add(1384, "BurstFreightCrate_Field", "burst_freight")
add(1385, "CaskPyramid_SixOnDunnage", "cask_pyramid")
add(1386, "CageTank_BottomValve", "cage_tank")
add(1387, "BrineVat_LiftingBeam", "brine_vat")
add(1388, "JarFreight_StrawCrate", "jar_freight")
add(1389, "AmphoraRack_TwelvePlaces", "amphora_rack")
add(1390, "FreightHamper_OnWheels", "freight_hamper")
add(1391, "BulkSack_FourLoops", "bulk_sack")
add(1392, "PanelFreight_AFrame", "panel_freight")
add(1393, "BlanketBale_IronBands", "blanket_bale")
add(1394, "SiteToolCart_TwoWheels", "tool_cart")
add(1395, "PostPanniers_OnSaddleFrame", "post_panniers")
add(1396, "ExpeditionCase_PressureValve", "expedition_case")
add(1397, "GreatJar_TransportCage", "great_jar")
add(1398, "CoreTrays_FiveHigh", "core_trays")
add(1399, "SailclothRolls_ThreeOnSkid", "cloth_rolls")
add(1400, "SalvageSkip_LiftingLugs", "salvage_skip")
def main(): return B.run()
if __name__ == "__main__": main()
