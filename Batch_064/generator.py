#!/usr/bin/env python3
"""ORRA Batch_064 - Tileable surfaces and decals in three states: damp (V4, ORRA-1961 to 1980), aged (V5, ORRA-2461 to 2480), patched or kept clean (V6, ORRA-2961 to 2980).

    python generator.py --previews --closeups                        # bpy as a module
    blender -b --factory-startup -P generator.py -- --previews       # or inside Blender 5.2 LTS
Options: --only 1961,2461  --skip-textures  --detail 0.5  --samples 40  --threads 2  --out DIR
The product is the texture sets. The meshes are sample panels; where the relief is 12 mm or more they are raised by the height map, so it can be judged without displacement.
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
from surf_damp_a import ROWS_DA
from surf_damp_b import ROWS_DB
from surf_aged_a import ROWS_AA
from surf_aged_b import ROWS_AB
from surf_mend_a import ROWS_MA
from surf_mend_b import ROWS_MB

CM = "Tileable visual surfaces and decals"; ROWS = ROWS_DA + ROWS_DB + ROWS_AA + ROWS_AB + ROWS_MA + ROWS_MB; ROW = lambda n: (n - 1) % 500 + 1 - 460
NAMES = ["Coastal limestone masonry PBR material", "Damp weathered plaster PBR material", "Chipped painted timber PBR material", "Weathered copper patina PBR material", "Oxidized iron panel PBR material", "Glazed ceramic tile PBR material", "Clay roof tile PBR material", "Rough woven sailcloth PBR material", "Weathered rope fiber PBR material", "Dark river sediment PBR material",
         "Packed farm soil PBR material", "Wet cobblestone PBR material", "Dry stone path PBR material", "Old timber planks PBR material", "Gravel and small shingle PBR material", "Cliff layered sediment PBR material", "Moss coverage decal", "Damp wall streak decal", "Dirt and boot wear decal", "Hairline plaster crack decal"]
GROUND = {10, 11, 12, 13, 14, 15}
MAT = {n: register_material(f"M_BM_{nm}", size, fn, kind="masked" if ROW(n) >= 17 else "surface") for n, nm, fn, size in ROWS}
SAY = {
 1961: 'Ashlar wall in steady rain: dark run-off below every joint, drops on dry faces, green in the joints. For sea-facing walls, bridge piers and the pump hall.',
 1962: 'Lime plaster that has drunk rain from above; the wet field ends in a pale salt line. For garden walls, backs of houses and passages.',
 1963: 'Painted boards with standing drops and running trails; swollen edges, bare wood dark with water. For doors, sheds and boat houses in rain.',
 1964: 'Copper sheet with brown and green run-off that starts at the seams. For roofs, gutters and tanks after rain.',
 1965: 'Riveted green iron panel, wet: drops on the paint, water held along the rivets, rust that begins to bleed. For the market hall, gates and pipes.',
 1966: 'Glazed wall tiles with condensation drops and running water. For baths, fish market, kitchens and pump halls.',
 1967: 'Flat clay roof tiles, soaked, with cushions of moss at the lower edges and algae in the overlaps. The tiles overlap downwards: keep up up.',
 1968: 'Sailcloth half soaked: dark wet fields, dry light ones, drops still standing on the dry cloth. For awnings, covers and sails.',
 1969: 'Laid rope that lives in the tide: dark, slimy, with green between the strands. Put it on a tube; one fifth of the V range is one rope.',
 1970: 'River silt at the edge of the water: ripples that stick out of a thin film of water. For landing places and mud banks.',
 1971: 'Farm soil after a shower with joined shallow puddles, marks of drops and pressed-in straw. For yards, gateways and field paths.',
 1972: 'Round cobbles with water standing in the low joints. For yards, slipways and side streets in rain.',
 1973: 'Path of irregular flags, damp in patches, moss in the joints. For gardens, quiet yards and river walks.',
 1974: 'Planks that have been rained on for days: swollen, dark, slippery green at the seams. Boards run left to right. For quays, decks and bridges.',
 1975: 'Shingle at the tide line, still glossy from the last wave, with shell pieces and threads of weed. For the lowest strip of a beach.',
 1976: 'Bedded cliff with three wet clay seams; water runs dark and green over the beds below. Use world-aligned mapping so that the beds stay level.',
 1977: 'Swollen moss cushions with drops, 1 m. The heavy side belongs on a ledge or a joint; can be turned a little.',
 1978: 'Fresh rain running down a wall, 2 m: thin, glossy, hardly coloured. The source is at the top edge; do not turn it.',
 1979: 'Three pairs of wet muddy shoe prints with spatter, 1.6 m. Turn it freely.',
 1980: 'Crack that weeps: water, lime and algae run from it, 1 m. The water runs down; do not turn it.',
 2461: 'Soft limestone eaten out into honeycombs by salt wind, harder blocks between still whole. For the harbour front, sea walls and old towers.',
 2462: 'Very old lime plaster with salt fields, ochre bloom and a dark crust along their edge. For cellars, passages and the oldest houses.',
 2463: 'Boards that have lost nearly all paint; silver wood with paint left only in the grain. For fences, sheds and shutters on the sea side.',
 2464: 'Sea-worn copper with a thick crust that scales off in plates. For domes, lamp hoods and flashings at the harbour.',
 2465: 'Riveted bulkhead eaten by salt water, one strip polished by hands and ropes. For old hulls, sheet walls and mooring gear.',
 2466: 'Old glazed tiles: fine net of cracks with tea-brown lines, chipped corners, two tones. For old kitchens, stoves and wells.',
 2467: 'Clay roof tiles with lichen in grey, ochre and orange, edges rounded by frost. The tiles overlap downwards: keep up up.',
 2468: 'Sailcloth bleached by years of sun: broken threads, folds with grey dirt, thin places. For old covers and sails.',
 2469: 'Dry grey rope with loose, broken yarns. Put it on a tube; the picture shows parallel turns.',
 2470: 'Silt that has dried into curled plates with a bloom of salt. For the highest edge of mud banks, only in small places.',
 2471: 'Floor of beaten earth, trodden smooth for generations, with ash rubbed in. For sheds, forges, cellars and old farm rooms.',
 2472: 'Setts worn round like loaves and polished along the wheel lines. The wheel lines run up and down. For the oldest streets.',
 2473: 'Path of large flags with a hollow worn along the middle, lichen at the sides. It runs up and down the picture, 3 m wide; do not repeat it across.',
 2474: 'Planks worn by feet: soft wood gone, knots and nails stand up. Boards run left to right. For old quays, stairs and shop floors.',
 2475: 'Old beach glued together by iron and lime, pebbles and shells in a rusty crust. For rock platforms above the tide.',
 2476: 'Weathered beds with white mineral veins and rust-brown iron bands that stand out as ribs. Keep the beds level.',
 2477: 'Dry moss in rings with bare middles, 1 m. For roofs, wall tops and stones in the sun. Turn it freely.',
 2478: 'Lime carried out of a joint over many years: white curtains with ripples, 2 m. The upper edge lies on the joint; do not turn it.',
 2479: 'Wear in front of a door, 1.5 m: pale polished tongue, dark grime at both sides, scratches of the door leaf. The door is at the upper edge.',
 2480: 'Old crack with crumbled edges, sand inside and lichen along it, 1 m. Turn it freely.',
 2961: 'Old wall in good care: washed stones, fresh pale pointing, three new blocks and one stone with an inlaid piece.',
 2962: 'Lime plaster mended over the years: four fields and a filled crack, each in its own lime, thinly limewashed.',
 2963: 'Boards painted again: even green coat, old scars filled and showing softly, one new board that has only its grey priming.',
 2964: 'Copper sheets kept tight with riveted patches of newer metal and one soldered seam. For tanks, roofs and pans.',
 2965: 'Green iron panel in service: thick new paint over old pits, one screwed-on patch in red primer, one sanded and primed spot.',
 2966: 'Eight-sided tiles with small square stones between; some have been replaced in slightly wrong colours, two are cracked and glued.',
 2967: 'Tile roof after a repair: a ragged field of new tiles, single slates and lead sheets, mortar dabs, moss brushed off. Keep up up.',
 2968: 'Washed sailcloth, mended by hand: two darned places, a rent closed with fishbone stitches, a sewn-on patch, 0.6 m.',
 2969: 'Ropes in good order: ends served with tarred twine and light cord, one long splice, one new rope beside the old ones.',
 2970: 'Silt of a kept landing place, raked in wavy lines, with two washed-out holes filled with sand and shell grit and a few bird tracks.',
 2971: 'Yard of trodden earth after repair: two hollows filled with fresh soil, beaten flat and strewn with straw.',
 2972: 'Street of setts after a repair: a field set again with new pale stones among the old ones, sand swept over the joints.',
 2973: 'Path in care: washed flags set level, joints filled with pale grit, two broken flags replaced by groups of small setts.',
 2974: 'Deck or floor with new boards and a let-in piece between scrubbed old ones, seams filled with pitch. Boards run left to right.',
 2975: 'Washed shingle on a kept walk, raked in low ridges, no sand and no weed on top. The ridges run left to right.',
 2976: 'Cliff made safe above a path: a hollow walled up, joints pointed with lime, iron bolts with square plates. Keep the beds level.',
 2977: 'Moss that has been scraped back with a blade, 1 m; clean stone in the strokes, crumbs left behind.',
 2978: 'Damp foot of a wall after treatment: fresh limewash in crossing brush strokes, 2 m; the old tide line shows faintly. The lower edge stands on the ground.',
 2979: 'Cleaned place on a dirty floor, 1.5 m: pale oval with arcs of the brush and a dried rim of grey water. Turn it freely.',
 2980: 'Crack closed with pale lime, 1 m; two plaster bridges with scratched counting marks show whether it still moves.',
}

def plain(b, w, t, mat):
    """Board of one tile; the picture fills the front exactly once, the edges take its outermost line."""
    q = A([(-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, 0, w), (-w / 2, 0, w)], float); u = A([(0, 0), (1, 0), (1, 1), (0, 1)], float); F, U = [(0, 1, 2, 3), (7, 6, 5, 4)], [u, u[[3, 2, 1, 0]]]
    for i in range(4): j = (i + 1) % 4; F.append((i, i + 4, j + 4, j)); U.append(A([u[i], u[i] * .98 + .01, u[j] * .98 + .01, u[j]]))
    b.add(np.vstack([q, q + (0, t, 0)]), A(F), A(U), [0, 0, 0, .5], mat)
def panel(seed, n=0, mat=None, size=1.):
    """Sample board of exactly one tile, UV 0 to 1. A relief of 12 mm or more is raised from the height map, a flatter one stays in the normal map. Ground surfaces lie, wall surfaces stand."""
    k = ROW(n); lie = k in GROUND; fine = RANGE[MAT_NAME[n]] < 12; b = PBuf(); s = size / 2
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
    up = n not in (1979, 2479, 2979); b = PBuf(); u = A([(0, 0), (1, 0), (1, 1), (0, 1)], float); s = size / 2; V = A([(-s, 0, 0), (s, 0, 0), (s, 0, size), (-s, 0, size)]) if up else A([(-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0)]); b.add(V, A([(0, 1, 2, 3)]), u[None], [0, 0, 0, .5], mat)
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

B = FBatch("Batch_064", "Tileable surfaces and decals: damp, aged and patched versions", __file__, grid=.5)
def main():
    prepare()
    for n, nm, fn, size in ROWS:
        t = NAMES[ROW(n) - 1]
        if ROW(n) < 17: B.add(n, nm, t, CM, panel, n=n, mat=MAT[n], size=size, lod="Sample panel, not for placing in the level", priority="P2_Map_Variation")
        else: B.add(n, nm, t, CM, card, n=n, mat=MAT[n], size=size, lod="Nanite off; use the maps in a decal material, or the card as a mesh decal", priority="P2_Map_Variation")
    r = B.run()
    if os.path.exists(f"{B.out}/manifest.json"): list_heights()
    return r

if __name__ == "__main__": main()
