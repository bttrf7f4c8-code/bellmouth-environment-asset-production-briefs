#!/usr/bin/env python3
"""Writes furniture.json, the table the placer works from. Edit here, then run:   python tools/I_interior_placer/make_furniture.py

roles   what a piece does in a room, how it stands and which catalog numbers can do the job.
  how    wall   floor-standing, back (+Y) to a wall        head   bed, head end (-X) to a wall       corner  made for a room corner
         hang   on a wall, pivot `mount` m above the floor  free   free-standing                      table   free-standing with seats round it
         on     goods that stand on another piece           lamp   under the ceiling                  rug     flat on the floor
  front  depth in metres that stays clear on the -Y side for using the piece
  light  + likes a window, - keeps out of direct sun       tall   pieces that must not stand in front of a window are found from their height
presets what a room needs, in the order in which it is placed. must: the room is not finished without it."""
import json, os
N = lambda *a: {str(n): {} for n in a}
M = lambda **k: {n[1:]: {"mount": v} for n, v in k.items()}
R = {
 # kitchen
 "range": dict(how="wall", front=.95, pieces=N(281, 1781, 2281, 2781, 1281)),
 "corner_stove": dict(how="wall", front=.70, pieces=N(781)),
 "sink": dict(how="wall", front=.80, light="+", pieces=N(300, 2300, 2800, 1300, 1800)),
 "counter": dict(how="wall", front=.85, light="+", pieces=N(284, 784, 2284, 2784, 285, 2785, 1284)),
 "larder": dict(how="wall", front=.80, light="-", pieces=N(297, 2297, 2797, 1297)),
 "pot_rack": dict(how="hang", pieces=M(_289=1.75, _789=1.65, _2289=1.15, _2789=1.23)),
 "spices": dict(how="hang", light="-", pieces=M(_298=1.35, _798=1.35, _2798=1.25)),
 "herbs": dict(how="hang", light="-", pieces={}),
 # sitting, eating
 "table": dict(how="table", light="+", pieces={"299": {"knee": .88}, "799": {"knee": .42, "sides": 1}, "1299": {"knee": 2.15}, "1799": {"knee": 0}, "2799": {"knee": 0}}),
 "small_table": dict(how="table", light="+", pieces={"799": {"knee": .42, "sides": 1}}),
 "chair": dict(how="seat", pieces=N(310, 810, 1810, 2810)),
 "stool": dict(how="seat", pieces=N(309, 809, 2309, 2809)),
 "easy_chair": dict(how="free", front=.60, light="+", pieces=N(1310)),
 # living, sleeping
 "bed": dict(how="wall", front=.70, pieces=N(301, 801, 1301, 1801, 2301, 2801)),
 "double_bed": dict(how="head", front=.60, pieces=N(302, 1302, 1802, 2302, 2802)),
 "wardrobe": dict(how="wall", front=.80, pieces=N(306, 1306, 1806, 2806)),
 "chest": dict(how="wall", front=.70, pieces=N(307, 807, 1307, 1807, 2307, 2807)),
 "side_table": dict(how="wall", front=.30, pieces=N(308, 1808, 2308, 2808)),
 "hearth": dict(how="wall", front=1.00, pieces=N(283, 783, 1283, 1783, 2283, 2783)),
 "bookshelf": dict(how="wall", front=.70, light="-", pieces=N(312, 1812, 2312, 2812, 1312)),
 "screen": dict(how="wall", front=.30, pieces=N(313, 813, 1313, 1813, 2313, 2813)),
 "laundry": dict(how="wall", front=.50, pieces=N(320, 1820, 2320, 2820)),
 "rug": dict(how="rug", pieces=N(316, 816, 1316, 2316, 2816)),
 "picture": dict(how="hang", light="-", pieces=M(_318=1.50, _818=1.50, _1318=1.55, _1818=1.55, _2318=1.35, _2818=1.55)),
 "wall_shelf": dict(how="hang", light="-", pieces=M(_812=1.25)), "shop_wall_shelf": dict(how="hang", light="-", pieces=M(_798=1.35, _829=.80)),
 "coats": dict(how="hang", front=.45, pieces=M(_319=1.70, _819=1.65, _1819=1.70, _2319=1.65, _2819=1.60)),
 "curtain": dict(how="curtain", pieces={"2314": {"rod": .08}, "2814": {"rod": .08}, "814": {"rod": -.55}}),
 "wide_curtain": dict(how="curtain", pieces={"1314": {"rod": None}}),
 # workshop
 "workbench": dict(how="wall", front=.95, light="+", lamp=True, pieces=N(321, 821, 1821, 2321, 2821)),
 "clamp_bench": dict(how="wall", front=.90, light="+", lamp=True, pieces=N(337, 1337, 1837, 2337, 2837)),
 "tool_wall": dict(how="hang", pieces=M(_323=1.50, _1823=.95, _2323=.95, _2823=.95, _1323=.95)),
 "tool_strip": dict(how="hang", front=.45, pieces=M(_823=.45)),
 "tool_cabinet": dict(how="wall", front=.80, pieces=N(322, 1322, 2322)),
 "tool_chest": dict(how="wall", front=.70, pieces=N(822, 1822)),
 "parts": dict(how="wall", front=.70, light="+", pieces=N(338, 1838, 2338)),
 "timber": dict(how="wall", front=.90, pieces=N(825, 1325)),
 "offcuts": dict(how="wall", front=.40, pieces=N(826, 1826, 2826)),
 "sawbuck": dict(how="free", front=.60, pieces=N(324, 824, 1824, 2324, 2824)),
 "loom": dict(how="free", front=.90, light="+", pieces=N(334, 1834, 2834)),
 "wheel": dict(how="free", front=.80, light="+", pieces=N(328, 828, 1828, 2828)),
 "ware_rack": dict(how="wall", front=.80, light="-", pieces=N(329, 1329, 1829, 2829)),
 # shop
 "shop_counter": dict(how="counter", front=1.00, pieces=N(71, 1571, 2571, 571, 1071)),
 "show_case": dict(how="wall", front=.80, light="-", pieces=N(2579, 1079)),
 "shop_shelf": dict(how="wall", front=.70, light="-", pieces=N(297, 366, 1867, 1888, 10001, 10002)),
 "produce": dict(how="wall", front=.80, light="-", pieces=N(361, 1861, 364, 366, 2866, 375, 1366)),
 "cloth": dict(how="wall", front=.80, light="-", pieces=N(367, 1867, 2367)),
 "sacks": dict(how="wall", front=.50, pieces=N(368, 1868, 868, 373, 1373, 2373)),
 "price_board": dict(how="wall", front=.50, pieces=N(377)),
 # school
 "desks": dict(how="rows", light="+", pieces={"341": {"seat": 342, "seats": [-.28, .28]}, "841": {}, "1341": {}, "2341": {}, "2841": {}}),
 "teacher_desk": dict(how="teacher", pieces=N(343, 2343, 1843, 1343)),
 "board": dict(how="board", light="-", pieces={"844": {"mount": .85}, "1844": {"mount": .85}, "2844": {"mount": .85}, "344": {"stand": .45}, "2344": {"stand": .45}}),
 "book_cubby": dict(how="wall", front=.80, light="-", pieces=N(345, 2345, 2845, 1845)),
 "school_coats": dict(how="wall", front=.60, pieces=N(347, 1847)),
 "school_hooks": dict(how="hang", front=.50, pieces=M(_2347=1.05, _2847=1.35)),
 "notice": dict(how="hang", front=.50, pieces=M(_359=.95, _1859=.85, _2859=.90)),
 "bell": dict(how="hang", pieces=M(_846=1.20)),
 # clinic
 "reception": dict(how="counter", front=1.00, pieces=N(351, 2851, 1851, 2351, 1351)),
 "standing_desk": dict(how="wall", front=.70, pieces=N(851)),
 "cot": dict(how="wall", front=.80, pieces=N(352, 852, 1352, 1852, 2352, 2852)),
 "basin": dict(how="wall", front=.75, pieces=N(356, 1356, 1856, 2356, 2856)),
 "medicines": dict(how="hang", front=.70, light="-", pieces=M(_354=1.05, _1354=.95, _1854=.55)),
 "first_aid": dict(how="hang", front=.50, light="-", pieces=M(_854=1.20)),
 "medicine_cupboard": dict(how="wall", front=.70, light="-", pieces=N(2854)),
 "mirror": dict(how="hang", pieces=M(_2354=1.15)),
 "folding_screen": dict(how="screen", pieces=N(853, 353, 2853)),
 "bench": dict(how="wall", front=.55, pieces=N(1309, 358, 2358, 2858)),
 # light
 "lamp": dict(how="lamp", pieces=N(764, 1764, 2764, 263, 2763, 1763)),
 "table_lamp": dict(how="lamp", low=True, pieces=N(264, 764, 1764, 2764)),
 "bench_lamp": dict(how="on", pieces=N(339)),
}
G = {
 "kitchen": [286, 1286, 287, 787, 288, 788, 292, 293, 793, 1793, 2293, 2793, 296, 796, 1796, 2296, 1798, 2298, 291, 791, 1791, 290, 790, 2290, 2790],
 "hob": [290, 790, 1790, 2290, 2790, 291, 791, 2291, 2791],
 "eating": [288, 788, 293, 294, 1794, 317, 1817, 2293, 1796, 291, 1791],
 "living": [317, 1817, 2317, 2817, 349, 849, 1849, 1348, 397, 388],
 "tools": [394, 894, 2394, 2894, 1335, 335, 2335, 1835, 397, 890],
 "shop": [364, 864, 1864, 363, 1363, 1863, 375, 875, 2375, 2875, 288, 874, 388, 397, 389],
 "till": [376, 1876, 2376],
 "school": [348, 848, 1348, 1848, 2348, 2848, 349, 849, 1849, 2849, 350, 850, 1850, 2850, 1350, 846],
 "clinic": [355, 855, 1355, 1855, 2355, 2855, 1396, 2396, 397, 897],
}
S = lambda role, **k: dict(role=role, **k)
P = {
 "kitchen": [S("range", must=1, score=dict(door=.15)), S("sink", must=1, score=dict(window=1.2, near=dict(range=.35))), S("counter", must=1, score=dict(near=dict(range=.7, sink=.5), window=.3)), S("counter", score=dict(near=dict(counter=.6, sink=.4))), S("larder", must=1, score=dict(sun=-3, near=dict(counter=.2, range=-.3))), S("table", must=1, seats=["chair", "stool"], score=dict(centre=.5)),
             S("pot_rack", above=["counter", "range"]), S("spices", above=["counter"]), S("coats", score=dict(door=.5)), S("rug", under="table", chance=.0), S("goods", set="hob", on="range", n=2), S("goods", set="kitchen", on="counter", n=4), S("goods", set="eating", on="table", n=3), S("table_lamp", over="table"), S("lamp", over="range")],
 "home": [S("double_bed", alt="bed", must=1, score=dict(sun=-1.5, door=-.35, corner=.3)), S("hearth", must=1, score=dict(centred=.8)), S("small_table", must=1, seats=["chair"], score=dict(window=.5)), S("wardrobe", must=1, score=dict(near=dict(double_bed=.25))), S("chest", score=dict(near=dict(double_bed=.2))), S("bookshelf", score=dict(sun=-3)), S("easy_chair", score=dict(near=dict(hearth=.8), window=.2)), S("side_table", score=dict(near=dict(double_bed=1.))),
          S("coats", score=dict(door=.7)), S("curtain", each="window"), S("picture", above=["chest", "double_bed", "bed"], n=1), S("picture"), S("rug", under="easy_chair"), S("rug", under="double_bed", chance=.5), S("goods", set="living", on="chest", n=2), S("goods", set="eating", on="small_table", n=1), S("lamp")],
 "shop": [S("shop_counter", must=1, score=dict(door=-.25)), S("shop_shelf", behind="shop_counter", n=3, must=1), S("show_case", score=dict(window=.3, sun=-2)), S("produce", n=3, must=1, score=dict(sun=-1.5)), S("cloth", score=dict(sun=-3)), S("sacks", n=1), S("shop_wall_shelf", behind="shop_counter"), S("price_board", score=dict(door=.4)), S("goods", set="till", on="shop_counter", n=1), S("goods", set="shop", on="shop_counter", n=3), S("lamp", over="shop_counter"), S("lamp")],
 "workshop": [S("workbench", must=1, score=dict(window=1.3)), S("clamp_bench", must=1, score=dict(window=.8)), S("timber", must=1, score=dict(corner=.6, window=-.3)), S("tool_cabinet", must=1, score=dict(near=dict(workbench=.3))), S("sawbuck", score=dict(near=dict(timber=.4), centre=.2)), S("parts", score=dict(near=dict(clamp_bench=.3))), S("tool_chest"), S("offcuts", score=dict(near=dict(sawbuck=.3, timber=.3))), S("tool_wall", above=["workbench", "clamp_bench"], score=dict(near=dict(workbench=.6))),
              S("tool_strip", score=dict(door=.5)), S("goods", set="tools", on="workbench", n=2), S("goods", set="tools", on="clamp_bench", n=1), S("bench_lamp", on="workbench"), S("lamp", over="workbench"), S("lamp")],
 "school": [S("board", must=1), S("teacher_desk", must=1), S("desks", must=1), S("book_cubby", must=1, score=dict(sun=-2)), S("school_coats", alt="school_hooks", score=dict(door=.6)), S("notice", score=dict(door=.3, sun=-2)), S("bell", score=dict(door=.5)), S("bookshelf", score=dict(sun=-3)), S("goods", set="school", on="teacher_desk", n=1), S("goods", set="school", on="desks", n=2), S("lamp", n=2)],
 "clinic": [S("reception", must=1, score=dict(door=.45)), S("cot", must=1, score=dict(door=-.4, sun=-1.)), S("basin", must=1, score=dict(near=dict(cot=.4))), S("medicines", alt="medicine_cupboard", must=1, score=dict(sun=-4, near=dict(cot=.2))), S("folding_screen", beside="cot"), S("bench", score=dict(door=.4)), S("standing_desk"), S("notice", score=dict(door=.3)), S("first_aid"), S("goods", set="clinic", on="reception", n=2), S("lamp", over="cot"), S("lamp")],
}
if __name__ == "__main__":
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "furniture.json"); json.dump(dict(roles=R, goods=G, presets=P), open(f, "w"), indent=1); print(f, len(R), "roles", sum(len(r["pieces"]) for r in R.values()), "pieces", len(P), "presets")
