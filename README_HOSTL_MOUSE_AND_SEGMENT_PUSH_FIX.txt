HOSTL update: mouse facing + independently pushable snake segments

Changes:
- The mouse pointer is tracked before gameplay starts, so the character should
  face the pointer immediately on the first gameplay frame.
- Snake collision circles now retain their segment index.
- When a player contacts a snake's body/tail, the contacted segment is pushed
  instead of translating the entire snake. The linked spine is then constrained
  from head to tail so the bend carries into neighboring segments.
- The head remains anchored to the snake entity and moves when its own hitbox is
  contacted.

Validation:
- Node syntax checks passed for index.js, WorldRoom.js, and all inline scripts
  in public/index.html.
- ZIP integrity checked after packaging.
- Live multiplayer gameplay has not been tested in this environment.
