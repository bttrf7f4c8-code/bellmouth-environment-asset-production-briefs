"""Parts that hung in the air: piece -> [(middle of the part, what to do)]; see orra_dock.py."""
PARTS = {
    "SchoolDesk": [   # ORRA-0341
        ((-0.495, 0.098, 0.122), "to"),   # 11 cm CastIron, 30 mm
        ((0.495, 0.098, 0.122), "to"),   # 11 cm CastIron, 30 mm
    ],
    "SchoolBell": [   # ORRA-0346
        ((0.000, -0.518, 0.431), "to"),   # 10 cm BrassAged, 14 mm
    ],
    "ClinicCounter": [   # ORRA-0351
        ((0.064, 0.111, 0.706), "down"),   # 77 cm NoticePaper, 10 mm
        ((-0.700, 0.060, 0.627), "down"),   # 35 cm WoolBlanket, 12 mm
        ((-0.900, 0.060, 0.617), "down"),   # 34 cm SailCanvas, 11 mm
        ((-0.480, 0.060, 0.617), "down"),   # 34 cm SailCanvas, 12 mm
    ],
    "ExaminationCot": [   # ORRA-0352
        ((-0.705, 0.258, 0.568), "to"),   # 26 cm CastIron, 18 mm
        ((-0.705, -0.258, 0.568), "to"),   # 26 cm CastIron, 18 mm
    ],
    "LibraryReadingDesk": [   # ORRA-0360
        ((-0.360, 0.000, 1.264), "down"),   # 35 cm GlazedCeramic, 27 mm
        ((0.360, 0.000, 1.264), "down"),   # 35 cm GlazedCeramic, 27 mm
        ((-0.932, -0.000, 0.400), "to"),   # 13 cm KitchenTimber, 19 mm
        ((0.932, 0.000, 0.400), "to"),   # 13 cm KitchenTimber, 19 mm
    ],
    "FruitBasket": [   # ORRA-0364
        ((0.073, -0.075, 0.185), "to"),   # fruit with one leaf, 16 mm
    ],
    "OilJars": [   # ORRA-0369
        ((0.000, -0.050, 0.172), "to"),   # 118 cm KitchenTimber, 10 mm
        ((-0.000, 0.040, 0.172), "to"),   # 118 cm KitchenTimber, 10 mm
        ((0.685, -0.005, 0.261), "up"),   # 32 cm KitchenCopper, 21 mm
    ],
    "ClosedStallCover": [   # ORRA-0379
        ((-0.000, -0.014, 0.869), "to"),   # 281 cm RopeFibre, 15 mm
        ((0.031, -0.646, 1.142), "to"),   # 13 cm KitchenTimber, 12 mm
        ((0.031, -0.646, 1.502), "to"),   # 13 cm KitchenTimber, 14 mm
    ],
}
