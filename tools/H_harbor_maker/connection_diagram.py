#!/usr/bin/env python3
"""Draws connection_diagram.svg: how the harbour pieces meet, in plan and in section. All sizes and connection points are read from the batch manifests.   python tools/H_harbor_maker/connection_diagram.py"""
import html, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import harbor_maker as H
P = H.O.Pieces(batches=["Batch_004", "Batch_021", "Batch_046"]); INK, SOFT, RED, BLUE = "#2b2a26", "#6b665a", "#b5372a", "#2f6f8f"
STONE, WOOD, FLOATS, WATER, LAND, IRON = "#c9bda0", "#c99a5f", "#b77a3f", "#cfe3ea", "#e6dfcf", "#5c7f68"


class Sheet:
    def __init__(s, w, h): s.w, s.h, s.o = w, h, []
    def frame(s, x, y, scale, title, note=""): s.x, s.y, s.k = x, y, scale; s.o.append('<text x="%d" y="%d" font-size="17" font-weight="bold" fill="%s">%s</text>' % (x, y, INK, html.escape(title))); [s.o.append('<text x="%d" y="%d" font-size="12" fill="%s">%s</text>' % (x, y + 17 + 15 * i, SOFT, html.escape(t))) for i, t in enumerate(note.split("\n") if note else [])]
    def origin(s, x, y): s.x, s.y = x, y
    def p(s, x, y): return s.x + x * s.k, s.y - y * s.k
    def poly(s, pts, fill, stroke=INK, width=1., dash="", op=1.): s.o.append('<polygon points="%s" fill="%s" stroke="%s" stroke-width="%s" stroke-dasharray="%s" fill-opacity="%s"/>' % (" ".join("%.1f,%.1f" % s.p(*q) for q in pts), fill, stroke, width, dash, op))
    def rect(s, x0, y0, x1, y1, fill, **k): s.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill, **k)
    def line(s, a, b, colour=INK, width=1., dash=""): (x0, y0), (x1, y1) = s.p(*a), s.p(*b); s.o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-dasharray="%s"/>' % (x0, y0, x1, y1, colour, width, dash))
    def text(s, x, y, t, colour=INK, size=12, anchor="start", dx=0, dy=0): a, b = s.p(x, y); s.o.append('<text x="%.1f" y="%.1f" font-size="%d" text-anchor="%s" fill="%s">%s</text>' % (a + dx, b + dy, size, anchor, colour, html.escape(t)))
    def dot(s, x, y, t="", anchor="start", dx=7, dy=-5): a, b = s.p(x, y); s.o.append('<circle cx="%.1f" cy="%.1f" r="4" fill="%s"/>' % (a, b, RED)); t and s.text(x, y, t, RED, 11, anchor, dx, dy)
    def size(s, a, b, t, off=0.): (x0, y0), (x1, y1) = a, b; s.line(a, b, BLUE, 1.2); [s.o.append('<circle cx="%.1f" cy="%.1f" r="2.2" fill="%s"/>' % (*s.p(*q), BLUE)) for q in (a, b)]; s.text((x0 + x1) / 2, (y0 + y1) / 2, t, BLUE, 11, "middle" if abs(x1 - x0) > abs(y1 - y0) else "start", 0 if abs(x1 - x0) > abs(y1 - y0) else 6, -5 if abs(x1 - x0) > abs(y1 - y0) else 4)
    def levels(s, x0, x1, bed=-4.0):
        s.rect(x0, H.MEAN, x1, bed, WATER, stroke="none"); [s.line((x0, z), (x1, z), BLUE, w, d) or s.text(x1, z, "%s %.1f" % (t, z), BLUE, 11, "start", 5, 4) for z, t, w, d in ((H.HIGH, "high", .8, "5 4"), (H.MEAN, "mean", 1.2, ""), (H.LOW, "low", .8, "5 4"), (bed, "sea bed", 1.4, ""))]
    def save(s, f):
        with open(f, "w", encoding="utf-8") as h: h.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="sans-serif">\n<rect width="100%%" height="100%%" fill="#fbf9f4"/>\n%s\n</svg>\n' % (s.w, s.h, "\n".join(s.o)))


L = lambda k, l: P.find(k).links[l][0]
s = Sheet(1480, 1610)
s.o.append('<text x="30" y="38" font-size="24" font-weight="bold" fill="%s">Tool H: how the harbour pieces meet</text><text x="30" y="58" font-size="13" fill="%s">Metres. Red dots are connection points from the manifests (\'snap.connections\'). Blue are heights and distances. z = 0 is the quay.</text>' % (INK, SOFT))

