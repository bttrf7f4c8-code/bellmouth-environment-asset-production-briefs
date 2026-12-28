#!/usr/bin/env python3
"""ORRA Batch_081 - lighter levels of detail (LOD1, LOD2) for the 41 plants that are placed most.

    python generator.py --skip-textures --previews             full rebuild: FBX, .blend, manifest, previews
    python generator.py --skip-textures --only 0162            one family

The meshes are made from the delivered FBX files of the source batches with tools/leaf_lod: the whole repository is needed. The textures are the ones of the source batches."""
import csv, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, f"{HERE}/../tools/leaf_lod"]
import bpy, numpy as np
import orra_core as core
from orra_flora import FBuf, FBatch
import tree_base                                        # registers the barks
from kit_tint import tint_instance
from leaf_lod import load, reduce
ROOT = os.path.dirname(HERE); ROWS = {int(q["asset_id"][-4:]): (q["asset_name"], q["category"], q["priority"]) for q in csv.DictReader(open(f"{ROOT}/catalog/Orra_Bellmouth_3000_Asset_Catalog.csv", encoding="utf-8-sig"))}
for q in csv.DictReader(open(f"{ROOT}/shared/MATERIAL_TINTS.csv", encoding="utf-8")):
    if q["slot"] in ("M_BM_FoliageAtlas_LavenderBlue", "M_BM_FoliageAtlas_WisteriaLilac"): tint_instance(q["textures_of"], q["slot"][len(q["textures_of"]) + 1:], tuple(float(q[k]) for k in "rgb")); core.MAT_KIND[q["slot"]] = "foliage"
SOURCES = {
    "Batch_007": "0161_WindShapedOak 0162_MatureBroadOak 0164_TwistedSaltPine 0165_TallNarrowSpruce 0166_OrchardTree 0167_PollardStreetTree 0168_LowSpreadingTree 0170_LeaningWillow 0171_WetlandShrub 0173_PaleShadeTree 0174_SunwardTree 0179_ThinBirch 0180_WindbreakHedge_2m",
    "Batch_030": "0661_LowWindOak 0662_SlimYoungOak 0679_ThreeStemBirch 1161_LyingCoastOak 1162_HollowGiantOak 1164_RockPine_EightPads 1165_RidgeSpruce_TwoTops 1168_MeetingTree_FlatRoof 1170_SplitWillow_LeafRoom 1173_SevenLayerPaleTree 1179_TwinHangingBirch 1180_LaidFieldHedge_2m",
    "Batch_031": "1186_ReedWall_2m 1195_ThornThicket_2m6 1200_FullMeadow_3m",
    "Batch_052": "1662_HalfCrownOak_StubSide 2161_BankOak_WaterArm",
    "Batch_077": "0165_Cypress_SlimColumn 0197_Wisteria_Run2m",
    "Batch_079": "1181_GreenTurf_Plain 1181_GreenTurf_Daisies 1194_FlowerVerge_2m 1200_GreenMeadow_WhiteUmbels 1200_GreenMeadow_VioletSpikes 1207_ChardRow_FullGrown2m",
    "Batch_080": "0194_Lavender_MoundFullBloom 1702_LavenderHedge_FullBloom2m 1162_FarTrees_LeafyGroup"}
#        leaves kept, triangles of the wood kept, twigs below this size go (m), bent leaves simplified to
LEVELS = {1: dict(keep=.38, solid=.35, twigs=0., fine=None, least=80), 2: dict(keep=.12, solid=.10, twigs=.5, fine=.4, least=40)}
SPECIAL = {(k, 2): dict(keep=.20, solid=.25, twigs=.1, fine=.7) for k in ("ReedWall_2m",)}                                            # (desc, level): other numbers for single pieces
SPECIAL.update({(k, 2): dict(rim=True) for k in ("LeaningWillow", "FullMeadow_3m", "Wisteria_Run2m", "GreenMeadow_VioletSpikes")})          # a few long shoots make their outline
TABLE = json.load(open(f"{HERE}/lod_table.json")) if os.path.exists(f"{HERE}/lod_table.json") else {}          # growth of the leaves that stay, measured by calibrate.py
core.settle = lambda buf, log=None, **k: buf             # nothing is moved here: every mesh stays exactly on its source
leaf = lambda s: core.MAT_KIND.get(s) == "foliage"


def view(name, src):
    """Camera of the preview. The ground lies at z = 0, as in the pictures of level 0; what hangs or reaches far below its pivot gets it under its lowest point."""
    v = dict(az=-60, fill=.80, eye=1.7) if max(src["dimensions_m"]) > 4 else dict(az=-60, fill=.72, eye=1.3)
    if src["bounds_min_m"][2] > -.65 and not any(k in name for k in ("Bough", "Hanging", "Wisteria_Run")): v["ground_z"] = 0.
    return v


def level(batch, name, n):
    def make(seed):
        a = load(f"{ROOT}/{batch}/meshes/ORRA-{name}.fbx"); src = next(q for q in json.load(open(f"{ROOT}/{batch}/manifest.json", encoding="utf-8"))["assets"] if q["name"] == "ORRA-" + name); assert a["slots"] == src["material_slots"], (a["slots"], src["material_slots"])
        b = FBuf(); b.mats = list(a["slots"]); t = 0
        for q in reduce(a, leaf, seed=seed % 97, **dict(LEVELS[n], grow=TABLE.get(name, {}).get(str(n), {}).get("grow", 1.), **SPECIAL.get((name[5:], n), {}))):
            for m in np.unique(q["M"]):
                i = np.nonzero(q["M"] == m)[0]; u, f = np.unique(q["F"][i], return_inverse=True); b.add(q["V"][u], f.reshape(-1, 3), q["U"][i], q["C"][u], a["slots"][m], q["N"][u], q["W"][u]); t += len(i)
        v = view(name, src); lo = src["bounds_min_m"]
        return dict(buf=b, pivot=src["pivot"], hulls=[], view=v, lod=f"level {n} of ORRA-{name} ({batch}); {t} of {len(a['M'])} triangles", notes=f"Level of detail {n} of ORRA-{name} in {batch}, not a new design: import it as LOD {n} of that mesh. Same pivot, scale, material slots and wind data. Collision is the one of level 0.")
    return make


class LodBatch(FBatch):
    def write(s, entries, partial):
        for e in entries:
            b, _, n = next(q for q in ALL if f"ORRA-{q[1]}_LOD{q[2]}" == e["name"]); q = next(q for q in json.load(open(f"{ROOT}/{b}/manifest.json", encoding="utf-8"))["assets"] if q["name"] == e["name"][:-5]); e["lod_of"] = dict(batch=b, name=q["name"], level=n, triangles_level0=q["triangles"], geometry_sha256_level0=q["geometry_sha256"])
        super().write(entries, partial)


ALL = [(b, k, n) for b, q in SOURCES.items() for k in q.split() for n in (1, 2)]
B = LodBatch("Batch_081", "Lighter levels of detail for the plants that are placed most", __file__, grid=.5)


def main():
    for b, k, n in ALL: t, c, p = ROWS[int(k[:4])]; B.add(int(k[:4]), f"{k[5:]}_LOD{n}", t, c, level(b, k, n), role="companion", priority=p)
    return B.run()


if __name__ == "__main__": main()
