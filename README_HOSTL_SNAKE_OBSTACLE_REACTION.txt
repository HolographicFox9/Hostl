HOSTL SNAKE SMOOTH OBSTACLE REACTION FIX

Changes:
- Obstacle avoidance now activates only when the normal, bend-limited spine position actually overlaps a solid resource hitbox.
- When no obstacle is touching a tail joint, the original calculated spine angle is preserved exactly. This removes the per-frame angle-sampling that caused normal movement to look stepped/janky.
- When a joint is blocked, it still searches legal angles within the existing maximum bend limit to find a less obstructed position.
- The previous player pushback behavior is preserved.

Validation:
- Main inline JavaScript syntax checked with Node.
- ZIP integrity checked.
- Gameplay still needs in-game testing.