# --- 1 plan of a run
s.frame(30, 96, 15., "1  A run of quay, seen from above", "Walls every 4 m. Everything else on the 0.5 m grid along the edge. \"back\" counts inland from the water face, minus is over the water."); s.origin(40, 330)
s.rect(0, 0, 48, 12, LAND, stroke="none"); s.rect(0, 1, 48, 5, "#d8cfb8", stroke=SOFT, width=.5); s.rect(0, 5, 48, 9, "#cfc6b0", stroke=SOFT, width=.5); s.rect(0, 0, 48, -12, WATER, stroke="none")
for i in range(12):
    if i not in (4,): s.rect(4 * i, 0, 4 * i + 4, 1, STONE)
[s.dot(4 * i, 0) for i in (1, 2, 3, 6)]; s.text(5.5, 0, "0082 / 1582 / 2082 in any order", INK, 11, "start", -10, 14); s.text(.4, 2.6, "paving strip 1602", SOFT, 11); s.text(.4, 6.6, "cart road 1102", SOFT, 11); s.line((0, 1.45), (16, 1.45), RED, .8, "4 3"); s.line((0, 3.45), (16, 3.45), RED, .8, "4 3"); s.text(7.5, 2.3, "clear way", RED, 11)
s.rect(16, -8, 20, 12, "#b9a98a"); s.rect(15.07, 0, 16.07, 12.07, STONE); s.rect(19.93, 0, 20.93, 12.07, STONE); s.text(18, 6.8, "slip 0089", INK, 11, "middle"); s.text(18, 5.8, "in place of", INK, 10, "middle"); s.text(18, 4.9, "one wall", INK, 10, "middle"); [s.dot(18, 12 - 4 * i) for i in range(6)]
for i in range(3): s.rect(24, -4 * i, 28, -4 * i - 4, WOOD); s.dot(26, -4 * i, "shore" if not i else "sea - shore"); s.dot(24, -4 * i - 2) ; s.dot(28, -4 * i - 2)
s.text(23.7, -9.6, "pier 0081", INK, 11, "end"); s.rect(32.3, 0, 33.7, -12, "#ddb36a"); s.dot(33, 0, "shore"); s.dot(33, -12, "float - gangway"); s.text(34.2, -7, "gangway 0086", INK, 11); s.rect(35, 0, 39, -1.5, STONE); s.dot(37, 0, "quay"); s.text(35, -2.7, "stair 0087", INK, 11); s.o.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" stroke-dasharray="4 3"/>' % (*s.p(43, 2.4), 8.8 * s.k, IRON)); s.rect(41.25, .65, 44.75, 4.15, IRON, op=.6); s.dot(43, 2.4); s.text(43, 6.3, "crane 1093", IRON, 11, "middle"); s.text(43, 5.3, "axis 2.4 m back", IRON, 11, "middle"); s.text(43, 10.4, "jib sweeps 8.8 m", IRON, 11, "middle"); s.size((0, -1.6), (4, -1.6), "4")

# --- 2 corners
s.frame(870, 96, 26., "2  Corners: there is no corner piece", "The tool closes them with the straight walls."); s.origin(890, 250)
s.rect(0, 0, 4, 1, STONE); s.poly([(3.93, 0), (4, .07), (4, 4), (3, 4), (3, .07)], STONE, op=.75); s.text(0, 0, "outer corner: both walls run", INK, 12, "start", 0, 18); s.text(0, 0, "through each other, 70 mm short", INK, 12, "start", 0, 33); s.text(0, 0, "of each face, one coping 8 mm lower", INK, 12, "start", 0, 48); s.text(1.2, 2.2, "land", SOFT, 12)
s.origin(1100, 250); s.rect(0, 0, 4, 1, STONE); s.rect(4, 1, 5, -2.2, STONE); s.text(1.4, 2.2, "land", SOFT, 12); s.text(1, -1.2, "water", BLUE, 12); s.size((5.3, 0), (5.3, 1), "1.0"); s.text(-.4, -2.2, "inner corner: the second wall starts", INK, 12, "start", 0, 18); s.text(-.4, -2.2, "1 m behind the face of the first", INK, 12, "start", 0, 33)
s.origin(1295, 250); import math; a = math.radians(30); r = lambda x, y: (4 + x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)); s.rect(0, 0, 4, 1, STONE); s.poly([r(0, 0), r(2.6, 0), r(2.6, 1), r(0, 1)], STONE, op=.75); s.text(0, 0, "bend up to 45 degrees:", INK, 12, "start", 0, 18); s.text(0, 0, "faces meet in the edge", INK, 12, "start", 0, 33)

