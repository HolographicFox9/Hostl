HOSTL SNAKE OBSTACLE-AWARE SPINE + PLAYER SEPARATION

Changes:
- The connected snake spine now checks candidate tail-joint positions against nearby solid resource hitboxes while enforcing the existing 0.66-radian bend limit.
- When a tail joint's preferred direction is blocked, it selects the nearest legal direction with less/no overlap. If fully trapped, it selects the candidate with the least penetration and can continue reacting on later constraint passes.
- When a maxed-out tail bend blocks the player's movement, the player receives a small additional outward separation (2.4 world units) to reduce jitter and make the barrier feel firmer.
- The existing head-anchored spine, tail-contact bending, and maximum-bend behavior are preserved.

Validation: inline JavaScript syntax checked; ZIP integrity checked. Gameplay still needs in-game testing.
