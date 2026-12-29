"""Parts that hung in the air: piece -> [(middle of the part, what to do)]; see orra_dock.py."""
PARTS = {
    "ProvisionsStore_Front": [   # ORRA-0062
        ((0.820, -0.182, 0.188), "to"),   # 81 cm TimberWeathered, 24 mm
        ((0.820, -0.077, 0.162), "to"),   # 81 cm TimberWeathered, 24 mm
        ((3.180, -0.392, 0.235), "to"),   # 80 cm TimberWeathered, 14 mm
    ],
    "LeanToStore_2m": [   # ORRA-0239
        ((1.000, -0.037, 2.453), "up"),   # 201 cm TimberWeathered, 14 mm
    ],
}
