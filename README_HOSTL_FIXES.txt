HOSTL repair build

Changes:
- Multiplayer Home spectator camera remains roaming instead of following the local player.
- Online Home streams static world objects around the spectator camera.
- If the world background renderer fails, Home now draws a terrain/ocean fallback instead of the solid green rectangle.
- Server pet-follow movement includes a close-range collision recovery: if a pet is stationary after collision resolution, it tries alternate headings and keeps owner spacing.
- Includes the prior smooth boss-wake shockwave slide code.

Validation:
- WorldRoom.js passes Node syntax checking.
- Inline JavaScript scripts in public/index.html pass syntax checks.
- Browser gameplay was not run: browser execution was blocked in this environment, and multiplayer server testing was unavailable.
