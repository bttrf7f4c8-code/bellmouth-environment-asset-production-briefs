"""Parts that hung in the air: piece -> [(middle of the part, what to do)]; see orra_dock.py."""
PARTS = {
    "SwitchbackLanding_Light": [   # ORRA-0119
        ((3.956, -1.792, 0.306), "out"),   # pebble of 1.6 cm, 16 cm above the ground
        ((3.310, 0.070, 0.720), "down"),   # pebble, 12 mm
        ((3.010, 0.090, 0.730), "down"),   # pebble, 15 mm
    ],
}
