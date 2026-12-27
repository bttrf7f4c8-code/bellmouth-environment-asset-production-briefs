# Tool K: signs, icons and numbering

52 icons, an alphabet, six kinds of boards and nine quarter tiles, all drawn as plain geometry, plus a program that turns words into finished sign faces. No font file, no downloaded icon, no logo. Everything named here (quarters, lanes, places) is a **working proposal, not canon**.

![style sheet](style_sheet.png)

    python tools/K_wayfinding/sign_maker.py quick --kind way --text "NORTH QUAY" --icon harbour --arrow right --size 1.2x0.26 --out my_signs
    python tools/K_wayfinding/sign_maker.py quick --text MARKET --frame ORRA-1983_MarketArrow_Blank --out my_signs
    python tools/K_wayfinding/sign_maker.py sign tools/K_wayfinding/examples/signs.json --out my_signs
    python tools/K_wayfinding/sign_maker.py icons --out my_icons
    python tools/K_wayfinding/sign_maker.py sheet --out tools/K_wayfinding
    python tools/K_wayfinding/test_wayfinding.py

Python 3 with numpy and Pillow. Letters: A to Z, 0 to 9, space and `- . , : / '`. Everything else is refused, not silently left out.

## What is here

| File | Content |
|---|---|
| `style_sheet.svg`, `.png` | the whole system on one page |
| `icons/svg/` | one editable SVG for each icon |
| `icons/T_BM_WayfindingIcons_M.png`, `icons.csv` | all icons on one 2048 px mask, eight by eight fields, with their UV corners and meaning |
| `examples/` | 14 signs: SVG, colour with alpha, paint mask, data (size, letter height, contrast, reading distance) |
| `examples/street/` | faces on finished signs of Batches 016, 043 and 066 and on a house |
| `frames.csv` | 42 finished signs without words: free field in metres, its middle from the pivot, material, mean colour |
| `glyphs.py`, `sign_maker.py` | the drawings; the program |
| `frame_finder.py`, `street_example.py` | made `frames.csv` and the street (need bpy) |

![street](examples/street/view_street.png)

*Blender picture. The mark above LOW FARMS, the basket, the water cup and the divided disc belong to the finished signs; the words and the small icons are paint made here.*

## Rules

1. **Kind = colour and form together**, so nobody has to tell colours apart: slate blue arrow board = way, green with round corners = open to everybody, cream oval = trade, ochre with cut corners = take care, clay red = closed, plain stone or wood = land.
2. Icon before word. One row, one place, four rows at most. The arrow stands on the side it points to.
3. **Quarters** have a number from 1 to 9, the same number of notches in the lower edge of the tile, and only then a colour.
4. **Address** = quarter, lane, house: `3 / LANE 12 / 7`. Lanes are counted from the harbour uphill, even lanes run towards the sun, odd lanes across it. Houses count from the lower end of the lane, odd numbers on the sunward side, even numbers on the shaded side. A house built in between gets a letter: 7A.
5. **Directions.** The sun never moves, so people can say *sunward* and *leeward* everywhere. Both have an icon. North, south, east and west stay on maps.
6. **Time.** It never gets dark, so nobody knows by looking out of the window who is asleep. `shift_bell` marks a bell and its hours, `quiet` (closed shutters) marks lanes where people sleep now.
7. Never used: cross, crescent, five- or six-pointed star, wheel with eight spokes, hooked cross, hand with an eye. The clinic has a leaf. All 52 icons were looked at with this in mind; if one still reminds you of something real, tell me and I redraw it.

The emblem in the concept pictures (circle with lines) is not used. I do not know what it stands for.

## Can it be read?

| Test | Result |
|---|---|
| Contrast writing to board, in low sun and in cool shadow | 4.5 to 8.6 on the six boards; from 3.0 on the finished signs, weakest on bare wood |
| The same for three forms of colour blindness (Machado 2009) | above 4 on all six boards |
| Icons at 28 pixels | no two share more than 62 % of their area |
| Distance | a capital of 10 cm is 12 pixels high at 11 m (2560 wide) or 14 m (3440 wide), field of view 90 degrees. Each sign's own number is in its `.json` |

Contrast is calculated from the colours. Exposure, fog and texture filtering of the game change it, so look at the signs in Unreal.

## Into Unreal

Not tried there.

* `_BC.png`: sRGB, alpha = where paint is. `_M.png`: linear mask of the writing alone, for raised or gilded letters or a tint of your own.
* **On a finished sign** (`frame`): a plane of the size `size_m`, placed at `place_in_frame.unreal_cm` from the pivot of the sign, facing its front (+Y in Unreal). It stands 2 mm before the board. Masked material, no shadow, no collision. A decal works too.
* **A free board** (`size`): the same plane on a wall or on any board of that size. The form is in the alpha.
* Compression: BC7 with alpha for `_BC`, grayscale for `_M`. All sides are multiples of 4.

## Limits

* One line style and only capitals. Other alphabets need drawings first.
* 36 of the 78 signs without words are not in `frames.csv`: free-standing letters, separate blocks, curved or rough stone. Use the raised letters of Batches 016, 043 and 066 there.
* The field of a tilted board is the largest *upright* rectangle on it, so it is smaller than the board.
