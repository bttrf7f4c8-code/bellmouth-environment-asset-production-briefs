"""Painted timber with tint mask, dark shutter green."""
import numpy as np
import orra_core as core
from orra_core import finish, fbm, sstep, mix, ramp, blur, register_material
from kit_tint import tint_instance, PAINT
def capture(fn, n):
    """Run a core texture builder but keep its arrays instead of writing PNGs."""
    box = {}; old = core.finish
    core.finish = lambda out, name, size, rgb, H, rough, metal=0., **k: box.update(rgb=np.asarray(rgb, np.float32), H=np.asarray(H, np.float32), rough=np.asarray(rough, np.float32))
    try: fn(None, n)
    finally: core.finish = old
    return box
def tex_paint(out, n=1024):
    """Neutral paint over timber, grain along U. ORM blue = TINT MASK (1 = paint, 0 = bare wood); metallic is always 0."""
    src = capture(core.tex_timber, n); g, fl = src["H"], fbm(n, 90, 90, 2, 361); a = fbm(n, 5, 34, 6, 362, .6); m = np.clip(sstep(-.36, -.24, a + g * .10 + fl * .10), 0, 1)
    rgb = mix(np.clip(src["rgb"] * .92, 0, 1), ramp(np.clip(.5 + .5 * fbm(n, 6, 20, 5, 363) + g * .12, 0, 1), [(0, (.66, .655, .64)), (1, (.84, .835, .82))]), m); H = g * .5 + blur(m, .8) * .8
    finish(out, "PaintedTimber", 1.0, rgb, H, .58 + .26 * (1 - m) + .06 * fl, m, ao_px=(2, 6))
register_material(PAINT, 1., tex_paint)
P_GREEN = tint_instance(PAINT, "DeepGreen", (.095, .150, .118), True)
