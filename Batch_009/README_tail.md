## Known weak points

* Nothing here has been seen in Unreal. Leaf cost, lamp brightness and collision feel are untested.
* `ORRA-0205_MatureGrainRow` and `ORRA-0207_LeafyVegetableRow` are single rows. A whole field needs many instances: use instanced meshes and thin them out beyond 25 m.
* The grain, vegetables and berries have no wind weights beyond the standard second UV set of the foliage kit. The wind recipe is the one of Batch_007.
* The glass of `ORRA-0216_SeedlingGreenhouse` and of the lamps is a plain glass material slot without textures, because clear glass has nothing to paint. How to set it up in Unreal is in `UNREAL_IMPORT.md`, section 4c.
* The greenhouse can be entered through the open door, but its door has no moving part of its own.
* The canopy (0278) and the laundry (0277) are still cloth, not simulated.
* The pool of light from a lamp is not baked in. Without a point light the glass glows but lights nothing.
* Lamps and lanterns are close relatives of `ORRA-0255` and `ORRA-0256` in Batch_010. They were drawn differently on purpose; the catalog asks for both.
* The bell (0280) makes no sound and its swing is not animated.
