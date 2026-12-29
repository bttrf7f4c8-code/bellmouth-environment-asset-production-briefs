"""Parts that hung in the air: piece -> [(middle of the part, what to do)]; see orra_dock.py."""
PARTS = {
    "BoatCradle": [   # ORRA-0090
        ((-0.001, 0.800, 0.559), "both"),   # 154 cm TimberWeathered, 22 mm
        ((-0.000, -0.800, 0.560), "both"),   # 154 cm TimberWeathered, 21 mm
    ],
    "NetDryingRack": [   # ORRA-0091
        ((-0.000, 0.001, 2.703), "down"),   # 409 cm TimberWeathered, 11 mm
    ],
    "NavigationMarker": [   # ORRA-0096
        ((0.000, -0.147, 2.150), "to"),   # 39 cm CastIron, 19 mm
        ((-0.175, -0.100, 2.030), "to"),   # 8 cm CastIron, 22 mm
        ((0.175, -0.100, 2.030), "to"),   # 8 cm CastIron, 22 mm
        ((0.000, 0.208, 2.030), "to"),   # 8 cm CastIron, 22 mm
    ],
    "ObservationPlatform": [   # ORRA-0099
        ((2.520, 0.000, 3.465), "to"),   # 79 cm HarborTimberBleached, 14 mm
    ],
}
