"""Parts that hung in the air: piece -> [(middle of the part, what to do)]; see orra_dock.py."""
PARTS = {
    "SolarWaterFrame": [   # ORRA-0254
        ((-0.699, -0.001, 0.300), "to"),   # 150 cm TimberWeathered, 24 mm
    ],
    "CastIronRange": [   # ORRA-0281
        ((-0.610, 0.320, 1.160), "up"),   # scroll under the plate rack, 9 mm
        ((0.610, 0.320, 1.160), "up"),   # the same on the other side
    ],
}
