#!/usr/bin/env python3
"""ORRA Batch_042 - Tileable surfaces and decals: fine-scale versions (V2, ORRA-0961 to 0980) and coarse versions with real relief (V3, ORRA-1461 to 1480).

    python generator.py --previews --closeups                        # bpy as a module
    blender -b --factory-startup -P generator.py -- --previews       # or inside Blender 5.2 LTS
Options: --only 961,1461  --skip-textures  --detail 0.5  --samples 40  --threads 2  --out DIR
The product is the texture sets. The meshes are sample panels; those of the coarse surfaces are raised by the height map, so the relief can be judged without displacement.
"""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import orra_core as core
from orra_core import *
from orra_flora import *
from orra_props import *
from orra_fittings import *
from surface_tools import read_h, HEIGHT_MM
from surfaces_fine import ROWS_F
from surfaces_coarse import ROWS_C

CM = "Tileable visual surfaces and decals"; ROWS = ROWS_F + ROWS_C; ROW = lambda n: (n - 1) % 500 + 1 - 460
NAMES = ["Coastal limestone masonry PBR material", "Damp weathered plaster PBR material", "Chipped painted timber PBR material", "Weathered copper patina PBR material", "Oxidized iron panel PBR material", "Glazed ceramic tile PBR material", "Clay roof tile PBR material", "Rough woven sailcloth PBR material", "Weathered rope fiber PBR material", "Dark river sediment PBR material",
         "Packed farm soil PBR material", "Wet cobblestone PBR material", "Dry stone path PBR material", "Old timber planks PBR material", "Gravel and small shingle PBR material", "Cliff layered sediment PBR material", "Moss coverage decal", "Damp wall streak decal", "Dirt and boot wear decal", "Hairline plaster crack decal"]
GROUND = {10, 11, 12, 13, 14, 15}
MAT = {n: register_material(f"M_BM_{nm}", size, fn, kind="masked" if ROW(n) >= 17 else "surface") for n, nm, fn, size in ROWS}
SAY = {
 961: "Small dressed limestone blocks with chisel strokes and a smooth margin. For door frames, window sills, plinths and hearths that the player stands next to.", 962: "Brushed limewash with hair cracks and blisters that show the older ochre coat. For rooms and house walls near the player.", 963: "Green oil paint cracked into small scales over a cream undercoat and grey wood. For doors, shutters, boats and shop fronts seen close.", 964: "Copper beaten by hand, with shallow facets and green runs. For pots, basins, lamp shades and flashings.", 965: "Thick layered rust with a rest of dark mill skin. For bollards, rings, chains, old brackets and machine beds.",
 966: "Hand-made scale tiles, 5 cm wide, in slate blue, sage and bone. For niches, fountains, counters and bath rooms.", 967: "Flat clay tiles, five rows of 10 cm, with finger lines and lichen. For low eaves, wall caps and porches.", 968: "Tight twill with a darned hole and a hem line, 160 threads on 20 cm. For awnings, bags, coats and sails within reach.", 969: "Plaited rope with single yarns and loose fibres. For fenders, mats and thick handles; for laid rope use ORRA-0469 or 1469.", 970: "Fresh silt with worm coils, breathing holes and first drying cracks. For the foot of banks and tidal steps.",
 971: "Raked seed bed with crumbs, rootlets and straw. The furrows run up and down the picture, 5.6 cm apart.", 972: "Beach pebbles set on edge in wavy rows, wet. For door steps, courtyards and gutters.", 973: "Thin stones set on edge in short rows with sand and moss. For steep garden paths and thresholds.", 974: "Three old oak planks with growth rings, silver flecks, saw marks and worm holes. For tables, sills, benches and floors.", 975: "Fine beach gravel, 3 to 18 mm, with broken shells. For garden paths, plant pots and the edge of the water.", 976: "Cliff rock with thin sloping layers and iron bands. A second, finer layer for cliffs that can be touched. Keep the beds level.",
 977: "Moss that begins to grow: tufts with spore stalks along two joints, grey lichen between, 0.4 m. Put the line of tufts on a joint.", 978: "Fine drip marks with chalky rims, 0.5 m. The leak is at the top edge: place it right below a joint, a pipe or a sill and do not turn it.", 979: "Scratches, heel marks and rubbed-in dust, 0.5 m. For sills, steps, chests and counters. Turn it freely.", 980: "Net of fine drying cracks with a few hollow and lost cells, 0.4 m. Turn, mirror and overlap it freely.",
 1461: "Quay-wall blocks up to 1.5 m long with a rough broken face, relief about 7 cm. For retaining walls, bridge piers and the harbour front.", 1462: "House wall that has lost large fields of plaster, with rubble stone behind and two mortar patches. For backs of houses and yards.", 1463: "Overlapping weatherboards of 20 cm, green paint worn at the lower edges. For sheds, boat houses and gables. The boards overlap downwards: do not turn the picture.", 1464: "Standing-seam copper roof, bays of 50 cm, seams 3 cm high. Seams run up the slope. For halls, domes and porches seen from the street.", 1465: "Riveted plates of 2 x 1 m, dark green paint breaking open into rust. For ship sides, tanks, gates and the big pipes.",
 1466: "Pressed wall tiles of 25 cm; two rows of raised bands join into long waves, then a plain row and a row with round knobs. For public baths, pump halls and wells.", 1467: "Round cover tiles over trough tiles, rows of 36 cm, relief about 10 cm. For whole roofs seen from above and from far; near eaves use the modelled tiles.", 1468: "Working sail of several cloths with two tanned patches and a reef band with eyelets. Seams run up and down.", 1469: "Thick mooring hawser, tarred, with weed: eight turns of 12.5 cm on 1 m. For a rope mesh use one eighth of the V range per turn.", 1470: "River mud at low water with branching rills, standing water, cracked high ground and bird tracks.",
 1471: "Farm lane with two ruts 1.4 m apart, hoof prints and puddles. It runs left to right; when it repeats across, the grassy banks meet.", 1472: "Street of 9 cm setts in arcs, with rain in the sunken places. The arcs open towards the top of the picture. For squares and streets seen from a distance; where people walk, use the modelled street pieces.", 1473: "Path of split flagstones up to 1.2 m long with grass in the joints.", 1474: "Quay decking of 28 cm beams with open gaps and iron bolts every 1.33 m. Beams run left to right.", 1475: "Top of a storm beach: stones from a fist to 35 cm, weed and driftwood.", 1476: "Thick sandstone beds over undercut shale, 6 m, relief about 25 cm. Use world-aligned mapping so that the beds stay level.",
 1477: "Thick moss that hangs over an edge, 2 m. The top of the picture lies on the edge of a wall, ledge or roof; do not turn it.", 1478: "Damp that rises from the ground, with salt lines, 2 m. The lower edge of the picture stands on the ground.", 1479: "Trodden strip with two cart wheel lines and foot prints in both directions, 2 m. It repeats left to right without a seam and fades out above and below.", 1480: "Settlement crack that climbs in steps along the brick joints, with lost plaster on both sides, 2 m. Can be mirrored."}

