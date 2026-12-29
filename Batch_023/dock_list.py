"""Parts that hung in the air: piece -> [(middle of the part, what to do)]; see orra_dock.py."""
PARTS = {
    "HousePipe_Elbow90": [   # ORRA-0748
        ((0.100, -0.045, 0.160), "to"),   # 28 cm CopperPipe, 12 mm
    ],
    "HousePipe_StopcockBox": [   # ORRA-0749
        ((0.220, -0.053, 0.102), "to"),   # 45 cm CopperPipe, 12 mm
    ],
    "CupRotor_WallBracket": [   # ORRA-0752
        ((0.000, -0.131, 0.423), "along", (0,1,0)),   # 25 cm IronPaintGreen, 29 mm
        ((0.000, -0.290, 0.410), "along", (0,1,0)),   # 18 cm IronPaintGreen, 29 mm
    ],
    "FlywheelPump_CastHouse": [   # ORRA-1242
        ((0.458, 0.000, 1.240), "to"),   # 41 cm IronPaintGreen, 16 mm
    ],
    "WellHouse_Octagon": [   # ORRA-1243
        ((-0.270, -0.115, 1.460), "to"),   # 67 cm TimberWeathered, 14 mm
    ],
    "MainPipe_SluiceValve": [   # ORRA-1249
        ((0.470, -0.480, 0.400), "to"),   # 11 cm BrassAged, 17 mm
    ],
    "Flume_TrestleBay3m": [   # ORRA-1251
        ((1.875, 0.000, 2.915), "down"),   # 67 cm TimberWeathered, 27 mm
        ((1.126, 0.000, 2.915), "down"),   # 67 cm TimberWeathered, 28 mm
        ((0.374, 0.000, 2.915), "down"),   # 67 cm TimberWeathered, 27 mm
    ],
    "LampStandard_TwinArm": [   # ORRA-1255
        ((-0.184, 0.000, 3.787), "up"),   # 25 cm IronPaintGreen, 31 mm
        ((0.184, 0.000, 3.787), "up"),   # 25 cm IronPaintGreen, 31 mm
    ],
    "SortingStation_ThreeBins": [   # ORRA-1258
        ((0.440, -0.786, 0.520), "to"),   # 37 cm PaintedTimber_Cream, 24 mm
        ((2.000, -0.783, 0.520), "to"),   # 37 cm PaintedTimber_Cream, 21 mm
        ((1.220, -0.783, 0.520), "to"),   # 37 cm PaintedTimber_Cream, 22 mm
    ],
    "SluiceOutfall_TwoGates": [   # ORRA-1259
        ((-1.685, -0.187, 0.118), "along", (0,1,0)),   # 22 cm HarborWeed, 61 mm
        ((1.277, -0.185, 0.752), "along", (0,1,0)),   # 22 cm HarborWeed, 54 mm
        ((1.351, -0.185, 0.757), "along", (0,1,0)),   # 22 cm HarborWeed, 57 mm
        ((1.862, -0.187, 0.764), "along", (0,1,0)),   # 21 cm HarborWeed, 34 mm
        ((-1.814, -0.197, 0.125), "along", (0,1,0)),   # 20 cm HarborWeed, 18 mm
        ((1.809, -0.194, 0.775), "along", (0,1,0)),   # 18 cm HarborWeed, 14 mm
        ((1.503, -0.195, 0.776), "along", (0,1,0)),   # 18 cm HarborWeed, 29 mm
        ((-1.051, -0.185, 0.140), "along", (0,1,0)),   # 18 cm HarborWeed, 59 mm
        ((-0.886, -0.197, 0.140), "along", (0,1,0)),   # 17 cm HarborWeed, 38 mm
        ((1.566, -0.196, 0.781), "along", (0,1,0)),   # 17 cm HarborWeed, 29 mm
        ((-1.504, -0.194, 0.139), "along", (0,1,0)),   # 17 cm HarborWeed, 25 mm
        ((-1.448, -0.198, 0.155), "along", (0,1,0)),   # 15 cm HarborWeed, 25 mm
        ((1.658, -0.192, 0.798), "along", (0,1,0)),   # 13 cm HarborWeed, 61 mm
        ((-1.729, -0.184, 0.160), "along", (0,1,0)),   # 13 cm HarborWeed, 24 mm
        ((0.666, -0.193, 0.801), "along", (0,1,0)),   # 13 cm HarborWeed, 16 mm
        ((-0.632, -0.192, 0.162), "along", (0,1,0)),   # 13 cm HarborWeed, 20 mm
        ((-1.999, -0.185, 0.169), "along", (0,1,0)),   # 12 cm HarborWeed, 25 mm
        ((0.999, -0.192, 0.807), "along", (0,1,0)),   # 12 cm HarborWeed, 61 mm
        ((-0.820, -0.197, 0.172), "along", (0,1,0)),   # 11 cm HarborWeed, 36 mm
        ((-2.075, -0.184, 0.172), "along", (0,1,0)),   # 10 cm HarborWeed, 14 mm
        ((-1.936, -0.198, 0.184), "along", (0,1,0)),   # 9 cm HarborWeed, 25 mm
        ((-0.986, -0.185, 0.180), "along", (0,1,0)),   # 9 cm HarborWeed, 57 mm
        ((0.646, -0.187, 0.821), "along", (0,1,0)),   # 9 cm HarborWeed, 13 mm
        ((-1.768, -0.196, 0.193), "along", (0,1,0)),   # 7 cm HarborWeed, 18 mm
    ],
    "PumpHall_ArchedBay": [   # ORRA-1260
        ((2.000, 6.300, 2.727), "to"),   # 421 cm IronPaintGreen, 11 mm
        ((2.000, -6.300, 2.727), "to"),   # 421 cm IronPaintGreen, 11 mm
        ((2.000, -5.940, 2.300), "down"),   # 401 cm CopperPipe, 15 mm
        ((2.000, 5.940, 2.300), "down"),   # 401 cm CopperPipe, 14 mm
    ],
    "PumpHall_PumpSet": [   # ORRA-1260
        ((-0.795, 0.020, 0.900), "to"),   # 107 cm IronPaintGreen_MainPipe, 10 mm
    ],
    "PumpHall_MainInlet": [   # ORRA-1260
        ((0.000, -0.167, 1.217), "to"),   # 35 cm BrassAged, 52 mm
    ],
    "MainPipe_BlankCover": [   # ORRA-1247
        ((0.120, 0.000, 0.310), "to"),   # lifting eye, 12 mm
    ],
}
