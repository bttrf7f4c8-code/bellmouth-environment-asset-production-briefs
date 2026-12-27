"""Raised lettering and line pictograms for signs. The alphabet is drawn here, stroke by stroke; no font file is used.

    word(b, "NORTH QUAY", (x, y, z), .12, seed, mat)      # centre of the line, height of the capitals in metres
Letters A-Z, digits 0-9, space, hyphen and full stop. pict() draws the pictograms that go with them in the same line width."""
import math
import numpy as np
import orra_core as core
from orra_core import *
from orra_flora import *
from orra_props import *
from orra_props import unit
from orra_fittings import *
from orra_textiles import *

def _a(cx, cy, rx, ry, d0, d1, n=None): t = np.radians(np.linspace(d0, d1, n or max(5, int(abs(d1 - d0) / 17)))); return [(cx + rx * math.cos(q), cy + ry * math.sin(q)) for q in t]
_St = lambda x=0.: [(x, 0), (x, 1)]
FONT = {  # letter: (width, strokes); cap height 1, stroke centre lines
    "A": (.74, [[(0, 0), (.37, 1)], [(.74, 0), (.37, 1)], [(.14, .31), (.60, .31)]]), "B": (.56, [_St(), [(0, 1), (.20, 1)] + _a(.24, .765, .24, .235, 90, -90) + [(0, .53)], [(.20, .53)] + _a(.27, .265, .29, .265, 90, -90) + [(0, 0)]]),
    "C": (.74, [_a(.42, .5, .42, .5, 48, 312)]), "D": (.70, [_St(), [(0, 1), (.16, 1)] + _a(.20, .5, .50, .5, 90, -90) + [(0, 0)]]), "E": (.50, [_St(), [(0, 1), (.50, 1)], [(0, .53), (.42, .53)], [(0, 0), (.52, 0)]]), "F": (.50, [_St(), [(0, 1), (.50, 1)], [(0, .51), (.42, .51)]]),
    "G": (.76, [_a(.42, .5, .42, .5, 48, 318), [(.735, .17), (.735, .45)], [(.46, .45), (.76, .45)]]), "H": (.68, [_St(), _St(.68), [(0, .53), (.68, .53)]]), "I": (0., [_St()]), "J": (.38, [[(.38, 1), (.38, .30)] + _a(.17, .24, .21, .24, 0, -140)]), "K": (.60, [_St(), [(.57, 1), (0, .40)], [(.17, .57), (.62, 0)]]), "L": (.48, [_St(), [(0, 0), (.50, 0)]]),
    "M": (.90, [[(.0, 0), (.08, 1)], [(.08, 1), (.45, .22)], [(.45, .22), (.82, 1)], [(.90, 0), (.82, 1)]]), "N": (.70, [_St(), [(0, 1), (.70, 0)], _St(.70)]), "O": (.88, [_a(.44, .5, .44, .5, 90, 450, 26)]), "P": (.54, [_St(), [(0, 1), (.22, 1)] + _a(.26, .735, .28, .265, 90, -90) + [(0, .47)]]),
    "Q": (.88, [_a(.44, .5, .44, .5, 90, 450, 26), [(.50, .24), (.90, -.08)]]), "R": (.60, [_St(), [(0, 1), (.22, 1)] + _a(.26, .74, .27, .26, 90, -90) + [(0, .48)], [(.22, .48), (.62, 0)]]), "S": (.54, [_a(.28, .745, .24, .255, 42, 268) + _a(.26, .255, .28, .255, 86, -140)[1:]]), "T": (.70, [[(0, 1), (.70, 1)], _St(.35)]),
    "U": (.68, [[(0, 1), (0, .34)] + _a(.34, .33, .34, .33, 188, 352) + [(.68, .34), (.68, 1)]]), "V": (.74, [[(0, 1), (.37, 0)], [(.74, 1), (.37, 0)]]), "W": (1.08, [[(0, 1), (.26, 0)], [(.26, 0), (.54, .86)], [(.54, .86), (.82, 0)], [(1.08, 1), (.82, 0)]]), "X": (.68, [[(0, 0), (.66, 1)], [(.02, 1), (.68, 0)]]), "Y": (.70, [[(0, 1), (.35, .46)], [(.70, 1), (.35, .46)], [(.35, .46), (.35, 0)]]), "Z": (.62, [[(.02, 1), (.60, 1)], [(.60, 1), (0, 0)], [(0, 0), (.63, 0)]]),
    "0": (.60, [_a(.30, .5, .30, .5, 90, 450, 24)]), "1": (.26, [[(0, .80), (.25, 1)], [(.25, 1), (.25, 0)]]), "2": (.58, [_a(.28, .72, .27, .28, 165, -38) + [(0, 0)], [(0, 0), (.60, 0)]]), "3": (.55, [_a(.26, .755, .25, .245, 140, -90), _a(.26, .265, .29, .265, 90, -140)]), "4": (.62, [[(.46, 1), (0, .28)], [(0, .28), (.64, .28)], [(.46, 1), (.46, 0)]]),
    "5": (.55, [[(.08, 1), (.50, 1)], [(.08, 1), (.05, .56)], _a(.24, .32, .31, .32, 126, -140)]), "6": (.58, [_a(.29, .30, .29, .30, 90, 450, 24), [(.46, 1)] + _a(.44, .30, .44, .54, 130, 180, 6) + _a(.29, .30, .29, .30, 196, 228, 3)]), "7": (.56, [[(0, 1), (.57, 1)], [(.57, 1), (.18, 0)]]), "8": (.56, [_a(.28, .755, .235, .245, -90, 270, 20), _a(.28, .265, .28, .265, 90, 450, 22)]), "9": (.58, [_a(.29, .70, .29, .30, 90, 450, 24), [(.15, 0)] + _a(.12, .70, .46, .56, -48, 0, 7) + _a(.29, .70, .29, .30, 16, 48, 3)]),
    "-": (.30, [[(0, .44), (.30, .44)]]), ".": (.0, [[(0, .0), (0, .05)]]), " ": (.30, [])}