# --- 3 pier section
z = P.find("0081_TimberWharfDeck_PileBent"); s.frame(30, 560, 30., "3  Pier, section", "Deck 0081 or 2081, a pile bent under [bent 1] and [bent 2],\nrailing 0097 on the [rail ...] points."); s.origin(80, 660); s.levels(0, 13); s.rect(-1.6, 0, 0, -4, STONE); s.rect(-1.6, 0, -1, .02, STONE)
for i in range(3):
    s.rect(4 * i, 0, 4 * i + 4, -.26, WOOD); s.dot(4 * i, 0, "shore" if not i else "sea - shore")
    for y in (L("0081_TimberWharfDeck", "bent 1")[1], L("0081_TimberWharfDeck", "bent 2")[1]): s.rect(4 * i - y - .17, -.3, 4 * i - y + .17, z.lo[2], "#8a6a42"); s.dot(4 * i - y, -.05)
    s.line((4 * i, 1.05), (4 * i + 4, 1.05), "#8a6a42", 2.5); [s.line((4 * i + q, 0), (4 * i + q, 1.05), "#8a6a42", 1.5) for q in (.5, 1.5, 2.5, 3.5)]
s.text(12.2, z.lo[2], "pile foot %.1f" % z.lo[2], INK, 11, "start", 4, 0); s.text(-1.5, -3.6, "0082", INK, 11)

# --- 4 gangway section
g = P.find("0086"); f = P.find("0088"); s.frame(560, 560, 30., "4  Gangway and floating landing at mean water", "0086 [float] on 0088, 1588 or 2088 [gangway]; more pontoons on [x+] - [x-]; posts 0083 through the collars [guide post 1, 2].\nThe collars carry the pontoon up and down by 1.5 m between low and high water; the gangway then falls between 1 in 6 and 1 in 24."); s.origin(640, 660); s.levels(0, 22); s.rect(-1.6, 0, 0, -4, STONE); e = L("0086", "float"); s.poly([(0, 0), (e[0], e[2]), (e[0], e[2] - .2), (0, -.25)], "#ddb36a"); s.line((0, 1.04), (e[0] - .9, e[2] + 1.1), "#b98a3a", 2); s.dot(0, 0, "shore")
for i in range(2):
    c = e[0] - L("0088", "gangway")[0] + 4 * i; s.rect(c - 2, H.MEAN + .4, c + 2, H.MEAN - .48, FLOATS)
    for l in ("guide post 1", "guide post 2"): x = c + L("0088", l)[0]; s.rect(x - .17, .97, x + .17, -6, "#8a6a42", op=.55); s.dot(x, 0)
s.dot(e[0], e[2], "float - gangway", "end", -8, -8); s.dot(e[0] + .7 + 2, H.MEAN + .4, "", dx=4); s.text(e[0] + 2.75, H.MEAN + .4, "x+ - x-", RED, 11, "start", 10, -14); s.size((0, -.62), (e[0], -.62 + e[2]), ""); s.text(e[0] * .38, -1.95, "%.0f m, falls %.1f" % (e[0], -e[2]), BLUE, 11, "middle"); s.text(19.2, -5.9, "post foot -6.0", INK, 11, "start", 10, 0)

# --- 5 slip section
s.frame(30, 930, 26., "5  Slip in its notch, section along the ramp", "0089 or 0589 between two rows of 0082. Upper pieces down to z = -1.0, tidal pieces below. The lowest edge\nmust lie at -2.5 or deeper, and pieces outside the quay face must reach the sea bed with their body.\nSo either enough pieces stand inside, or the bed is raised there (a shoal)."); s.origin(420, 1045); s.levels(0, 9.5); s.poly([(0, -3.1), (8.3, -3.1), (9.3, -4), (0, -4)], "#cbb994", stroke="none"); s.text(8.3, -3.1, "shoal", SOFT, 11, "start", 4, 10); s.rect(-12, 0, 0, -4, "#ddd3bb", stroke="none"); s.line((-13.5, 0), (-12, 0), INK, 2)
for i in range(5): x = -12 + 4 * i; s.poly([(x, -.5 * i), (x + 4, -.5 * i - .5), (x + 4, -.5 * i - .5 - 1.19), (x, -.5 * i - 1.19)], "#b9a98a"); s.dot(x, -.5 * i, "upper" if not i else "lower - upper" if i == 1 else "")
s.text(-11.8, -3.7, "side walls 0082 behind and before the section", SOFT, 11); s.line((0, .3), (0, -4), RED, 1, "4 3"); s.text(0, .3, "quay face", RED, 11, "middle", 0, -4); s.size((-12, -2.9), (-8, -2.9), "4 m, falls 0.5 (1 in 8)"); 

