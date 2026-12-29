"""Parts that hung in the air: piece -> [(middle of the part, what to do)]; see orra_dock.py."""
PARTS = {
    "CooperativeSignboard": [   # ORRA-0482
        ((0.000, -0.074, 0.321), "down"),   # 312 cm HarborCopperPatina, 13 mm
    ],
    "CooperativeSignboard_Blank": [   # ORRA-0482
        ((0.000, -0.074, 0.321), "down"),   # 312 cm HarborCopperPatina, 24 mm
    ],
    "MarketDirectionSign": [   # ORRA-0483
        ((0.148, 0.001, 2.342), "up"),   # 19 cm CastIron, 17 mm
    ],
    "MarketDirectionSign_Blank": [   # ORRA-0483
        ((0.148, 0.001, 2.342), "up"),   # 19 cm CastIron, 17 mm
    ],
    "MountainTrailMarker": [   # ORRA-0486
        ((0.292, -0.068, 1.717), "along", (0,1,0)),   # 81 cm KitchenTimber, 37 mm
    ],
    "MountainTrailMarker_Blank": [   # ORRA-0486
        ((0.292, -0.068, 1.717), "along", (0,1,0)),   # 81 cm KitchenTimber, 32 mm
    ],
    "LibrarySign": [   # ORRA-0493
        ((0.000, -0.110, 0.370), "up"),   # scroll under the arm, 20 mm
    ],
    "LibrarySign_Blank": [   # ORRA-0493
        ((0.000, -0.110, 0.370), "up"),   # scroll under the arm, 20 mm
    ],
}