def plain(b, w, t, mat):
    """Board of one tile; the picture fills the front exactly once, the edges take its outermost line."""
    q = A([(-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, 0, w), (-w / 2, 0, w)], float); u = A([(0, 0), (1, 0), (1, 1), (0, 1)], float); F, U = [(0, 1, 2, 3), (7, 6, 5, 4)], [u, u[[3, 2, 1, 0]]]
    for i in range(4): j = (i + 1) % 4; F.append((i, i + 4, j + 4, j)); U.append(A([u[i], u[i] * .98 + .01, u[j] * .98 + .01, u[j]]))
    b.add(np.vstack([q, q + (0, t, 0)]), A(F), A(U), [0, 0, 0, .5], mat)
def panel(seed, n=0, mat=None, size=1., fine=True):
    """Fine surfaces: flat board, one tile, UV 0 to 1. Coarse surfaces: the same board, raised by the height map. Ground surfaces lie, wall surfaces stand."""
    k = ROW(n); lie = k in GROUND; b = PBuf(); s = size / 2
    if fine: plain(b, size, min(.03, size * .06), mat); hi = 0.
    else:
        H = heights(MAT_NAME[n]); G = max(24, int(round(160 * core.DETAIL))); m = H.shape[0]; e = np.linspace(0, 1, G + 1); ix = np.clip((e * m).astype(int), 0, m - 1); H = np.pad(H, 1, mode="wrap"); H = (H[:-2, 1:-1] + H[2:, 1:-1] + H[1:-1, :-2] + H[1:-1, 2:] + H[1:-1, 1:-1] * 2) / 6; h = H[np.ix_(ix[::-1] % m, ix % m)] * RANGE[MAT_NAME[n]] / 1000; h[-1], h[:, -1] = h[0], h[:, 0]                      # opposite edges agree, so panels join
        U_, V_ = np.meshgrid(e, e); P = np.stack([(U_ - .5) * size, -h, V_ * size], -1).reshape(-1, 3); I = np.arange((G + 1) ** 2).reshape(G + 1, G + 1); F = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); uv = np.stack([U_, V_], -1).reshape(-1, 2); b.add(P, F, uv[F], [0, 0, 0, .5], mat); hi = float(h.max()); t = .06
        for a in (I[0], I[:, -1], I[-1, ::-1], I[::-1, 0]): q = P[a].copy(); q[:, 1] = t; W = np.vstack([P[a], q]); c = len(a); j = np.arange(c - 1); b.add(W, np.stack([j, j + c, j + c + 1, j + 1], 1), np.stack([uv[a][:-1], uv[a][:-1] * .98 + .01, uv[a][1:] * .98 + .01, uv[a][1:]], 1), [0, 0, 0, .5], mat)
        q = A([(-s, t, 0), (s, t, 0), (s, t, size), (-s, t, size)], float); b.add(q, A([(3, 2, 1, 0)]), A([[(0, 1), (1, 1), (1, 0), (0, 0)]], float), [0, 0, 0, .5], mat)
    th = .03 if fine else .06
    if lie: b.xform(np.array([[1., 0, 0], [0, 0, 1.], [0, -1., 0]]), (0, -s, 0))                # front -Y becomes up +Z, picture top points to +Y
    hull = [box_hull(-s, s, -s, s, -th, hi)] if lie else [box_hull(-s, s, -hi, th, 0, size)]
    if lie: v = dict(az=-112, eye=max(.40, size * .52), fill=.80 if size > 1 else .74, refs=size >= 1.2, ground_z=-th); c = dict(at=(0, 0, hi / 2), dist=size * (.80 if fine else .62), pitch=34 if fine else 24, az=-118)
    else: v = dict(az=-110, eye=max(.35, min(1.7, size * .55)), fill=.92 if size >= 1.2 else 1.12, refs=size >= 1.2, ground_z=0., target_z=size * .48); c = dict(at=(0, 0, size * .5), dist=size * (.80 if fine else .58), pitch=10, az=-122 if not fine else -108)
    piv = "centre of the tile, on the lowest level of the surface; it faces +Z, the top of the picture points to +Y (Unreal: -Y)" if lie else "lower edge, middle, at ground level; the surface faces -Y (Unreal: +Y)"
    return dict(kind="material_sample") | res(b, hull, module=(size, size, 0) if lie else (size, 0, size), pivot=piv, view=v, close=c, notes=SAY[n])
