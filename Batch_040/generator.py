#!/usr/bin/env python3
"""ORRA Batch_040 - Local wildlife: young animals and small specimens (V2, ORRA-0921 to 0940), full-grown animals and large specimens (V3, ORRA-1421 to 1440).

    python generator.py --previews --closeups                        # bpy as a module
    blender -b --factory-startup -P generator.py -- --previews       # or inside Blender 5.2 LTS
Options: --only 934,1434  --skip-textures  --detail 0.5  --samples 40  --threads 2  --out DIR
"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import orra_core as core
from orra_core import *
from orra_fittings import *
from beasts_fur import *
from beasts_herd import *
from scaly import *
from birds_ages import *
from small_ages import *
from shore_ages import *
from dens import *

WILD = "Local wildlife and environmental life"
JOINTS, NOW = {}, [""]
def named(fn, tag):
    """Remembers which asset is being built, so that the joint list carries asset names."""
    def call(seed, **kw): NOW[0] = tag; return fn(seed, **kw)
    return call
def auto_close(b):
    """Close-up that fills the picture whatever the size of the piece."""
    V = b.arrays()[0]; lo, hi = V.min(0), V.max(0); return dict(at=tuple((lo + hi) / 2), dist=float(np.linalg.norm(hi - lo)) * 1.35, az=-62, pitch=18)

def beast(fn, zm, lens=60, fill=.80, az=-62, hulls=None, up=.18, notes="", close=None, pivot="between the feet at ground level, looking along +X", **v):
    """Common record for an animal: collision from simple boxes, camera from the front side."""
    def build(seed, **kw):
        d = fn(seed, **kw); V = np.concatenate(d["buf"].V); JOINTS.update({NOW[0]: d["joints"]} if d.get("joints") else {}); lo, hi = V.min(0), V.max(0); h = hulls or d.get("hulls") or [box_hull(lo[0], hi[0], lo[1], hi[1], max(lo[2], 0), hi[2])]; return res(d["buf"], h, pivot=pivot, view=dict(small(zm, lens, fill, up, az=az), **v), close=close or auto_close(d["buf"]), notes=notes, joints=d.get("joints"))
    return build
B = FBatch("Batch_040", "Local wildlife: young and full-grown animals", __file__, grid=.05)
G_ = "under the body on the ground, looking along +X"
ROWS = [(921, "ShorebirdChick", "Small shorebird resting mesh", beast(shorechick_mesh, .040, lens=160, up=.07, az=-52, fill=1., close=dict(at=(.012, 0, .055), dist=.17, pitch=12, az=-46), notes="Shorebird chick two days old, standing, 8.5 cm high: spotted down, stubs of wings, short bill.")),
        (922, "MarshBird_Young", "Long-legged marsh bird static mesh", beast(marshyoung_mesh, .27, lens=70, up=.10, az=-56, fill=.95, close=dict(at=(.09, 0, .43), dist=.44, pitch=6, az=-48), notes="Young marsh bird just out of the nest, 0.52 m high: neck drawn in, brown streaks, down on the crown.")),
        (923, "Duckling", "River duck resting mesh", beast(duckling_mesh, .046, lens=150, up=.07, az=-54, fill=1., pivot="under the body, looking along +X; on water, sink the model by 1.8 cm", close=dict(at=(.025, 0, .060), dist=.21, pitch=10, az=-50), notes="Duckling sitting, 17 cm long, legs hidden under the body. Works on land and on water.")),
        (924, "Fledgling", "Forest songbird perched mesh", beast(fledgling_mesh, .035, lens=130, up=.04, az=-46, fill=1., ground=False, pivot="top of the twig between the feet, looking along +X", close=dict(at=(.006, 0, .052), dist=.17, pitch=6, az=-44), notes="Young songbird that has just left the nest, on a twig: round, speckled breast, stump of a tail, yellow corners of the bill.")),
        (925, "Moth_RoofWinged", "Moth resting wing mesh", beast(moth_small_mesh, .004, lens=620, up=.13, az=-42, fill=1., pivot="under the body on the surface it sits on, looking along +X", close=dict(at=(-.001, 0, .004), dist=.050, pitch=36, az=-34), notes="Small moth with its wings folded over the back like a roof, 2.8 cm long, lichen colours. The flat side is z = 0: put it on bark, stone or wood.")),
        (926, "Butterfly_FreshFromChrysalis", "Large twilight butterfly mesh", beast(butterfly_fresh_mesh, -.018, lens=120, up=.03, az=-40, fill=1., ground=False, pivot="point on the twig from which the chrysalis hangs", close=dict(at=(0, 0, -.030), dist=.17, pitch=4, az=-48), notes="Butterfly that has just crept out and hangs from its empty chrysalis below a twig; the wings are still small and soft.")),
        (927, "Dragonfly_FreshOnReed", "Dragonfly resting mesh", beast(dragon_young_mesh, .135, lens=110, up=.02, az=-52, fill=1., pivot="foot of the reed", close=dict(at=(.004, 0, .130), dist=.20, pitch=8, az=-56), notes="Young dragonfly, still pale, wings shut over its back, on a green reed 0.26 m high. Below it hangs the empty skin of the larva.")),
        (928, "CoastalCrab_Young", "Coastal crab model", beast(crab_young_mesh, .010, lens=430, up=.10, az=-34, fill=1., pivot=G_ + " (it walks along Y)", close=dict(at=(.006, 0, .010), dist=.095, pitch=28, az=-26), notes="Young crab pressed to the ground, 6 cm over the legs: claws folded before the mouth, pale mottled shell.")),
        (929, "RiverFish_Young", "Freshwater fish neutral model", beast(fish_young_mesh, .0, lens=170, up=.03, az=-66, fill=1., ground=False, pivot="centre of the body, looking along +X", close=dict(at=(.018, 0, 0), dist=.17, pitch=8, az=-58), notes="Young river fish in a swimming bend, 13 cm long: slender, large eyes, dark marks along the side.")),
        (930, "FrySchool", "School of small fish visual mesh", beast(fry_school, .0, lens=85, up=.14, az=-66, fill=.80, ground=False, pivot="centre of the school, swimming along +X", close=dict(at=(.05, 0, 0), dist=.24, pitch=10, az=-62), notes="Tight cloud of 64 fry, each about 3.5 cm long, in 0.45 x 0.27 x 0.17 m. UV2 holds the swing of the tail (x) and a phase per fish (y) for a swimming movement in the material.")),
        (931, "SnailShells_Tiny", "Small snail shell cluster", beast(snails_small_mesh, .006, lens=360, up=.13, az=-58, fill=1., pivot="centre of the group on the ground", close=dict(at=(0, 0, .006), dist=.085, pitch=38, az=-58), notes="Seventeen shells between 4 and 12 mm, washed together round a flat pebble; two lie on top of it.")),
        (932, "Lizard_Hatchling", "Lizard resting mesh", beast(lizard_young_mesh, .010, lens=85, up=.09, az=-40, fill=.62, close=dict(at=(.030, 0, .012), dist=.105, pitch=26, az=-36), notes="Hatchling with dark bands and its tail curled round, 0.13 m across.")),
        (933, "Leveret", "Hare neutral pose mesh", beast(leveret_mesh, .05, lens=85, up=.10, az=-52, fill=.80, close=dict(at=(.05, 0, .06), dist=.26, pitch=14, az=-48), notes="Young hare pressed into the grass with its ears on its back, 0.24 m long.")),
        (934, "FoxCub_Sitting", "Small fox neutral pose mesh", beast(fox_cub_mesh, .17, lens=70, up=.12, az=-46, fill=.92, close=dict(at=(.08, 0, .27), dist=.42, pitch=8, az=-36), notes="Fox cub sitting with its tail round its feet, 0.36 m high.")),
        (935, "GoatKid", "Grazing goat analogue neutral mesh", beast(goat_kid_mesh, .30, lens=60, up=.22, az=-52, fill=.92, close=dict(at=(.24, 0, .50), dist=.52, pitch=6, az=-40), notes="Kid a few weeks old, standing with one foreleg back, 0.42 m at the shoulder.")),
        (936, "PackAnimal_Foal", "Pack animal neutral base mesh", beast(pack_foal_mesh, .58, fill=.95, up=.25, az=-58, close=dict(at=(.45, -.02, .96), dist=1.0, pitch=5, az=-62), notes="Foal of the pack animal, 0.85 m at the shoulder: leggy, woolly, without horns.")),
        (937, "Anemones_Young", "Tidepool anemone analogue", beast(anemones_small_mesh, .035, lens=270, up=.10, az=-58, fill=1., pivot="centre of the stone at ground level", close=dict(at=(0, 0, .046), dist=.15, pitch=36, az=-58), notes="Thirteen young anemones on a tide stone 12 cm long, some of them shut.")),
        (938, "Clams_Small", "Clam shell pair", beast(clams_small_mesh, .010, lens=300, up=.13, az=-52, fill=1., pivot="centre of the group on the ground", close=dict(at=(0, 0, .010), dist=.135, pitch=40, az=-50), notes="Five small clams between 2.5 and 4 cm that still hang together, shut or gaping, and two loose halves.")),
        (939, "NestInFork_Hatchlings", "Bird nest prop", beast(nest_small_mesh, .015, lens=130, up=.16, az=-58, fill=.90, ground=False, pivot="centre of the bottom of the nest", close=dict(at=(0, 0, .040), dist=.22, pitch=38, az=-58), notes="Cup nest 9 cm wide in the fork of a leafy branch, with four hatchlings that beg for food.")),
        (940, "Burrow_UnderStone", "Burrow entrance ground prop", beast(burrow_small_mesh, .08, lens=60, up=.30, az=-74, fill=.90, pivot="centre of the mound at ground level; the hole faces -Y (Unreal: +Y)", hulls=[box_hull(-.25, .25, -.09, .28, -.02, .14), box_hull(-.14, .14, -.30, -.09, -.02, .035)], close=dict(at=(.0, -.10, .08), dist=.42, pitch=16, az=-82), notes="Little hole under a flat stone in a low hump of turf, 0.6 x 0.6 m, 0.16 m high without the grass. The hole lies above the ground, so the landscape needs no hole.")),
        (1421, "Shorebird_Asleep", "Small shorebird resting mesh", beast(shoreroost_mesh, .11, lens=110, up=.07, az=-60, fill=1., close=dict(at=(.0, 0, .165), dist=.30, pitch=14, az=-58), notes="Large shorebird asleep on one leg, bill laid into the feathers of the back, 0.22 m high.")),
        (1422, "MarshBird_Stalking", "Long-legged marsh bird static mesh", beast(marshold_mesh, .56, lens=60, up=.14, az=-58, fill=1.02, close=dict(at=(.44, 0, .98), dist=.75, pitch=5, az=-52), notes="Large old marsh bird stalking, 1.08 m high: neck stretched forward, one foot lifted.")),
        (1423, "Drake_Standing", "River duck resting mesh", beast(drake_mesh, .20, lens=70, up=.12, az=-56, fill=1., close=dict(at=(.13, 0, .34), dist=.52, pitch=8, az=-48), notes="Large drake standing ashore on webbed feet with its neck up, 0.44 m high, curled feathers on the tail.")),
        (1424, "Songbird_Singing", "Forest songbird perched mesh", beast(singer_mesh, .045, lens=100, up=.04, az=-46, fill=1., ground=False, pivot="top of the branch between the feet, looking along +X", close=dict(at=(.006, 0, .070), dist=.21, pitch=4, az=-44), notes="Full-grown songbird singing on a stout branch: head up, bill open, tail spread.")),
        (1425, "Moth_EyeSpots", "Moth resting wing mesh", beast(moth_large_mesh, .012, lens=200, up=.17, az=-36, fill=1., pivot="under the body on the surface it sits on, looking along +X", close=dict(at=(-.004, 0, .012), dist=.19, pitch=52, az=-28), notes="Large moth, span 18 cm, with spread wings, an eye spot on every wing and broad comb feelers. The flat side is z = 0.")),
        (1426, "TwilightButterfly_Basking", "Large twilight butterfly mesh", beast(butterfly_large_mesh, .030, lens=170, up=.18, az=-38, fill=1., pivot="under the feet, looking along +X", close=dict(at=(.004, 0, .034), dist=.24, pitch=48, az=-32), notes="Large old butterfly basking with wings almost flat, span 21 cm; the scales are rubbed off in places.")),
        (1427, "Dragonfly_OnStickTip", "Dragonfly resting mesh", beast(dragon_large_mesh, -.030, lens=100, up=.07, az=-46, fill=1., ground=False, pivot="centre of the body, 8 mm above the tip of the stick", close=dict(at=(0, 0, .006), dist=.19, pitch=30, az=-40), notes="Large dragonfly with a broad grey-blue abdomen on the tip of a dead stick, wings drawn forward and down, span 13 cm.")),
        (1428, "CoastalCrab_ClawsUp", "Coastal crab model", beast(crab_old_mesh, .13, lens=85, up=.12, az=-34, fill=1., pivot=G_ + " (it walks along Y)", close=dict(at=(.08, 0, .13), dist=.50, pitch=16, az=-28), notes="Large old crab, shell 19 cm wide, that stands up and lifts its claws; weed and barnacles on the shell.")),
        (1429, "RiverFish_Old", "Freshwater fish neutral model", beast(fish_old_mesh, .0, lens=70, up=.10, az=-64, fill=1., ground=False, pivot="centre of the body, looking along +X", close=dict(at=(.18, 0, 0), dist=.48, pitch=8, az=-56), notes="Large old river fish turning in the current, 0.67 m long: deep body, hooked jaw, torn fins.")),
        (1430, "Shoal_TurningFish", "School of small fish visual mesh", beast(shoal, .10, lens=50, up=1.0, az=-70, fill=.85, ground=False, pivot="middle of the shoal; the leading fish swim along +X", close=dict(at=(.30, -.20, 0), dist=.95, pitch=14, az=-66), notes="Shoal of 46 fish of about 18 cm that swings round in a bow, 1.5 x 1.7 x 0.75 m. UV2 holds the swing of the tail (x) and a phase per fish (y).")),
        (1431, "SnailShells_Large", "Small snail shell cluster", beast(snails_large_mesh, .030, lens=130, up=.16, az=-58, fill=1., pivot="centre of the largest shell on the ground", close=dict(at=(.040, -.01, .030), dist=.27, pitch=34, az=-58), notes="Three old shells as large as a fist, a tall spire, a flat coil and one on its back with the mouth up, with barnacles, and two small ones between them.")),
        (1432, "Lizard_Basking", "Lizard resting mesh", beast(lizard_old_mesh, .045, lens=85, up=.20, az=-60, fill=.70, close=dict(at=(.12, 0, .080), dist=.36, pitch=14, az=-62), notes="Large old lizard with raised chest and a low crest, 0.65 m with the tail.")),
        (1433, "Hare_Standing", "Hare neutral pose mesh", beast(hare_big_mesh, .38, fill=1.0, az=-50, close=dict(at=(.08, 0, .52), dist=.72, pitch=6, az=-44), notes="Large hare standing on its hind legs, 0.76 m to the ear tips.")),
        (1434, "Fox_Resting", "Small fox neutral pose mesh", beast(fox_old_mesh, .20, fill=.98, az=-48, up=.28, close=dict(at=(.28, 0, .28), dist=.62, pitch=10, az=-34), notes="Large old fox in its winter coat, lying on its elbows, 0.9 m from paw to tail.")),
        (1435, "Goat_Billy", "Grazing goat analogue neutral mesh", beast(goat_billy_mesh, .75, fill=.95, up=.35, az=-52, close=dict(at=(.55, 0, 1.15), dist=1.25, pitch=5, az=-36), notes="Old billy with long horns, neck mane and beard, head up, 0.92 m at the shoulder.")),
        (1436, "PackAnimal_Large", "Pack animal neutral base mesh", beast(pack_ox_mesh, .80, fill=1.0, up=.55, az=-56, close=dict(at=(1.05, 0, 1.15), dist=2.0, pitch=8, az=-40), notes="Large old pack animal at rest, 1.5 m at the shoulder: head low, one hind leg eased, wide horns.")),
        (1437, "Anemone_Large", "Tidepool anemone analogue", beast(anemone_large_mesh, .10, lens=85, up=.14, az=-58, fill=1., pivot="centre of the boulder at ground level", close=dict(at=(.01, 0, .160), dist=.34, pitch=32, az=-58), notes="Old anemone with four rows of thick feelers, 22 cm across, on a boulder; one shut and two young ones at its foot.")),
        (1438, "Clam_LargeOld", "Clam shell pair", beast(clam_large_mesh, .040, lens=95, up=.15, az=-52, fill=1., pivot="centre of the group on the ground", close=dict(at=(.03, 0, .045), dist=.32, pitch=34, az=-48), notes="Thick old clam with seven broad ribs, 24 cm wide: one half lies on its back, the other leans on it. Barnacles on the outside.")),
        (1439, "StickNest_Large", "Bird nest prop", beast(nest_large_mesh, .12, lens=60, up=.55, az=-60, fill=.92, pivot="centre of the bottom", hulls=[box_hull(-.36, .36, -.36, .36, 0, .19)], close=dict(at=(0, 0, .13), dist=.62, pitch=42, az=-60), notes="Stick nest of a large marsh bird, 1.0 m wide and 0.2 m high, lined with reed and grass, with three large eggs. For a flat roof, a post, a stump or an islet.")),
        (1440, "Burrow_TwoEntrances", "Burrow entrance ground prop", beast(burrow_large_mesh, .42, lens=42, up=1.0, az=-76, fill=.86, pivot="centre of the bank at ground level; the holes face -Y (Unreal: +Y)", hulls=[box_hull(-1.35, 1.35, -.05, 1.05, -.05, .62), box_hull(-.90, -.02, -.80, -.05, -.05, .11), box_hull(.52, 1.12, -.55, -.05, -.05, .07)], close=dict(at=(-.40, -.35, .32), dist=1.7, pitch=12, az=-80), notes="Overgrown bank 3.2 m wide and 0.8 m high with a large and a smaller entrance, thrown-out earth, bare roots and a rotten stump. Both holes lie above the ground, so the landscape needs no hole."))]
class Refit:
    """Lets the saddle maker measure another animal: same proportions, k times the size."""
    def __init__(s, body, k): s.body, s.k, s.sc = body, k, s
    def at(s, P): return s.body.sc.at(A(P) * s.k) / s.k
def saddle_large(seed, k=1.14):
    """The pack saddle cut again on the body of the large animal."""
    import orra_animals as oa
    keep = oa.packbeast; oa.packbeast = lambda: Refit(pack_ox(), k)
    try: d = oa.pack_saddle(seed)
    finally: oa.packbeast = keep
    return res(d["buf"].xform(np.eye(3) * k), [[tuple(A(p) * k) for p in h] for h in d["hulls"]], pivot="same pivot as ORRA-1436_PackAnimal_Large: put both at the same place", view=dict(small(1.25, 60, 1.0, .40, az=-62)), notes="Pack saddle for the large pack animal. Same make as ORRA-0436_PackAnimal_Saddle, measured again on this animal, because the saddle of the smaller one does not fit.")
def main():
    for n, d, nm, f in ROWS: B.add(n, d, nm, WILD, f, priority="P3_Lore_Wildlife", lod="see README: Nanite for the still mesh, own LODs when rigged")
    comp = dict(role="companion", priority="P3_Lore_Wildlife"); perched = "point between the feet; put it on the top of a branch "
    B.add(924, "Fledgling_NoTwig", "Forest songbird perched mesh", WILD, beast(fledgling_mesh, .045, lens=150, up=.04, az=-46, fill=1., ground=False, pivot=perched + "1 cm thick", notes="The same fledgling without the twig."), perch=False, **comp); B.add(1424, "Songbird_Singing_NoBranch", "Forest songbird perched mesh", WILD, beast(singer_mesh, .055, lens=130, up=.04, az=-46, fill=1., ground=False, pivot=perched + "1.7 cm thick", notes="The same singing bird without the branch, for railings, ridges and your own branches."), perch=False, **comp)
    B.add(926, "Butterfly_Fresh_NoTwig", "Large twilight butterfly mesh", WILD, beast(butterfly_fresh_mesh, -.030, lens=170, up=.03, az=-40, fill=1., ground=False, pivot="point from which the chrysalis hangs", notes="Butterfly and chrysalis without the twig, for your own stems and window sills."), twig_=False, **comp); B.add(1427, "Dragonfly_Large_NoStick", "Dragonfly resting mesh", WILD, beast(dragon_large_mesh, .008, lens=220, up=.07, az=-46, fill=1., ground=False, pivot="centre of the body, 8 mm above the surface it sits on", notes="The same dragonfly without the stick."), post=False, **comp)
    B.add(930, "Fry_Single", "School of small fish visual mesh", WILD, beast(lambda seed: dict(buf=one("fry", seed)), .0, lens=800, up=.01, az=-66, fill=1., ground=False, pivot="centre of the body, looking along +X", notes="One fry, straight, 3.5 cm. For your own schools with instancing or Niagara."), **comp); B.add(1430, "ShoalFish_Single", "School of small fish visual mesh", WILD, beast(lambda seed: dict(buf=one("shoal", seed)), .0, lens=130, up=.03, az=-66, fill=1., ground=False, pivot="centre of the body, looking along +X", notes="One fish of the shoal, straight, 17 cm. For your own shoals with instancing or Niagara."), **comp)
    B.add(1438, "Clam_LargeHalf", "Clam shell pair", WILD, beast(clam_large_mesh, .030, lens=100, up=.13, az=-52, fill=1., pivot="centre on the ground", notes="Single half of the large clam with the outside up."), pair=False, **comp)
    B.add(939, "NestInFork_Empty", "Bird nest prop", WILD, beast(nest_small_mesh, .015, lens=130, up=.16, az=-58, fill=.90, ground=False, pivot="centre of the bottom of the nest", notes="The same nest without young."), chicks=0, **comp); B.add(1439, "StickNest_Large_Empty", "Bird nest prop", WILD, beast(nest_large_mesh, .12, lens=60, up=.55, az=-60, fill=.92, pivot="centre of the bottom", hulls=[box_hull(-.36, .36, -.36, .36, 0, .19)], notes="The same stick nest without eggs."), eggs=0, **comp); B.add(1436, "PackAnimal_Large_Saddle", "Pack animal neutral base mesh", WILD, saddle_large, **comp)
    JOINTS.clear()
    for it in B.items: it["fn"] = named(it["fn"], f"ORRA-{it['num']:04d}_{it['desc']}")
    r = B.run()
    if JOINTS and not B.a.only: json.dump(dict(note="Suggested joint positions in metres, axes as in the FBX file (X forward, Z up); left side only, mirror them in Y where the pose is symmetric. The meshes are not skinned.", assets=dict(sorted(JOINTS.items()))), open(os.path.join(B.out, "rig_joints.json"), "w"), indent=1)
    return r
if __name__ == "__main__": main()
