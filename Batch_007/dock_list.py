"""Parts that hung in the air: piece -> [(middle of the part, what to do)]; see orra_dock.py."""
PARTS = {
    "OakSapling": [   # ORRA-0163: every loose twig back onto its branch
        ((0.156, 0.168, 2.283), "by", (.0008, -.0148, -.0105)),   # limb with its leaves, 17 mm at its foot
        ((0.144, 0.142, 2.261), "to"),
        ((0.135, 0.020, 2.412), "to"),
        ((0.252, -0.247, 1.413), "by", (-.0075, -.0047, -.0083)),
        ((0.300, -0.177, 2.178), "by", (-.0145, -.0019, .0035)),
        ((0.528, 0.003, 1.886), "by", (-.0077, .0137, .0007)),
        ((-0.302, -0.032, 2.179), "by", (.0170, -.0110, .0027)),
        ((-0.412, -0.302, 1.509), "by", (.0006, .0084, -.0030)),
        ((-0.079, -0.377, 1.324), "by", (-.0029, .0023, .0040)),
        ((0.118, -0.030, 1.111), "by", (.0003, .0095, -.0022)),
        ((0.177, -0.547, 1.606), "by", (-.0029, .0056, .0015)),
        ((0.149, -0.410, 1.532), "by", (-.0040, .0009, .0065)),
    ],
    "SpinyShrub": [   # ORRA-0195
        ((-0.355, 0.453, 0.398), "to"),   # 45 cm BarkFissured, 13 mm
        ((0.265, -0.492, 0.218), "to"),   # 26 cm BarkFissured, 12 mm
        ((0.312, -0.235, 0.685), "to"),   # 26 cm BarkFissured, 9 mm
        ((0.385, -0.328, 0.326), "to"),   # 21 cm BarkFissured, 18 mm
        ((-0.237, 0.545, 0.542), "to"),   # 20 cm BarkFissured, 17 mm
        ((0.075, 0.482, 0.582), "to"),   # 17 cm BarkFissured, 17 mm
        ((0.557, 0.284, 0.350), "to"),   # 12 cm BarkFissured, 12 mm
        ((-0.036, -0.112, 0.973), "to"),   # 12 cm BarkFissured, 17 mm
        ((0.312, 0.491, 0.615), "to"),   # 12 cm BarkFissured, 16 mm
        ((-0.106, -0.555, 0.334), "to"),   # 11 cm BarkFissured, 15 mm
        ((-0.509, -0.199, 0.250), "to"),   # 11 cm BarkFissured, 9 mm
        ((0.112, -0.501, 0.731), "to"),   # 11 cm BarkFissured, 26 mm
        ((-0.574, -0.045, 0.806), "to"),   # 11 cm BarkFissured, 32 mm
        ((-0.392, -0.385, 0.415), "to"),   # 10 cm BarkFissured, 22 mm
        ((-0.162, 0.079, 0.755), "to"),   # 10 cm BarkFissured, 17 mm
        ((-0.152, -0.119, 0.155), "to"),   # 10 cm BarkFissured, 28 mm
        ((0.364, -0.465, 0.523), "to"),   # 10 cm BarkFissured, 9 mm
        ((-0.291, -0.072, 0.396), "to"),   # 9 cm BarkFissured, 9 mm
        ((-0.600, -0.060, 0.800), "to"),   # second step: the twigs that met another loose twig first
        ((-0.350, 0.520, 0.390), "to"),   # second step: the twigs that met another loose twig first
        ((-0.170, 0.100, 0.780), "to"),   # second step: the twigs that met another loose twig first
        ((0.100, -0.470, 0.740), "to"),   # second step: the twigs that met another loose twig first
        ((0.400, -0.340, 0.330), "to"),   # second step: the twigs that met another loose twig first
    ],
    "TwigScatter": [   # ORRA-0199
        ((0.450, 0.118, 0.039), "to"),   # 40 cm BarkFissured, 11 mm
        ((-0.428, -0.277, 0.036), "to"),   # 36 cm BarkFissured, 27 mm
        ((-0.115, -0.370, 0.035), "to"),   # 15 cm BarkFissured, 31 mm
    ],
}
