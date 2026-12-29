"""Parts that hung in the air: piece -> [(middle of the part, what to do)]; see orra_dock.py."""
PARTS = {
    "SkyMosaic": [   # ORRA-0442
        ((-1.046, -0.045, 1.675), "down"),   # 26 cm OldLimestone, 12 mm
    ],
    "HouseShell": [   # ORRA-0445
        ((1.400, -0.624, 0.347), "down"),   # 260 cm TimberWeathered, 16 mm
    ],
    "InstrumentCasing": [   # ORRA-0449
        ((0.143, 0.000, 1.847), "down"),   # 79 cm HarborCopperPatina, 17 mm
    ],
    "ObservatoryDome": [   # ORRA-0453
        ((-1.250, 1.000, 0.117), "down"),   # 143 cm HarborCopperPatina, 16 mm
    ],
    "SolarCollector": [   # ORRA-0448
        ((-1.700, -0.557, 0.554), "to"),   # 21 cm CastIron, 11 mm
    ],
    "UndergroundEntrance": [   # ORRA-0450
        ((-0.964, -1.070, 1.120), "to"),   # 235 cm CastIron, 10 mm
        ((2.452, -0.490, 1.075), "to"),   # 179 cm BarkFissured, 10 mm
    ],
    "SealedArchiveDoor": [   # ORRA-0455
        ((0.001, -0.206, 2.245), "both"),   # 170 cm CastIron, 13 mm
    ],
    "SignalTower": [   # ORRA-0454
        ((1.253, -1.009, 4.180), "down"),   # 221 cm SignPaintGreen, 18 mm
    ],
}
