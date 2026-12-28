#!/usr/bin/env python3
"""ORRA Batch_083 - lighter levels of detail (LOD1, LOD2) for the 76 other trees of the library.

    python generator.py --skip-textures --previews             full rebuild: FBX, .blend, manifest, previews
    python generator.py --skip-textures --only 0162            one family

The meshes are made from the delivered FBX files of the source batches with tools/leaf_lod: the whole repository is needed. The textures are the ones of the source batches."""
import csv, json, os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, f"{HERE}/../tools/leaf_lod"]
import bpy, numpy as np
import orra_core as core
from orra_flora import FBuf, FBatch
import tree_base                                        # registers the barks
from kit_tint import tint_instance
from leaf_lod import load, reduce
ROOT = os.path.dirname(HERE); ROWS = {int(q["asset_id"][-4:]): (q["asset_name"], q["category"], q["priority"]) for q in csv.DictReader(open(f"{ROOT}/catalog/Orra_Bellmouth_3000_Asset_Catalog.csv", encoding="utf-8-sig"))}
for q in csv.DictReader(open(f"{ROOT}/shared/MATERIAL_TINTS.csv", encoding="utf-8")):
    if q["slot"] == "M_BM_TimberWeathered_Replaced": tint_instance(q["textures_of"], "Replaced", tuple(float(q[k]) for k in "rgb"))
def borrowed(x, batch):
    """Texture set that is painted in another batch: the files are copied from there."""
    def make(out):
        for k in ("BC", "N", "ORM"):
            q = f"{ROOT}/{batch}/textures/T_BM_{x}_{k}.png"
            if os.path.exists(q): shutil.copy(q, f"{out}/T_BM_{x}_{k}.png")
    return make
core.register_material("M_BM_BarkFig", .8, borrowed("BarkFig", "Batch_074")); core.register_material("M_BM_FoodSkins", 1., borrowed("FoodSkins", "Batch_074"))
SOURCES = {
    "Batch_007": "0172_DwarfConifer",
    "Batch_030": "0664_DunePine_GreenToGround 0665_ConeSpruce_4m 0666_EspalierFruit_FourTiers 0668_ThreeStemUmbrella 0670_UprightWillow 0672_CushionConifer 0673_TwinPaleTree 0674_LightSeeker_SlimTrunk 0680_LowGardenHedge_2m 1163_OpenGrownOak_LowFork 1166_OldFruitTree_TimberProps 1167_GiantKnuckleTree 1169_ForkedDeadGiant 1171_ThicketRing_27Stems 1172_CreepingConifer_DeadArms 1174_ProppedLightSeeker 1176_UprootedGiant 1177_StiltRoots_1m5 1178_HollowStump_Ferns",
    "Batch_052": "1661_WaveOak_PathArch 1664_CreepingPine_6m 1665_FlagSpruce_Skirt 1666_FruitTree_StoneRing 1667_StayedPollard_IronBand 1668_ShornDropTree 1669_CombedSnag_SpiralGrain 1670_StreamingWillow 1671_LaidShrub_ThreeStools 1672_KrummholzMat_4m 1673_ZigzagPaleTree 1674_OneWingTree 1676_SnappedOak_OnStump 1677_CableRoots_Windward 1678_RibbedStump_LeeFerns 1679_BowedBirch_Arch 1680_WedgeHedge_2m 2162_ButtressOak_FloodLine 2164_StiltPine_TideEdge 2165_BogSprucePair 2166_BasinFruitTree_Post 2167_CanalPollard_WallRoots 2168_SkimmingTree 2169_DrownedSnag 2170_LyingWillow_ShootRow 2171_RedRootThicket 2172_HangingConifer_WetRock 2173_KneeRootTree 2174_LevelTrunk_OverWater 2175_DroopingFruitBough 2176_TrunkBridge 2178_DrownedStump_SedgeIsland 2179_HummockBirch 2180_LivingWillowSpiling_2m 2661_SplitCoastOak_OneArm 2662_StagheadOak_CableBrace 2664_LivingStripPine 2665_BrokenTopSpruce 2666_BoltedFruitTree 2667_StoneFilledPollard 2668_LostLimbTree 2669_SnagWithLastShoot 2670_WillowShell 2671_BrokenShrub_NewShoots 2672_HalfBrownConifer 2673_WoundedPaleTree 2674_SecondCrownTree 2676_FallenTree_StillGreen 2677_WornPathRoots 2679_HangingTopBirch 2680_GappyHedge_Wattle_2m",
    "Batch_074": "0166_FigTree_OldLeaning",
    "Batch_077": "0165_Cypress_OldTwinTop 0175_PlaneBough_TopEdge",
    "Batch_079": "0175_PearBough_FromTheStem",
    "Batch_080": "1162_FarTrees_LeafySlope60m"}
#        leaves kept, triangles of the wood kept, twigs below this size go (m), bent leaves simplified to
LEVELS = {1: dict(keep=.38, solid=.35, twigs=0., fine=None, least=80, both=True), 2: dict(keep=.12, solid=.10, twigs=.5, fine=.4, least=40, both=True)}
SPECIAL = {(k, 2): dict(keep=.20, solid=.25, twigs=.1, fine=.7) for k in ("ReedWall_2m",)}                                            # (desc, level): other numbers for single pieces
SPECIAL.update({(k, n): dict(LEVELS[n], keep=(.42, .20)[n - 1], shoots=False) for k in ("LowGardenHedge_2m", "WedgeHedge_2m", "GappyHedge_Wattle_2m") for n in (1, 2)})          # clipped hedges: every leaf counts alone, so that no bare patches of the board inside show
SPECIAL.update({("StreamingWillow", n): dict(LEVELS[n], keep=(.58, .27)[n - 1]) for n in (1, 2)})          # its curtain of narrow leaves turns into coarse flecks when only a few stay
SPECIAL[("RibbedStump_LeeFerns", 2)] = dict(LEVELS[2], twigs=.15)          # its highest splinter would count as a twig
SPECIAL[("StagheadOak_CableBrace", 2)] = dict(LEVELS[2], crumbs=4)          # one stub collapses into three loose triangles that show their back
SPECIAL[("BrokenShrub_NewShoots", 2)] = dict(LEVELS[2], twigs=.25, solid=.16)          # its bare broken twigs are half of what one sees of it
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
B = LodBatch("Batch_083", "Lighter levels of detail for the other trees of the library", __file__, grid=.5)


def main():
    for b, k, n in ALL: t, c, p = ROWS[int(k[:4])]; B.add(int(k[:4]), f"{k[5:]}_LOD{n}", t, c, level(b, k, n), role="companion", priority=p)
    return B.run()


if __name__ == "__main__": main()