KERN = {"AT": -.16, "TA": -.16, "LT": -.16, "AV": -.16, "VA": -.16, "LY": -.18, "AY": -.16, "YA": -.16, "TO": -.06, "OT": -.05, "RY": -.08, "RA": .02, "PA": -.12, "FA": -.12, "LO": -.05, "AC": -.05, "AO": -.05, "RT": -.05, "KE": -.02, "CL": .02, "WA": -.12, "AW": -.12, "XI": 0.}
W_, TRACK = .135, .205

def raised(b, M, pts, w, t, seed, mat, flare=0., k=8, lift=0., tail=False):
    """One stroke on a plane. M: function (n x 2) -> n x 3 and the outward normal. Width w, height t, ends flared by `flare`."""
    P, n = M; p = A(pts, float); d = np.linalg.norm(np.diff(p, axis=0), axis=1); s = np.r_[0, np.cumsum(d)]
    if len(p) == 2: q = np.array([0, .10, .28, .72, .90, 1.]) if flare else np.array([0, 1.]); p = p[0] + (p[1] - p[0]) * q[:, None]; s = q * s[-1]
    L = s[-1]; ww = w * (1 + flare * (np.exp(-(s / (w * 1.1)) ** 2) + np.exp(-((L - s) / (w * 1.1)) ** 2))); q3 = P(p) + n * lift; T = np.gradient(q3, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]
    if tail: ww = w * (1 + flare * np.exp(-(s / (w * 1.1)) ** 2)) * (1 - .4 * np.clip((s - L + 1.7 * w) / (1.7 * w), 0, 1))          # the tail of 6 and 9 runs out inside the ring
    if len(p) > 3 and np.linalg.norm(p[0] - p[-1]) < 1e-6 and T[0] @ T[-1] > .8: T[0] = T[-1] = unit(T[0] + T[-1]); ww = ww * 0 + w          # closed round letter: both ends meet without a notch
    return sweep(b, q3, np.cross(n, T), np.repeat(n[None], len(p), 0), ww, t, mat, seed, k, 5., .22)
def plane(c, n=(0, -1, 0), s=1., tilt=0.):
    """Drawing plane at c: x to the reader's right, y up, scaled by s."""
    n = unit(n); u = Z if abs(n[2]) < .9 else Y; e = unit(np.cross(u, n)); u = np.cross(n, e); e, u = e * math.cos(tilt) + u * math.sin(tilt), u * math.cos(tilt) - e * math.sin(tilt); c = A(c, float); return (lambda p: c + (A(p, float) * s) @ np.stack([e, u])), n
def layout(text, track=TRACK):
    x = 0.; out = []; prev = ""
    for ch in text.upper(): x += KERN.get(prev + ch, 0.) if prev else 0.; out.append((ch, x)); x += FONT[ch][0] + track; prev = ch
    return out, x - track
