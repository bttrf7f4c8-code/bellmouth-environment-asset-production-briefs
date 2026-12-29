"""Parts that hung in the air: piece -> [(middle of the part, what to do)]; see orra_dock.py."""
PARTS = {
    "BoatCradle_LaunchTrolley": [   # ORRA-0590
        ((0.000, 0.000, 0.473), "to"),   # 21 cm CastIron, 13 mm
    ],
    "NetDryingRack_TwoPost": [   # ORRA-0591
        ((0.000, 0.360, 2.517), "to"),   # 244 cm TimberWeathered, 15 mm
        ((0.000, 0.120, 2.639), "to"),   # 244 cm TimberWeathered, 10 mm
        ((0.000, 0.580, 2.405), "to"),   # 244 cm TimberWeathered, 13 mm
        ((0.000, -0.360, 2.516), "to"),   # 244 cm TimberWeathered, 15 mm
        ((0.000, -0.580, 2.404), "to"),   # 244 cm TimberWeathered, 14 mm
        ((0.000, -0.118, 2.639), "to"),   # 244 cm TimberWeathered, 14 mm
    ],
    "CraneLatticeFrame_DavitJib": [   # ORRA-0593
        ((0.111, -1.236, 2.777), "to"),   # 73 cm IronPaintGreen, 9 mm
        ((-0.101, -1.629, 3.027), "to"),   # 64 cm IronPaintGreen, 9 mm
        ((0.195, 0.300, 1.468), "to"),   # 61 cm CastIron, 16 mm
        ((-0.020, -0.809, 2.292), "to"),   # 49 cm IronPaintGreen, 9 mm
        ((0.020, -0.801, 2.883), "to"),   # 44 cm IronPaintGreen, 9 mm
        ((-0.111, -1.226, 2.859), "to"),   # 38 cm IronPaintGreen, 9 mm
        ((0.101, -1.635, 3.057), "to"),   # 32 cm IronPaintGreen, 9 mm
    ],
    "StorageShed_TackleStore": [   # ORRA-0594
        ((0.000, -0.028, 2.612), "down"),   # 366 cm TimberWeathered, 20 mm
    ],
    "WharfDeck_CargoTrack6m": [   # ORRA-1081
        ((5.840, -5.981, 0.245), "to"),   # 32 cm CastIron, 12 mm
    ],
    "NetDryingRack_DryingHall": [   # ORRA-1091
        ((4.500, 0.000, 4.567), "down"),   # 969 cm TimberWeathered, 49 mm
        ((4.500, -1.870, 3.263), "to"),   # 956 cm TimberWeathered, 18 mm
        ((4.500, 1.870, 3.262), "to"),   # 956 cm TimberWeathered, 16 mm
    ],
    "StorageShed_TransitBay": [   # ORRA-1094
        ((2.500, -0.115, 3.290), "to"),   # 500 cm IronPaintGreen, 62 mm
    ],
    "FerryShelter_IronHall": [   # ORRA-1095
        ((0.000, 0.000, 4.632), "to"),   # 925 cm IronPaintGreen, 15 mm
        ((0.000, 2.018, 1.669), "to"),   # 160 cm PaintedTimber_Cream, 36 mm
        ((-3.000, 0.000, 3.887), "to"),   # 109 cm IronPaintGreen, 15 mm
        ((0.000, 0.000, 3.887), "to"),   # 109 cm IronPaintGreen, 14 mm
        ((3.000, 0.000, 3.887), "to"),   # 109 cm IronPaintGreen, 14 mm
    ],
    "FishCleaningStation_CoveredRow": [   # ORRA-1100
        ((0.000, -1.965, 2.510), "to"),   # 668 cm CopperPatina_Downpipe, 46 mm
        ((0.000, 1.965, 2.510), "to"),   # 668 cm CopperPatina_Downpipe, 46 mm
        ((1.150, 0.000, 1.285), "both"),   # 216 cm CopperPatina_Downpipe, 22 mm
    ],
    "BoatCradle_RailCarriage": [   # ORRA-1090
        ((-3.200, 0.000, 1.221), "down"),   # 39 cm TimberWeathered, 13 mm
    ],
}