# --- 6 stairs
s.frame(760, 930, 26., "6  Stairs and landings: which level they reach", "The only ways between the levels. Ladders 0587 are for climbing only."); s.origin(800, 1045); s.levels(0, 21.5); [s.poly([(x, 0), (x + n * t, -n * h), (x + n * t + w, -n * h), (x + n * t + w, -4), (x, -4)], STONE) for x, n, t, h, w in ((.3, 8, .28, .175, 1.5),)]; s.text(.4, 0, "0087, 2087", INK, 11, "start", 0, -6); s.dot(3.6, -1.4, "landing -1.40", dx=-20, dy=-7)
x = 6.; [s.rect(x + .33 * i, -.179 * (i + 1) + .0, x + .33 * i + .4, -.179 * (i + 1) - .18, STONE) for i in range(7)]; s.rect(x + 2.75, -1.25, x + 5.75, -1.35, WOOD); [s.rect(x + q, -1.35, x + q + .2, -4.6, "#8a6a42") for q in (3., 5.3)]; s.text(x, 0, "1587 + 1581", INK, 11, "start", 0, -6); s.dot(x + 2.68, -1.25, "both at -1.25", dx=-4, dy=-7)
x = 13.5; [s.rect(x + .33 * i, -.175 * i, x + 5.14, -.175 * (i + 1), STONE, stroke=SOFT, width=.4) for i in range(14)]; s.rect(x + 4.6, -2.45, x + 5.14, -4, STONE); s.text(x, 0, "1087, takes 6 m of the run", INK, 11, "start", 0, -6); s.dot(x + 5.14, -2.45, "-2.45", dx=6, dy=12)

# --- 7 connection table
s.frame(30, 1240, 1., "7  Connections the tool uses")
T = (("0082, 1582, 2082 (also 1082, 2582, 0621 each in a run of its own)", "[end] - [start]", "every 4 m (1082: 6 m)"), ("1087 GrandLanding", "[start] / [end] - wall [end] / [start]", "takes 6 m of the run, cut 5.14 m into the land"), ("0089, 1589, 2089; 0589 slip pieces", "[lower] - [upper]", "4 m and -0.5 m; 3 m and -0.5 m"), ("0081, 2081; 1081 decks", "[sea] - [shore], [x+] - [x-]", "4 x 4 m; 6 x 6 m"), ("pile bents under a deck", "[deck] - [bent 1], [bent 2]", "never moved in height: weed is painted for the tides"), ("0097 railing on 0081", "[deck edge] - [rail x+1 ... rail sea 2]", "2 m"), ("0581 jetty with PoleBent", "[x+] - [x-], [deck] - [bent]", "3 m"), ("0086 gangway", "[shore] - quay edge or deck [x+], [x-], [sea]; [float] - pontoon [gangway]", "12 m, -1.2 m"), ("2086 gangway", "[quay], [foot] - pontoon [gangway]", "8.8 m, -1.2 m"), ("1086 cargo bridge", "[quay], [wheels] - 1088 [bridge wheels]", "11.6 m, -0.84 m"), ("0586 plank", "[quay], [foot] - 0588 [x-]", "3.7 m, -1.33 m"), ("0088, 1588, 2088 pontoons", "[x+] - [x-]; post 0083 at [guide post 1], [guide post 2]", "4 m; post pivot stays at z = 0"), ("1098 mole, end closed with three walls 0082", "[end] - [start]", "8 m, paved way 3.9 m at quay height"), ("1094 transit shed", "[bay_end] - [bay_start], end wall [bay] - [end_wall_start]", "5 m; the second end wall has no matching point"), ("0094 shed row", "[right neighbour] - [left neighbour]", "4 m"), ("1597, 0097, 1097, 2097, 2597 rails on the quay", "[end] - [start]", "2 m (1097: 3 m)"))
for i, (a, b, c) in enumerate(T):
    y = 1262 + 20 * i; i % 2 == 0 and s.o.append('<rect x="30" y="%d" width="1420" height="20" fill="#f0ebdf"/>' % (y - 14)); [s.o.append('<text x="%d" y="%d" font-size="12" fill="%s">%s</text>' % (x, y, col, html.escape(t))) for x, t, col in ((36, a, INK), (520, b, RED), (1040, c, INK))]
s.save(os.path.join(HERE, "connection_diagram.svg"))
