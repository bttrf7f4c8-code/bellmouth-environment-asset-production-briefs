# Batch_046 - Harbour: tide-worn, repaired and quiet-inlet versions

Catalog rows **ORRA-1581 to 1600** (variant V4, tidal or damp abrasion), **ORRA-2081 to 2100** (V5, older and repaired) and **ORRA-2581 to 2600** (V6, sheltered inlet): 60 assets and 1 companion piece.
They belong to the harbour sets `ORRA-0081` to `0100` (Batch_004) and `ORRA-0581` to `0600`, `1081` to `1100` (Batch_021).

**The three versions are three designs, not one mesh in three paints.** The worn set is built for the tide (a landing that floods, a store on piles, a scrubbing grid). The repaired set shows what broke and what replaced it
(spliced piles, a wheelhouse used as a shelter, a derrick with a lengthened jib). The inlet set is small and calm (boathouse, water steps, log boom, lookout in the reeds).

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Harbour datum (same as Batch_004 and Batch_021)
* z = 0 is the quay or bank level. High water -0.9, mean water **-1.6**, low water -2.4, sea bed reference -4.0. The quiet inlet is shallower: bed at **-2.6**.
* Floating pieces (`1588`, `2088`, `2588`, `2598`) have z = 0 at the waterline: place them at z = -1.6.
* Weed, barnacles and wet bands are placed for these levels. Move tidal pieces sideways, not up or down.

## How the pieces fit
* Straight runs start at x = 0 and go along +X. Water is on -Y, land on +Y (Unreal: water on +Y). Gangways, stairs and slipways fall along +X.
* **Quay walls** `1582` and `2082` have the length, height and end pattern of `0082`: mix all three. The dry-stone bank `2582` is lower and leans back; it does not join them.
* **Half-tide landing** `1581` (deck at -1.25): reach it by the wall steps `1587` (their foot is at x = 2.68) or by the splash gangway `1586` (foot at x = 7.79). It is 0.35 m under water at high tide.
* **Patched wharf** `2081` repeats every 4 m like `0081`; put one `SplicedBent` at `bent 1` and `bent 2` of each deck.
* **Trussed gangway** `2086`: foot on a pontoon at mean water (deck at -1.2). `1588` and `2088` take the place of `0088`, with the same guide collars.
* **Slipways** `1589` and `2089`: next piece at (4, 0, -0.5), like `0089`. **Garden slip** `2589`: next piece at (3, 0, -0.5), like `0589`.
* **Rowing-boat berth** `2588`: two rings slide on posts `2583`; the open side is +X.
* **Boathouse** `2594`: back wall at y = 0 on the bank, 6.3 m out over the water. Leave a gap of 4.6 m in the bank wall.
* **Railings** `1597`, `2097`, `2597`: 2 m modules, posts at 0.5 and 1.5 m.
* **Breach** `1598` and **crib** `2098`: `1598` has the section of `0098` at both ends. Push neighbours 0.3 to 0.6 m into it.
* **Log boom** `2598`: next piece at (6, 0, 0); its chain reaches the eyes of the next one.
* **Net lean-to** `2591` needs a wall behind it. The sheer legs `1593` stand with their feet in the water: hook 3.5 m in front of the quay face.
