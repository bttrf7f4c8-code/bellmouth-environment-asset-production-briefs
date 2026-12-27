"""Writes species.json: where every plant of the catalog wants to grow. The values come from the notes of the plants (batches 007, 030, 031, 052, 053), put into numbers by hand.
light 0 = permanent shade, 1 = full sun. wet 0 = dry, 1 = soaked at water level, 1.3 = standing in 0.3 m of water. biomes: c coast, h hillside, w wet woodland, m meadow, r river bank. turn: free, sun (+X to the fixed sun), wind (+X downwind), water (+X to the water).
r = radius nothing else of its layer may enter. weight = how common. drift = size in metres of the patches a species forms."""
import json, os
S = {}
def add(layer, slope, rows, drift):
    for row in rows.strip().split("\n"):
        n, l0, l1, w0, w1, bio, turn, r, w = row.split(); S[n] = dict(layer=layer, light=[float(l0), float(l1)], wet=[float(w0), float(w1)], biomes=bio, turn=turn, r=float(r), weight=float(w), slope=slope, drift=drift)
add("tree", 26, """
161 .4 1 .1 .6 c wind 2.2 1
661 .4 1 .1 .6 c wind 1.2 1
1161 .5 1 .1 .6 c wind 3.6 .12
162 .5 1 .2 .7 m free 5 .4
662 .4 1 .2 .7 mw free 1.8 .8
1162 .5 1 .2 .6 m free 6.5 .05
1662 .5 1 .1 .6 ch wind 3.6 .25
2162 .4 1 .55 .95 rm free 4 .35
2662 .5 1 .2 .6 m free 3.6 .08
163 .4 1 .2 .7 mw free .7 .8
1163 .6 1 .2 .7 m free 1.6 .6
164 .6 1 .05 .5 c free 2.2 .9
664 .6 1 .02 .5 c free 1 1.3
1164 .6 1 .05 .5 c free 4.6 .15
1664 .6 1 .02 .5 c wind 2.8 .35
2664 .5 1 .05 .5 ch free 1.9 .15
165 .2 1 .2 .7 wh free 1.5 .9
665 .3 1 .2 .7 wh free 1.1 .6
1165 .2 1 .3 .7 w free 2.7 .35
1665 .4 1 .1 .6 ch wind 2 .35
2165 .2 1 .72 .97 w free 1.5 1
2665 .3 1 .2 .7 wh free 1.8 .15
168 .5 1 .2 .6 m free 4.2 .2
169 .2 1 .1 .8 wh free 1.2 .12
669 .2 1 .2 .8 wm free .8 .15
1169 .2 1 .3 .8 w free 2.6 .05
1669 .5 1 .05 .5 c wind 1.8 .12
2169 .2 1 1.05 1.7 wr free 1.6 .5
2669 .2 1 .3 .8 w free 1.4 .15
170 .4 1 .65 .97 r water 2.7 .8
670 .4 1 .6 .96 rw free 1.3 1
1170 .4 1 .55 .95 rm free 4 .18
1670 .5 1 .5 .95 cr wind 2.8 .3
2670 .4 1 .55 .95 r free 2.4 .12
173 0 .55 .25 .75 w free 2 1
673 0 .5 .25 .8 w free 1.4 1
1173 0 .6 .3 .75 w free 3.9 .3
1673 .1 .9 .15 .6 hw wind 2.2 .25
2173 0 .75 .62 .95 w free 2.3 1
2673 0 .6 .3 .8 w free 1.9 .15
174 .35 .95 .2 .7 wm sun 2.5 .7
674 .25 .85 .2 .75 w sun 1.3 .8
1674 .5 1 .1 .6 ch sun 3.2 .2
2674 .3 .9 .2 .7 w sun 2.6 .08
179 .4 1 .15 .7 wm free 1.3 1.4
679 .4 1 .2 .8 mrw free 1.2 1
1179 .4 1 .3 .8 mw free 2.9 .25
1679 .4 1 .15 .6 hw wind 2.3 .2
2179 .3 1 .7 .97 w free 1.2 1.3
2679 .3 1 .2 .7 w free 1.6 .12
""", 16)
add("log", 16, """
176 0 1 .3 .95 w free 2.7 1
676 0 1 .3 .95 w free 2 1.2
1176 0 1 .3 .9 w free 5.4 .1
1676 .4 1 .1 .6 ch wind 4.6 .3
2676 0 1 .3 .9 w free 3.8 .15
178 0 1 .2 .8 w free .9 .8
678 .2 1 .2 .8 wm free .8 .6
1178 0 .7 .4 .95 w free 1.6 .4
1678 .5 1 .05 .5 c wind 1.6 .7
2178 0 1 1.1 1.7 wr free 1.6 1.2
2678 .4 1 .2 .7 w sun 1 .2
2163 .3 1 .8 1.05 r free 1.7 .8
1199 0 1 .2 .9 w free 1 .5
2699 .1 1 .2 .8 wm free 1.1 .3
1190 .3 1 0 .6 hc free .8 1
2190 .5 1 0 .6 c sun .5 .9
1690 0 .5 .4 .95 w free .6 .8
190 .4 1 0 .6 hc free .7 .9
2690 .5 1 0 .3 h free .6 .4
""", 9)
add("shrub", 28, """
171 .2 1 .7 1.03 rw free 1 1
671 .4 1 .85 1.08 r free .6 .9
1171 .2 1 .6 .96 wr free 2 .5
1671 .4 1 .5 .97 cr wind 1.9 .5
2671 .3 1 .7 1 r free 1.4 .2
172 .5 1 0 .5 h free .9 1
672 .5 1 0 .5 hc free .5 1
1172 .5 1 0 .5 h free 1.8 .4
1672 .6 1 0 .5 hc wind 2.1 .4
2672 .6 1 0 .25 h free 1.6 .2
195 .5 1 .05 .6 mh free .7 .5
695 .2 1 .2 .7 wm free .9 .6
1195 .5 1 .1 .6 mh free 1.3 .3
1695 0 .5 .3 .85 w free .7 1
2195 .5 1 .05 .6 c wind .9 .9
2695 .4 1 .05 .5 mh free .7 .2
1182 .5 1 .6 .97 rm free 1.1 .7
1184 0 .5 .6 .97 w free 1.2 .6
1185 0 .45 .5 .92 w free 1.05 .5
""", 8)
add("ground", 34, """
181 .4 1 .08 .7 ch free .36 2
1181 .4 1 .1 .7 ch free .6 .5
2181 .5 1 .05 .6 c wind .7 .3
2681 .6 1 0 .25 ch free .4 .6
182 .3 1 .62 1.02 r free .7 1
682 .4 1 .92 1.06 r free .45 .6
2682 .4 1 .6 1 r free .6 .3
183 .6 1 0 .32 h free .42 1.3
683 .6 1 0 .25 hc free .25 .9
1183 .6 1 0 .35 h free .7 .4
2183 .6 1 0 .4 hc free .4 .06
2683 .7 1 0 .15 h free .5 .5
184 0 .45 .35 .9 w free .4 1.3
684 0 .45 .35 .9 w free .32 .9
1684 0 .32 .5 .95 w free .45 1
2184 .7 1 .1 .5 mh sun .35 .3
2684 .1 .7 0 .3 w free .35 .3
185 0 .65 .35 .9 w free .6 2
2685 0 .7 .3 .9 w free .6 .35
186 .3 1 1.02 1.5 r free .5 1.6
686 .4 1 1.08 1.7 r free .55 .8
1686 0 .5 .98 1.4 wr free .45 1.4
2186 .4 1 1.0 1.4 r wind 1.2 .15
187 .6 1 0 .5 c free .2 .9
687 .6 1 0 .5 c free .22 .8
1187 .6 1 0 .5 c free .58 .4
2187 .7 1 0 .2 ch free .3 .4
2687 .7 1 0 .2 c free .22 .3
188 .4 1 .1 .6 mh free .45 .6
2188 .5 1 .05 .5 c wind .5 .6
2688 .4 1 0 .4 hm free .55 .25
1688 0 .35 .3 .9 w free .5 .5
189 0 .5 .45 1 w free .4 1
1189 0 .5 .6 .98 w free .75 .9
191 .4 1 .3 .8 mr free .35 .7
691 .4 1 .2 .8 m free .18 .5
1191 .4 1 .3 .8 m free .8 .25
1691 .3 1 .97 1.15 r free .45 .9
2191 .5 1 .1 .7 cm wind .32 .4
2691 .4 1 .1 .7 m free .3 .25
192 .6 1 .15 .6 mh sun .24 .9
692 .3 .85 .2 .7 mw free .2 .6
1192 .6 1 .15 .6 mh sun .5 .4
1692 .1 .6 .3 .85 w free .27 .6
2192 .6 1 .02 .5 hc free .3 .7
2692 .5 1 0 .4 m free .2 .25
193 .5 1 .25 .8 m free .3 1.6
693 .6 1 .2 .7 m sun .17 .9
1193 .4 1 .4 .88 mr free .6 .6
1693 .1 .5 .3 .85 w sun .4 .6
2193 .6 1 0 .35 hc free .4 .7
2693 .4 1 .2 .7 m free .5 .2
194 .5 1 .05 .5 h free .24 1.6
694 .5 1 .1 .6 hm free .2 .8
1194 .5 1 .05 .5 h free .58 1
1694 .05 .5 .3 .85 w free .5 .8
2194 .5 1 .02 .5 hc wind .33 .8
2694 .4 1 0 .4 h free .58 .3
200 .5 1 .5 .97 m free .85 1.8
700 .2 1 .75 1 wmr free .42 .9
1200 .5 1 .5 .95 m free 1.4 .7
2200 .5 1 .05 .55 ch wind 1.3 .8
""", 5)
S["1700"] = dict(S["1200"], light=[.3, 1], wet=[.85, 1.], biomes="wm", r=1.3, weight=.6, slope=4)
add("litter", 30, """
198 0 .8 .1 .9 w free .55 1.4
698 0 .9 .1 .9 wm free .6 .8
2698 0 .7 .5 1 w free .55 .8
199 0 .9 .1 .9 w free .7 .9
699 0 .9 .1 .8 wh free .5 .5
1699 0 .4 .5 .97 w free .6 .8
""", 7)
if __name__ == "__main__":
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "species.json")
    with open(f, "w", encoding="utf-8") as h: h.write("{\n" + ",\n".join(' "%s": %s' % (k, json.dumps(v)) for k, v in sorted(S.items(), key=lambda q: int(q[0]))) + "\n}\n")
    print(len(S), "species", {l: sum(v["layer"] == l for v in S.values()) for l in ("tree", "log", "shrub", "ground", "litter")})
