"""Parts that hung in the air: piece -> [(middle of the part, what to do)]; see orra_dock.py."""
PARTS = {
    "FieldGateLeaf": [   # ORRA-0215
        ((0.316, 0.036, 0.370), "to"),   # 61 cm CastIron, 9 mm
        ((0.000, 0.000, 0.370), "to"),   # 9 cm CastIron, 14 mm
        ((0.000, 0.000, 1.110), "to"),   # 9 cm CastIron, 14 mm
    ],
    "ToolShelter": [   # ORRA-0218
        ((0.305, 0.170, 0.782), "along", (0,1,0)),   # 151 cm TimberWeathered, 44 mm
        ((0.981, 0.214, 0.688), "along", (0,1,0)),   # 138 cm TimberWeathered, 32 mm
        ((-0.779, 0.242, 0.568), "along", (0,1,0)),   # 113 cm CastIron, 139 mm
    ],
    "WroughtStreetLamp": [   # ORRA-0261
        ((0.001, -0.662, 3.242), "to"),   # 11 cm CastIron, 12 mm
    ],
    "PublicTimberBench": [   # ORRA-0268
        ((-0.721, 0.083, 0.233), "to"),   # 15 cm CastIron, 12 mm
        ((0.719, 0.083, 0.233), "to"),   # 15 cm CastIron, 12 mm
    ],
    "CoveredWaitingBench": [   # ORRA-0270
        ((0.000, 0.505, 0.660), "to"),   # 250 cm TimberWeathered, 23 mm
    ],
    "CityNoticeboard": [   # ORRA-0275
        ((-0.000, 0.000, 2.212), "to"),   # 206 cm TimberWeathered, 11 mm
    ],
    "DirectionalSignpost": [   # ORRA-0276
        ((0.353, -0.034, 2.600), "to"),   # 105 cm PaintSlateBlue, 14 mm
    ],
    "ShiftBellHousing": [   # ORRA-0280
        ((0.000, 0.000, 2.769), "down"),   # 185 cm HarborCopperPatina, 45 mm
    ],
}
