#!/usr/bin/env python3
"""ORRA Batch_017 - Local wildlife (ORRA-0421 to 0440) and lore ruins (ORRA-0441 to 0460), variant V1.

    python generator.py --previews --closeups                        # bpy as a module
    blender -b --factory-startup -P generator.py -- --previews       # or inside Blender 5.2 LTS
Options: --only 421,434  --skip-textures  --detail 0.5  --samples 40  --threads 2  --out DIR
"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import orra_core as core
from orra_core import *
from orra_flora import *
from orra_props import *
from orra_plants import *
from orra_plants import path
from orra_fittings import *
from orra_creatures import *
from orra_animals import *
from orra_birds import *
from orra_small import *
from orra_ruins import *
from orra_remains import *

WILD = "Local wildlife and environmental life"
JOINTS, NOW = {}, [""]
def named(fn, tag):
    """Remembers which asset is being built, so that the joint list carries asset names."""
    def call(seed, **kw): NOW[0] = tag; return fn(seed, **kw)
    return call
def beast(fn, zm, lens=60, fill=.80, az=-62, hulls=None, up=.18, notes="", close=None, pivot="between the feet at ground level, looking along +X", **v):
    """Common record for an animal: collision from simple boxes, camera from the front side."""
    def build(seed, **kw):
        d = fn(seed, **kw); V = np.concatenate(d["buf"].V); JOINTS.update({NOW[0]: d["joints"]} if d.get("joints") else {}); lo, hi = V.min(0), V.max(0); h = hulls or [box_hull(lo[0], hi[0], lo[1], hi[1], max(lo[2], 0), hi[2])]; return res(d["buf"], h, pivot=pivot, view=dict(small(zm, lens, fill, up, az=az), **v), close=close, notes=notes, joints=d.get("joints"))
    return build
def saddle(seed): d = pack_saddle(seed); return res(d["buf"], d["hulls"], pivot="same pivot as ORRA-0436_PackAnimal: put both at the same place", view=dict(small(1.10, 60, 1.0, .35, az=-62)), notes="Pack saddle for the pack animal: blanket, pad, two cross trees with side boards, girths, breast strap and breeching. Shaped on the animal's own surface, so it fits without adjusting.")
import orra_core, orra_dock, dock_list
orra_dock.named(orra_core, dock_list.PARTS)          # parts that hung in the air (named one by one in dock_list.py)
B = FBatch("Batch_017", "Local wildlife and lore ruins", __file__, grid=.05)
ROWS = [(421, "Shorebird", "Small shorebird resting mesh", beast(shorebird_mesh, .05, lens=85, up=.10, az=-58, fill=.9, pivot="under the body on the ground, looking along +X", notes="Small shorebird sitting on the ground, 0.26 m from bill to tail. The legs are folded under the feathers and not modelled.", close=dict(at=(.05, 0, .075), dist=.26, pitch=10, az=-50))),
        (422, "MarshBird", "Long-legged marsh bird static mesh", beast(marshbird_mesh, .50, fill=.99, notes="Tall marsh bird standing, 0.88 m high.", close=dict(at=(.17, 0, .80), dist=.62, pitch=5, az=-52))),
        (423, "RiverDuck", "River duck resting mesh", beast(riverduck_mesh, .13, lens=70, up=.16, az=-58, fill=.9, pivot="under the body, looking along +X; on water, sink the model by 6 cm", notes="River duck resting with folded wings, 0.50 m long. The legs are hidden under the body and not modelled, so the same mesh works on land and on water.", close=dict(at=(.10, 0, .18), dist=.55, pitch=8, az=-52))),
        (424, "Songbird", "Forest songbird perched mesh", beast(songbird_mesh, .03, lens=85, up=.04, az=-50, fill=.9, ground=False, pivot="top of the twig between the feet, looking along +X", notes="Small forest bird on a pale twig with a few leaves, 0.14 m from bill to tail.", close=dict(at=(.012, 0, .055), dist=.17, pitch=6, az=-48))),
        (425, "Moth", "Moth resting wing mesh", beast(moth_mesh, .006, lens=85, up=.16, az=-40, fill=.40, pivot="under the body on the surface it sits on, looking along +X", notes="Moth resting with open wings, span 8.5 cm. Put it on a wall or a trunk: the flat side is z = 0.", close=dict(at=(.004, 0, .006), dist=.12, pitch=48, az=-30))),
        (426, "TwilightButterfly", "Large twilight butterfly mesh", beast(butterfly_mesh, .030, lens=85, up=.12, az=-40, fill=.50, pivot="under the feet, looking along +X", notes="Large butterfly with wings raised by 38 degrees, span 13 cm.", close=dict(at=(.002, 0, .030), dist=.21, pitch=40, az=-34))),
        (427, "Dragonfly", "Dragonfly resting mesh", beast(dragonfly_mesh, .004, lens=85, up=.09, az=-44, fill=.44, ground=False, pivot="centre of the body, 5 mm above the reed", notes="Dragonfly with open wings on a dry reed, body 7.5 cm, span 9.5 cm. The skin of the wings is partly transparent (alpha).", close=dict(at=(-.004, 0, .006), dist=.15, pitch=34, az=-36))),
        (428, "CoastalCrab", "Coastal crab model", beast(crab_mesh, .035, lens=85, up=.12, az=-36, fill=.62, pivot="under the body on the ground, looking along +X (it walks along Y)", notes="Shore crab, shell 11 cm wide, 22 cm over the legs, one claw larger than the other.", close=dict(at=(.035, 0, .035), dist=.27, pitch=24, az=-24))),
        (429, "RiverFish", "Freshwater fish neutral model", beast(riverfish_mesh, .0, lens=85, up=.05, az=-68, fill=.80, ground=False, pivot="centre of the body, looking along +X", notes="River fish, straight neutral pose, 0.37 m long, with all fins modelled.", close=dict(at=(.10, 0, .0), dist=.32, pitch=8, az=-60))),
        (430, "SmallFishSchool", "School of small fish visual mesh", beast(school, .0, lens=60, up=.22, az=-66, fill=.55, ground=False, pivot="centre of the school, swimming along +X", notes="School of 26 small fish in 1.2 x 0.7 x 0.45 m, each with its own size, direction and bend. UV2 holds the swing of the tail (x) and a phase per fish (y) for a swimming movement in the material.", close=dict(at=(.12, 0, .0), dist=.45, pitch=12, az=-62))),
        (431, "SnailShells", "Small snail shell cluster", beast(snails_mesh, .015, lens=85, up=.10, az=-60, fill=.52, pivot="centre of the group on the ground", notes="Seven empty snail shells of different size and shape within 12 cm.", close=dict(at=(0, 0, .015), dist=.14, pitch=34, az=-62))),
        (432, "Lizard", "Lizard resting mesh", beast(lizard_mesh, .02, lens=85, up=.16, az=-58, fill=.62, notes="Lizard lying flat, 0.38 m with the tail.", close=dict(at=(.085, 0, .025), dist=.22, pitch=16, az=-50))),
        (433, "Hare", "Hare neutral pose mesh", beast(hare_mesh, .24, fill=1.0, notes="Hare sitting upright, 0.49 m to the ear tips.", close=dict(at=(.15, -.01, .33), dist=.50, pitch=6, az=-52))),
        (434, "SmallFox", "Small fox neutral pose mesh", beast(fox_mesh, .26, fill=.88, notes="Small fox, standing, 1.0 m with the tail, 0.36 m at the shoulder.", close=dict(at=(.28, -.02, .45), dist=.55, pitch=6, az=-52))),
        (435, "GrazingGoat", "Grazing goat analogue neutral mesh", beast(goat_mesh, .42, fill=.88, notes="Goat-like grazing animal with the head at the ground, 0.75 m at the shoulder.", close=dict(at=(.58, -.03, .26), dist=.95, pitch=10, az=-48))),
        (436, "PackAnimal", "Pack animal neutral base mesh", beast(packbeast_mesh, .78, fill=1.02, notes="Sturdy pack animal without gear, 1.32 m at the shoulder.", close=dict(at=(.90, -.05, 1.33), dist=1.6, pitch=4, az=-50))),
        (437, "TidepoolAnemone", "Tidepool anemone analogue", beast(anemone_mesh, .035, lens=85, up=.13, az=-60, fill=.62, pivot="centre of the largest foot, 4 mm below the rock surface", notes="Three open anemones and a closed one, 6 to 12 cm wide with their feelers.", close=dict(at=(.01, -.005, .055), dist=.22, pitch=38, az=-62))),
        (438, "ClamPair", "Clam shell pair", beast(clam_mesh, .025, lens=85, up=.09, az=-40, fill=.58, pivot="centre of the lower half on the ground", notes="Open clam, 10 cm wide: one half on its back, the other upright on the hinge.", close=dict(at=(0, 0, .022), dist=.19, pitch=32, az=-24))),
        (439, "BirdNest", "Bird nest prop", beast(nest_mesh, .05, lens=80, up=.17, az=-60, fill=.85, pivot="centre of the bottom", notes="Woven nest, 25 cm wide and 8 cm high, with three speckled eggs.", close=dict(at=(0, 0, .05), dist=.27, pitch=46, az=-62))),
        (440, "BurrowEntrance", "Burrow entrance ground prop", beast(burrow_mesh, .20, lens=45, up=.75, az=-78, fill=.80, pivot="centre of the mound at ground level; the hole faces -Y (Unreal: +Y)", notes="Turf mound with the entrance of a burrow, 1.7 x 1.2 m, 0.4 m high. The hole is modelled 0.5 m deep and lies above the ground, so the landscape needs no hole.", close=dict(at=(.02, -.34, .20), dist=1.0, pitch=14, az=-84), hulls=[box_hull(-.52, .58, -.22, .70, -.03, .36), box_hull(-.34, .34, -.80, -.22, -.03, .07)]))]
LORE = "Lore, ruins and old infrastructure"; RV = dict(az=-118, eye=1.65, fill=.80)
def ruin(fn, pivot="centre at ground level", notes="", close=None, **v):
    def build(seed, **kw): d = fn(seed, **kw); return res(d["buf"], d["hulls"], pivot=pivot, view=dict(RV, **v), close=close, notes=notes)
    return build
WALLP = "centre of the back on the wall plane y = 0; the front faces -Y (Unreal: +Y)"
RUINS = [(441, "ReliefPlaque", "Brotherhood relief stone plaque with abstract original symbol", ruin(plaque, WALLP, "Wall plaque 1.12 x 0.82 m with an abstract sign: two open rings that hold each other above a level line. The sign was drawn for this file; it is a proposal, not canon.", dict(at=(0, -.08, .02), dist=1.35, pitch=8, az=-112), **small(0, 55, 1.15, .12, az=-108, ground=False))),
         (442, "SkyMosaic", "Ancient astronomical wall mosaic", ruin(mosaic, "bottom centre of the picture on the wall plane y = 0; the front faces -Y (Unreal: +Y)", "Wall mosaic 2.72 x 1.92 m with frame: four wanderers on their circles, a meridian line and the low sun over the sea. Parts are lost.", dict(at=(-.30, -.05, .85), dist=1.5, pitch=4, az=-100), **small(.80, 45, .82, .30, az=-104, ground=False))),
         (443, "MeridianPillar", "Broken meridian marker pillar", ruin(pillar, "centre of the steps at ground level", "Square pillar on two steps, broken 1.7 m above the ground, its upper part lying beside it. About 3.4 x 2.2 m.", dict(at=(0, 0, 1.45), dist=1.7, pitch=14, az=-118), az=-108)),
         (449, "InstrumentCasing", "Weathered historic observation instrument casing", ruin(instrument, "centre of the foot at ground level", "Empty housing of an old sky instrument on an iron fork, 1.9 m high. Lenses and works are gone.", dict(at=(.12, -.10, 1.32), dist=1.6, pitch=12, az=-66), az=-70)),
         (451, "FallenStatue", "Fallen original memorial statue fragment", ruin(statue, "centre on the ground; the piece is sunk 5 cm into the earth", "Upper part of a cloaked stone figure lying on its back, about 1.3 m long. It shows nobody in particular.", dict(at=(.30, -.10, .32), dist=1.6, pitch=26, az=-70), az=-78, eye=1.3)),
         (452, "SurveyMarker", "Weathered scientific survey marker", ruin(survey, "centre at ground level", "Granite post 0.8 m high with a bronze measuring plate on top.", dict(at=(0, 0, .72), dist=.75, pitch=34, az=-112), **small(.40, 55, .85, .55, az=-112))),
         (455, "SealedArchiveDoor", "Sealed archive door scenery", ruin(sealed_door, WALLP + ", at ground level", "Closed bronze double door in a stone frame, 2.84 x 2.9 m, barred and sealed. Scenery only: it does not open.", dict(at=(0, -.2, 1.30), dist=2.0, pitch=4, az=-104), az=-106)),
         (456, "GlyphPanel", "Ancient stone inscription panel with original fictional glyphs", ruin(glyphpanel, "centre of the back at ground level; the front faces -Y (Unreal: +Y)", "Upright slab 1.6 m high with thirty invented characters. They have no sound, no meaning and no key.", dict(at=(0, -.16, .95), dist=1.15, pitch=6, az=-108), az=-112)),
         (457, "RelicFragments", "Broken ceramic relic fragments", ruin(relics, "centre of the standing foot at ground level", "Foot of a painted jar with eleven sherds, a rim piece and a handle, 1.1 m across.", dict(at=(.12, -.08, .06), dist=.85, pitch=38, az=-76), **small(.10, 55, .85, .75, az=-74))),
         (458, "MemorialStair", "Weathered carved memorial stair", ruin(memstair, "top edge of the stair, centre, at the lower ground level; you climb towards +Y (Unreal: -Y)", "Six worn steps, 2.6 m wide, 0.96 m high, between cheek walls with a carved band.", dict(at=(1.2, -1.4, .75), dist=2.1, pitch=16, az=-128), az=-122))]
REMAINS = [(444, "ObservationShelter", "Old meridian observation shelter", ruin(shelter, "centre of the round floor; the door faces -Y (Unreal: +Y), the slit looks along +X at the sun", "Round stone hut, 4 m wide, 3.7 m high, with a bench and a sighting pedestal. A quarter of the corbelled roof has fallen in. You can walk in.", dict(at=(0, 0, 1.6), dist=5.0, pitch=34, az=-62), az=-60, eye=2.2)),
           (448, "SolarCollector", "Abandoned solar collector frame", ruin(solar, "centre of the stand at ground level; the collectors face -Y (Unreal: +Y)", "Iron stand with three water collectors, 3.6 x 4 m with the panel that has slipped off.", dict(at=(-.6, -.1, 1.1), dist=2.4, pitch=16, az=-112), az=-118, eye=2.0)),
           (450, "UndergroundEntrance", "Old underground entrance facade", ruin(underground, "middle of the portal at ground level on the front plane of the bank; the front faces -Y (Unreal: +Y)", "Stone front 6 m wide, 3.6 m high. The passage behind it is 1.8 x 2.35 m and ends after 3 m under a fall of stones. Put it into a bank or a cliff: the back is raw.", dict(at=(0, .3, 1.3), dist=3.4, pitch=2, az=-98), az=-106)),
           (453, "ObservatoryDome", "Abandoned observatory dome shell", ruin(observatory, "centre of the round floor; the door faces -Y (Unreal: +Y), the slit looks along +X at the sun", "Stone drum 5.7 m wide with the iron ribs of a copper dome, 5.5 m high. Many sheets are gone. You can walk in.", dict(at=(.2, -.4, 3.4), dist=5.6, pitch=20, az=-48), az=-56, eye=2.6)),
           (454, "SignalTower", "Old railway signal tower exterior", ruin(signaltower, "centre of the stone base at ground level; the front faces -Y (Unreal: +Y)", "Signal box on a stone base, 7.6 m high with its signal post. Stair, gallery and the room with the levers can be walked; the base is closed.", dict(at=(.2, -1.4, 4.0), dist=4.6, pitch=10, az=-62), az=-52, eye=3.0)),
           (459, "ResearchAnnex", "Abandoned research annex exterior", ruin(annex, "centre of the plan at ground level; the front faces -Y (Unreal: +Y)", "Boarded-up measuring house, 8.4 x 4.6 m, 3.3 m high. Outside only: there is no room inside.", dict(at=(-1.2, -2.3, 1.7), dist=4.4, pitch=6, az=-108), az=-116, eye=3.6)),
           (445, "HouseShell", "Abandoned stone house shell", ruin(houseshell, "centre of the plan at floor level; the door faces -Y (Unreal: +Y)", "Roofless house, 7.0 x 5.2 m outside. The gable with the hearth stands 4.7 m high, the other end has come down. You can walk in through the door.", dict(at=(-1.2, -1.0, 1.3), dist=4.2, pitch=16, az=-62), az=-52, eye=3.4)),
           (446, "RubbleKit_Heap", "Collapsed masonry wall rubble kit", ruin(rubble, "centre on the ground", "Heap of fallen masonry, 2.9 x 2.1 m, 0.8 m high.", dict(at=(0, 0, .40), dist=2.4, pitch=26, az=-112), az=-112)),
           (447, "BrokenArch", "Broken arch ruin segment", ruin(brokenarch, "middle of the opening at ground level; you walk through along Y", "Gate with a clear width of 3.2 m. The arch stops a little past the crown, the right pier is a stump. 5.1 m wide, 4.7 m high.", dict(at=(-1.0, -.40, 3.3), dist=3.4, pitch=-8, az=-70), az=-108)),
           (460, "BuriedFoundation", "Buried foundation exposed in earth", ruin(foundation, "centre at the level of the old floor; the bank rises towards +Y (Unreal: -Y). Its rim lies 5 cm below z = 0", "Two footings, a floor and a doorstep that the rain has washed out of a low bank. 6.8 x 5.2 m, up to 1 m high. The earth is part of the mesh; blend its rim into the landscape.", dict(at=(-.3, -.1, .3), dist=3.4, pitch=28, az=-112), az=-112, eye=3.0))]
def main():
    for n, d, nm, f in ROWS: B.add(n, d, nm, WILD, f, priority="P3_Lore_Wildlife", lod="see README: Nanite for the still mesh, own LODs when rigged")
    for n, d, nm, f in RUINS + REMAINS: B.add(n, d, nm, LORE, f, priority="P3_Lore_Wildlife")
    comp = dict(role="companion", priority="P3_Lore_Wildlife"); B.add(436, "PackAnimal_Saddle", "Pack animal neutral base mesh", WILD, saddle, **comp); B.add(424, "Songbird_NoTwig", "Forest songbird perched mesh", WILD, beast(songbird_mesh, .03, lens=85, up=.04, az=-50, fill=.9, ground=False, pivot="point between the feet; put it on the top of a branch 1 cm thick", notes="The same bird without the twig, for your own branches and railings."), perch=False, **comp)
    B.add(426, "TwilightButterfly_Closed", "Large twilight butterfly mesh", WILD, beast(butterfly_mesh, .045, lens=85, up=.05, az=-60, fill=.80, pivot="under the feet, looking along +X", notes="The same butterfly with its wings folded together over the back."), up=88., **comp); B.add(427, "Dragonfly_NoReed", "Dragonfly resting mesh", WILD, beast(dragonfly_mesh, .004, lens=85, up=.09, az=-44, fill=.62, ground=False, pivot="centre of the body, 5 mm above the surface it sits on", notes="Without the reed."), reed=False, **comp)
    B.add(430, "SmallFish_Single", "School of small fish visual mesh", WILD, beast(lambda seed: dict(buf=onefish(seed)), .0, lens=85, up=.02, az=-68, fill=.45, ground=False, pivot="centre of the body, looking along +X", notes="One fish of the school, straight, 8 cm. For your own schools with instancing or Niagara."), **comp); B.add(438, "ClamHalf", "Clam shell pair", WILD, beast(clam_mesh, .012, lens=85, up=.07, az=-40, fill=.50, pivot="centre on the ground", notes="Single half with the outside up."), pair=False, **comp); B.add(439, "BirdNest_Empty", "Bird nest prop", WILD, beast(nest_mesh, .05, lens=80, up=.17, az=-60, fill=.85, pivot="centre of the bottom", notes="Nest without eggs."), eggs=0, **comp)
    B.add(441, "ReliefPlaque_Blank", "Brotherhood relief stone plaque with abstract original symbol", LORE, ruin(plaque, WALLP, "The plaque without a sign, for an emblem of your own.", **small(0, 55, 1.15, .12, az=-108, ground=False)), sign=False, **comp); B.add(451, "FallenStatue_Plinth", "Fallen original memorial statue fragment", LORE, ruin(statue, "centre at ground level", "Plinth with the broken hem of the figure still standing on it. Put the fallen part beside it."), part="plinth", **comp)
    for nm, part, say in (("WallStump", "stump", "End of a broken wall, 2 m long, 0.5 m thick, falling from 1.4 to 0.3 m."), ("CornerStump", "corner", "Corner of two broken walls, 1.6 x 1.85 m."), ("Scatter", "scatter", "Single stones over 3 x 2 m, for the edge of a heap. No collision: too low to matter for a walking player."), ("SlopeAgainstWall", "slope", "Half heap that leans with its flat side (y = 0) against a wall, 3.2 m wide, 1 m high.")):
        B.add(446, f"RubbleKit_{nm}", "Collapsed masonry wall rubble kit", LORE, ruin(rubble, "middle of the flat side at ground level" if part == "slope" else "centre at ground level" if part != "corner" else "middle of the corner at ground level", say, az=-112), part=part, **comp)
    JOINTS.clear()
    for it in B.items: it["fn"] = named(it["fn"], f"ORRA-{it['num']:04d}_{it['desc']}")
    r = B.run()
    if JOINTS and not (B.a.only): json.dump(dict(note="Suggested joint positions in metres, axes as in the FBX file (X forward, Z up); left side only, mirror them in Y. The meshes are not skinned.", assets=dict(sorted(JOINTS.items()))), open(os.path.join(B.out, "rig_joints.json"), "w"), indent=1)
    return r
if __name__ == "__main__": main()