def card(seed, n=0, mat=None, size=1.):
    """Thin card for a decal. Upright ones hang on a wall (back at y = 0), flat ones lie on the ground."""
    up = n not in (979, 1479); b = PBuf(); u = A([(0, 0), (1, 0), (1, 1), (0, 1)], float); s = size / 2; V = A([(-s, 0, 0), (s, 0, 0), (s, 0, size), (-s, 0, size)]) if up else A([(-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0)]); b.add(V, A([(0, 1, 2, 3)]), u[None], [0, 0, 0, .5], mat)
    v = dict(az=-106, eye=size * .7, fill=1.12, ground_z=0., refs=False, target_z=size * .5) if up else dict(az=-100, eye=size * 1.4, fill=.50, ground_z=-.003, refs=False)
    return dict(kind="decal_card") | res(b, [], pivot="lower edge, middle, on the wall line y = 0" if up else "centre, on the ground", view=v, close=dict(at=(0, 0, s if up else 0), dist=size * .9, pitch=6 if up else 58, az=-100), notes=SAY[n])

MAT_NAME = {n: nm for n, nm, _, _ in ROWS}; RANGE = {}
def heights(nm): return read_h(f"{B.out}/textures/T_BM_{nm}_H.png")
def prepare():
    """The raised panels need the height maps first: missing texture sets are written before any mesh is built. Height ranges are kept in height_ranges_mm.json."""
    f = os.path.join(B.out, "height_ranges_mm.json"); RANGE.update({k[5:-2]: v for k, v in json.load(open(f, encoding="utf-8")).items()} if os.path.exists(f) else {}); pick = {x.strip() for x in B.a.only.split(",") if x.strip()}
    for n, nm, fn, size in ROWS:
        if pick and str(n) not in pick and nm not in pick: continue
        ends = ("BC", "N", "ORM") + (("H",) if ROW(n) < 17 else ())
        if nm in RANGE and all(os.path.exists(f"{B.out}/textures/T_BM_{nm}_{e}.png") for e in ends): continue
        print("surface", nm, flush=True); fn(f"{B.out}/textures"); RANGE[nm] = HEIGHT_MM[nm]; json.dump({f"T_BM_{k}_H": v for k, v in sorted(RANGE.items())}, open(f, "w", encoding="utf-8"), indent=1)
def list_heights():
    """Adds the height maps, with their real range in millimetres, to the materials in the manifest."""
    mp = f"{B.out}/manifest.json"; man = json.load(open(mp, encoding="utf-8"))
    for m in man["materials"]:
        k = m["name"].replace("M_BM_", "", 1)
        if k in RANGE and os.path.exists(f"{B.out}/textures/T_BM_{k}_H.png"): m["textures"]["H"] = f"textures/T_BM_{k}_H.png"; m["height_range_mm"] = RANGE[k]; m["notes"] = m["notes"].split("; H = ")[0] + "; H = height, black = lowest (Grayscale, sRGB off), full range in height_range_mm"
    json.dump(man, open(mp, "w", encoding="utf-8"), indent=1)

B = FBatch("Batch_042", "Tileable surfaces and decals: fine and coarse versions", __file__, grid=.5)
def main():
    prepare()
    for n, nm, fn, size in ROWS:
        pr = "P1_Map_Core" if n <= 1000 else "P2_Map_Variation"; t = NAMES[ROW(n) - 1]
        if ROW(n) < 17: B.add(n, nm, t, CM, panel, n=n, mat=MAT[n], size=size, fine=n < 1000, lod="Sample panel, not for placing in the level", priority=pr)
        else: B.add(n, nm, t, CM, card, n=n, mat=MAT[n], size=size, lod="Nanite off; use the maps in a decal material, or the card as a mesh decal", priority=pr)
    r = B.run()
    if os.path.exists(f"{B.out}/manifest.json"): list_heights()
    return r

if __name__ == "__main__": main()
