# Batch_015 - Vehicles and travel scenery

Twenty families, rows 0401 to 0420: carts, boats, a narrow-gauge station and a trail shelter. All of it is scenery: nothing rolls, floats or steers.

## Rules for this set

* **Pivots.** Carts and buildings: centre at ground level. Boats: centre at the **water line**, so put the pivot on the water surface. Track: start of the centre line at ground level, pieces run along +X.
* **Water inside hulls.** The boats are open and the sea plane will show inside them. Mask the water in Unreal (for example a simple mask volume or a stencil on the hull floor). The meshes do not do this.
* **No engine, no animals, no fuel.** The brief does not say how boats and trains are moved in this world. The ferry's funnel is therefore a separate mesh (`ORRA-0405_PassengerFerry_Funnel`) and there is no engine for the carriage. Use the funnel only if boats in Orra burn fuel.
* **No writing.** The timetable has marks, tick lines and cards without words, because the brief does not say how time is told.
* The ring with sun and waves on the ferry, the cart and the station is our own mark for this travel set. It has no story meaning.

## Track geometry

| Measure | Value |
|---|---|
| Gauge | 0.76 m |
| Rail head above ground | 0.28 m |
| Straight 0413 | 4 m, companion 2 m |
| Curve 0414 | radius 12 m, 22.5 degrees, ends at x 4.592, y 0.913 m |
| Switch 0415 | main line 6 m; branch ends at x 5.839, y 1.430 m, turned by 22.5 degrees |
| Track centre in front of the platform 0412 | y = -2.50 m from the platform's pivot |
| Carriage 0418 to carriage 0418 | 4.33 m |

Y is given as in the FBX; in Unreal its sign is turned round.

## What goes together

| Use | Pieces |
|---|---|
| Station | 0412 with its steps, 0413 to 0415, 0416 to 0419 |
| Harbor | 0405 to 0411, with the cradle ORRA-0090 and the floating pontoon ORRA-0088 |
| Market | 0401 with the canopy ORRA-0380, 0404 |
| Road and farm | 0402, 0403 |
| Coast path | 0420 |
