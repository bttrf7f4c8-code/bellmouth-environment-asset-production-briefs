# Hollow check: can one look into a mesh from outside?

`python tools/hollow_check/hollow_check.py Batch_0NN [name part ...] [--limit .3] [--view out.jpg]`

Reads the finished FBX files and looks at each piece from 48 directions above the horizon. If a view ray meets the back of a face first, there is a hole, an open end or a face that is turned round. Unreal does not draw such faces, so the player looks through the surface. Read only; about 5 to 15 seconds per piece.

`orient_check.py` compares whole parts and can miss a narrow turned band, for example the rim of a broken pot. This check finds those. It does not decide what is a fault. A hit is correct for:

* flat pieces that are seen from one side only: decals, mosaics, water sheets, soil and terrain surfaces, cliff backs;
* pieces that stand against a wall or continue in the next module: chimney flues, wall stairs, pipe ends, the back of a wall panel;
* single leaves, reeds and grass blades.

Look at the picture of `--view` (back faces in red) before changing anything. Under 0.1 % is rounding at edges.

## Open ends

`python tools/hollow_check/open_ends.py Batch_0NN [name part ...] [--area 30]`

Finds cut ends without a closing face at the outer edge of a piece, for example a stone that runs to the module line and is open there. `hollow_check.py` misses these when they are small compared with the piece. Between two joined pieces they are hidden, at the free end of a row one looks into the stone. Pipes are listed too, because their ends are open on purpose; the same goes for pieces that continue into the ground or a wall. Look before changing anything. It takes well under a second for most pieces.
