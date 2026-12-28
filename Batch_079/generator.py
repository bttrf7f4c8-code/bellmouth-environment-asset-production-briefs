#!/usr/bin/env python3
"""ORRA Batch_079 - the twelve concept pictures as complete layouts, with the pieces that were still missing for them.

    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only SpringGrotto_Overhang --previews
    python make_sky.py textures/T_BM_SkyTwilight_BC.png 4096   twilight sky panorama (PNG and HDR)
    python scenes.py                                       the twelve layouts and their pictures (needs the .blend files of the batches they use)
"""
import csv, importlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from go_base import *
_c = f"{HERE}/../catalog/Orra_Bellmouth_3000_Asset_Catalog.csv"; ROWS = {int(q["asset_id"][-4:]): (q["asset_name"], q["category"], q["priority"]) for q in csv.DictReader(open(_c, encoding="utf-8-sig"))} if os.path.exists(_c) else {}
class SceneBatch(WaterBatch):
    def write(s, entries, partial):
        super().write(entries, partial)
        for m in s.manifest["materials"]:
            if m["name"] == "M_BM_SkyTwilight": m.update(kind="emissive", texture_px=4096, textures={}, shader_maps=dict(SKY="textures/T_BM_SkyTwilight_BC.png", SKYLIGHT="textures/T_BM_SkyTwilight_HDR.hdr"), notes="Unlit. SKY (sRGB on, no mips needed) into Emissive at UV0. SKYLIGHT is the same sky in linear values for a Sky Light with a specified cubemap; it is not used by the mesh.")
        for a in s.manifest["assets"]:
            if "FarSky" in a["name"]: a["faces_inward"] = True          # seen from inside; tools/orient_check.py then asks for the opposite
        json.dump(s.manifest, open(f"{s.out}/manifest.json", "w", encoding="utf-8"), indent=1)
B = SceneBatch("Batch_079", "The twelve concept pictures as complete layouts, with the pieces that were missing for them", __file__, grid=.5)
SETS = (("cs_moss", ((1127, "SpringGrotto_MossCurtain_2m", "wide"), (1127, "SpringGrotto_MossCurtain_1m", "narrow"))), ("cs_spring", ((1127, "SpringGrotto_Overhang", "overhang"), (1153, "SpringGrotto_ThreeArchFront", "arcade"), (1158, "SpringGrotto_TorrentBed", "torrent"), (1158, "SpringGrotto_TorrentWater", "torrent_water", "SpringGrotto_TorrentBed"), (1145, "SpringGrotto_PoolBasin", "pool"), (1145, "SpringGrotto_PoolWater", "pool_water", "SpringGrotto_PoolBasin"))),
        ("cs_iron", ((1116, "StoneBridge_ClampedPipe_LeftHand", "pipe_left"), (1038, "LouvredScreen_FourPanels", "screen4"), (1038, "LouvredScreen_TwoPanels", "screen2"), (85, "MooringLine_Taut", "line_taut"), (85, "MooringLine_Slack6m", "line_slack"))),
        ("cs_green", ((1181, "GreenTurf_Plain", "turf_a"), (1181, "GreenTurf_Daisies", "turf_b"), (1200, "GreenMeadow_WhiteUmbels", "meadow_a"), (1200, "GreenMeadow_VioletSpikes", "meadow_b"), (1194, "FlowerVerge_2m", "verge"))),
        ("cs_farm", ((1211, "FieldChannel_DryStone4m", "straight"), (1211, "FieldChannel_DryStone4mWater", "water_straight", "FieldChannel_DryStone4m"), (1211, "FieldChannel_SluiceDrop", "drop"), (1211, "FieldChannel_SluiceDropWater", "water_drop", "FieldChannel_SluiceDrop"))),
        ("cs_shore", ((1096, "HeadlandBell_RockyPoint", "headland"), (1124, "ShoreRocks_Group", "rocks_a"), (1137, "ShoreRocks_Skerry", "rocks_b"))),
        ("cs_fish", ((362, "FishBox_Mackerel", "single"), (362, "FishBoxes_StackOfTwo", "stack"))),
        ("cs_chard", ((1207, "ChardRow_FullGrown2m", "row"),)),
        ("cs_pear", ((175, "PearBough_FromTheStem", "bough"),)),
        ("cs_sky", ((1140, "FarSky_TwilightDome", "dome"),)))
def main():
    for m, items in SETS:
        M = importlib.import_module(m)
        for num, desc, fn, *mate in items:
            t, c, p = ROWS.get(num, (desc, "Terrain", "P2_Map_Variation")); B.add(num, desc, t, c, getattr(M, fn), role="companion", priority=p)
            if mate: B.pairs[desc] = mate[0]
    return B.run()
if __name__ == "__main__": main()
