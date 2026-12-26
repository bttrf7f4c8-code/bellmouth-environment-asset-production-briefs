#!/usr/bin/env python3
"""Makes raised letters for the blank signs of Batch_016: one FBX per word, in the same hand as the finished signs.

    python make_word.py "NORTH PIER" --height 7.5 --out words                 # bpy as a module
    blender -b --factory-startup -P make_word.py -- "NORTH PIER" --height 7.5 # or inside Blender 5.2 LTS
Height and width are in centimetres. --width makes the word smaller until it fits. --material is a material of this batch.
Pivot: middle of the word, on the back of the letters; they stand out along -Y (Unreal: +Y). Letters A to Z, digits 0 to 9, . - ' & and space.
"""
import argparse, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from orra_props import PBuf
from orra_core import to_mesh, export_fbx, key_seed
from orra_letters import FONT, word
import orra_signs, orra_fittings, orra_rooms                                       # registers the materials

def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]; p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("text"); p.add_argument("--height", type=float, default=10.); p.add_argument("--width", type=float, default=0.); p.add_argument("--track", type=float, default=.22); p.add_argument("--material", default="M_BM_CandleWax"); p.add_argument("--out", default="words"); a = p.parse_args(argv)
    text = a.text.upper().strip(); bad = sorted({c for c in text if c != " " and c not in FONT})
    if bad or not text: sys.exit("These characters are not in the alphabet: " + " ".join(bad) if bad else "Give a word.")
    if not .5 <= a.height <= 200: sys.exit("Height must be between 0.5 and 200 cm.")
    here = os.path.dirname(os.path.abspath(__file__)); b = PBuf(); word(b, text, (0, 0, 0), a.height / 100, key_seed("word", text), a.material, track=a.track, **(dict(fit=a.width / 100) if a.width else {}))
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.unit_settings.scale_length = 1.
    name = "SM_BM_Word_" + "".join(c for c in text.title() if c.isalnum()); o = bpy.data.objects.new(name, to_mesh(name, b, os.path.join(here, "textures"))); bpy.context.scene.collection.objects.link(o); os.makedirs(a.out, exist_ok=True); f = os.path.join(a.out, name + ".fbx"); export_fbx(f, [o]); d = o.dimensions
    print(f"{f}: {len(o.data.polygons)} faces, {d.x * 100:.1f} x {d.z * 100:.1f} cm, {d.y * 1000:.1f} mm thick, material {a.material}")

if __name__ == "__main__": main()
