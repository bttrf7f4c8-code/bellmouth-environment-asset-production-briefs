"""Parts that hung in the air: piece -> [(middle of the part, what to do)]; see orra_dock.py."""
PARTS = {
    "FreightWagon": [   # ORRA-0402
        ((-0.990, -0.647, 0.832), "to"),   # 9 cm CastIron, 45 mm
        ((-0.990, 0.647, 0.832), "to"),   # 9 cm CastIron, 45 mm
        ((-0.370, -0.647, 0.832), "to"),   # 9 cm CastIron, 45 mm
        ((-0.370, 0.647, 0.832), "to"),   # 9 cm CastIron, 45 mm
        ((0.250, -0.647, 0.832), "to"),   # 9 cm CastIron, 12 mm
        ((0.250, 0.647, 0.832), "to"),   # 9 cm CastIron, 12 mm
    ],
    "Wheelbarrow": [   # ORRA-0403
        ((-0.179, -0.125, 0.647), "to"),   # 6 cm SoilTilled, 10 mm
        ((-0.023, -0.132, 0.662), "to"),   # 6 cm SoilTilled, 11 mm
    ],
    "PassengerFerry": [   # ORRA-0405
        ((5.469, -1.234, 0.929), "along", (0,1,0)),   # 32 cm BrassAged, 10 mm
        ((5.469, 1.234, 0.929), "along", (0,-1,0)),   # 32 cm BrassAged, 10 mm
    ],
    "OarSet": [   # ORRA-0409
        ((0.000, 0.000, 0.160), "down"),   # 160 cm KitchenTimber, 35 mm
    ],
    "TimetableBoard": [   # ORRA-0417
        ((-0.870, 0.000, 2.339), "to"),   # 47 cm KitchenTimber, 16 mm
        ((0.870, 0.000, 2.339), "to"),   # 47 cm KitchenTimber, 17 mm
    ],
    "FreightCarriage": [   # ORRA-0418
        ((-1.340, -0.846, 1.300), "to"),   # 49 cm StovePolish, 10 mm
        ((-1.340, 0.846, 1.300), "to"),   # 49 cm StovePolish, 11 mm
        ((1.500, 0.860, 0.713), "up"),   # 34 cm KitchenTimber, 88 mm
        ((-1.500, -0.860, 0.713), "up"),   # 33 cm KitchenTimber, 88 mm
        ((-1.500, 0.860, 0.713), "up"),   # 33 cm KitchenTimber, 88 mm
        ((1.500, -0.860, 0.713), "up"),   # 33 cm KitchenTimber, 88 mm
        ((-0.401, 0.951, 1.600), "to"),   # 18 cm CastIron, 9 mm
        ((-0.399, -0.951, 1.600), "to"),   # 18 cm CastIron, 9 mm
        ((-1.841, -0.660, 2.400), "to"),   # 15 cm CastIron, 22 mm
        ((1.841, 0.660, 2.400), "to"),   # 15 cm CastIron, 22 mm
    ],
    "TrailWaystation": [   # ORRA-0420
        ((0.450, 0.812, 1.036), "along", (0,1,0)),   # 38 cm RopeFibre, 14 mm
        ((0.564, 0.602, 0.291), "to"),   # 38 cm TimberWeathered, 9 mm
        ((0.239, 0.599, 0.288), "to"),   # 38 cm TimberWeathered, 13 mm
        ((0.000, 0.812, 1.172), "along", (0,1,0)),   # 9 cm KitchenTimber, 16 mm
        ((-0.450, 0.812, 1.172), "along", (0,1,0)),   # 9 cm KitchenTimber, 11 mm
    ],
}
