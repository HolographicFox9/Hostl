HOSTL animal hitbox refactor

Changes:
- Added distinct body and head physical collision polygons derived from each animal's existing silhouette polygon.
- Physical movement blocking now samples those two polygons independently.
- Kept the snout attack contact geometry separate; it is not included in physical blocking.
- Added an explicit rhino silhouette profile and rhino-specific fit values so it no longer falls back to the generic animal shape.
- Preserved the existing animal art, movement, pet-following, rhino balance/charge settings, and home-screen implementation.

Validation:
- WorldRoom.js passes `node --check`.
- All 8 inline scripts in public/index.html pass `node --check`.
- ZIP integrity checked after packaging.

Note: Geometry was validated in code, but this archive has not been run in a live multiplayer playtest. Please test body blocking, head blocking, and snout attacks separately for each species.