def word_width(text, h, track=TRACK): return (layout(text, track)[1] + W_) * h
def word(b, text, c, h, seed, mat=BRASS, n=(0, -1, 0), t=None, w=W_, track=TRACK, fit=None, flare=.28, tilt=0., k=8):
    """Raised capitals, centred on c. h = cap height in metres; fit = greatest length, the word is made smaller to keep to it."""
    pl, W = layout(text, track)
    if fit and (W + w) * h > fit: h = fit / (W + w)
    t = t or h * .075; M = plane(c, n, h, tilt); q = PBuf()
    for i, (ch, x) in enumerate(pl):
        for j, st in enumerate(FONT[ch][1]): p = A(st, float) + [x - W / 2, -.5]; raised(q, M, p * [1, 1], w * h, t, key_seed(seed, i, j), mat, flare, k, .25 * t + .00025 * (j % 3), ch in "69" and j == 1)   # strokes that cross never share a face
    b.merge(q); return h

def pict(b, kind, c, s, seed, mat=BRASS, n=(0, -1, 0), w=.075, t=None, tilt=0.):
    """Line pictograms of our own, about s wide and high, same look as the letters."""
    M = plane(c, n, s, tilt); t = t or s * .05; j = [0]; q = PBuf(); wv = lambda y0, x0, x1, a=.045, f=2.2: [(x, y0 + a * math.sin((x - x0) * f * 2 * math.pi)) for x in np.linspace(x0, x1, max(9, int((x1 - x0) * 26)))]
    def S(*pts, w_=w): j[0] += 1; raised(q, M, pts, w_ * s, t, key_seed(seed, j[0]), mat, .10, 8, .25 * t + .00025 * (j[0] % 4))
    def C(pts): [S(a, b_) for a, b_ in zip(pts, pts[1:] + pts[:1])]
    def F(pts): j[0] += 1; P, nn = M; e = unit(P([(1, 0)]) - P([(0, 0)])).ravel(); u = np.cross(nn, e); prism(q, A(pts, float) * s, (P([(0, 0)])[0] + nn * (.55 * t + .00025 * (j[0] % 4)), np.stack([e, u, nn], 1)), t, mat, key_seed(seed, j[0]))
    ci = lambda x, y, r, m=22, d0=90, d1=450, ry=None: _a(x, y, r, ry or r, d0, d1, m)
    if kind == "arrow": S((-.50, 0), (.46, 0)); S((.18, .27), (.49, 0)); S((.18, -.27), (.49, 0))
    if kind == "basket":
        S((-.44, .08), (.44, .08)); S((-.40, .08), (-.27, -.42)); S((.40, .08), (.27, -.42)); S((-.27, -.42), (.27, -.42)); S(*_a(0, .08, .33, .40, 180, 0, 12)); S((-.35, -.17), (.35, -.17), w_=w * .7); [S((x, .05), (x * .72, -.40), w_=w * .7) for x in (-.14, .14)]
    if kind == "bridge": S((-.50, .20), (.50, .20)); S(*_a(0, -.22, .38, .36, 180, 0, 14)); [S((x, .20), (x, .40)) for x in (-.40, 0, .40)]; S((-.44, .40), (.44, .40), w_=w * .7); S(*wv(-.36, -.50, .50))
    if kind == "barley":
        S((0, -.50), (.0, .30)); S(*_a(0, .37, .055, .11, 90, 450, 10), w_=w * .8)
        for i in range(4): y = -.10 + i * .125; [S((d * .035, y), (d * .15, y + .07), (d * .20, y + .19)) for d in (-1, 1)]
        [S((d * .05, -.32), (d * .22, -.22), (d * .34, -.26), w_=w * .8) for d in (-1, 1)]
    if kind == "peak": S((-.50, -.36), (-.10, .40)); S((-.10, .40), (.12, -.02)); S((.02, -.20), (.24, .14)); S((.24, .14), (.50, -.36)); S((-.50, -.36), (.50, -.36)); S((-.235, .13), (-.14, .04), (-.06, .14), (.05, .06), w_=w * .8)
    if kind == "ferry": S((-.50, -.06), (.50, -.06)); S((-.50, -.06), (-.36, -.28)); S((-.36, -.28), (.34, -.28)); S((.34, -.28), (.50, -.06)); S((-.30, -.06), (-.30, .16)); S((-.30, .16), (.24, .16)); S((.24, .16), (.24, -.06)); S((.06, .16), (.06, .42), w_=w * 1.5); [S((x, .03), (x, .09), w_=w) for x in (-.16, -.03, .10)]; S(*wv(-.42, -.50, .50))
    if kind == "drop": S(*([(0, .48), (-.13, .22)] + _a(0, -.14, .30, .32, 150, 390, 18) + [(.13, .22), (0, .48)])); S(*_a(0, -.14, .15, .17, 200, 270, 6), w_=w * .8)
    if kind == "cup": S((-.30, .12), (.30, .12)); S((-.30, .12), (-.20, -.40)); S((.30, .12), (.20, -.40)); S((-.20, -.40), (.20, -.40)); S((0, .46), (-.055, .33), (0, .27), (.055, .33), (0, .46), w_=w * .8)
    if kind == "book": S((0, -.30), (0, .24)); [(S((0, .24), (d * .20, .34), (d * .48, .28)), S((0, -.30), (d * .20, -.20), (d * .48, -.26)), S((d * .48, -.26), (d * .48, .28)), S((d * .12, .10), (d * .26, .15), (d * .38, .13), w_=w * .7), S((d * .12, -.06), (d * .26, -.01), (d * .38, -.03), w_=w * .7)) for d in (-1, 1)]
    if kind == "leaf": p = [(-.24, -.26), (-.27, .02), (-.12, .27), (.16, .40), (.40, .42)]; S(*p); S(*[(y, x) for x, y in p]); S((-.44, -.46), (.22, .24)); [S((a - .0, a), (a + .02, a + .19), w_=w * .7) or S((a, a), (a + .19, a + .02), w_=w * .7) for a in (-.10, .06)]
    if kind == "wrench": S((-.30, -.36), (.10, .10), w_=w * 1.5); S(*_a(.24, .24, .17, .17, -20, 290, 16), w_=w * 1.3)
    if kind == "bell": S((-.34, -.24), (.34, -.24)); S(*([(-.28, -.24), (-.22, .02)] + _a(0, .14, .20, .22, 180, 0, 10) + [(.22, .02), (.28, -.24)])); S((0, .36), (0, .48)); S(*_a(0, -.36, .07, .07, 90, 450, 10))
    if kind == "house": S((-.32, .06), (-.32, -.42)); S((.32, .06), (.32, -.42)); S((-.32, -.42), (.32, -.42)); S((-.48, -.02), (0, .42)); S((.48, -.02), (0, .42)); S((-.08, -.42), (-.08, -.12)); S((.08, -.42), (.08, -.12)); S((-.08, -.12), (.08, -.12))
    if kind == "fish": S(*_a(.08, 0, .38, .20, 155, -155, 18)); S((-.264, .085), (-.50, -.20)); S((-.264, -.085), (-.50, .20)); S(*_a(.24, .05, .03, .03, 90, 450, 8), w_=w * .8)
    if kind == "wave": [S(*wv(y, -.50, .50, .055)) for y in (-.24, 0, .24)]
    if kind == "meridian": S(*ci(0, 0, .42, 26)); S((0, .50), (0, -.50)); F([(0, -.36)] + [(.36 * math.cos(a), .36 * math.sin(a)) for a in np.radians(np.linspace(-90, 90, 13))]); [S((-.12 - i * .10, .30 - i * .075), (-.12 - i * .10, -.30 + i * .075), w_=w * .55) for i in range(3)]
    if kind == "noentry": S(*ci(0, 0, .42, 26)); S((-.24, 0), (.24, 0), w_=w * 2.2)
    if kind == "plot": [S(a, b_) for a, b_ in (((-.40, -.30), (.24, -.40)), ((.24, -.40), (.42, .20)), ((.42, .20), (-.26, .34)), ((-.26, .34), (-.40, -.30)))]; [S(*_a(x, y, .05, .05, 90, 450, 8)) for x, y in ((-.40, -.30), (.24, -.40), (.42, .20), (-.26, .34))]
    if kind == "boat": S((-.46, -.16), (.46, -.16)); S((-.46, -.16), (-.28, -.36)); S((-.28, -.36), (.28, -.36)); S((.28, -.36), (.46, -.16)); S((0, -.16), (0, .46)); S((.0, .42), (.34, -.06)); S((.34, -.06), (0, -.06)); S((-.04, .30), (-.26, -.06)); S((-.26, -.06), (-.04, -.06))
    return b.merge(q)
