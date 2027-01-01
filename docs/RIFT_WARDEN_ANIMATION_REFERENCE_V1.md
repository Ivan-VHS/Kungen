# Rift Warden — character-motion reference v1

**Status:** game-animation reference only. This is not a karate lesson, training programme or real-world fighting instruction.

The purpose of this reference is to borrow clear visual timing principles for readable fictional silhouettes while leaving Kungen's actual Shotokan curriculum, teaching standards and safety guidance untouched.

## Shared timing model

- The game's simulation runs at 60 ticks per second.
- The Warden telegraph has a deterministic 36-tick cadence.
- Beat pulses repeat every 48 ticks.
- Pose animation may interpolate between ticks, but hit timing and collision remain owned by the DAK C11 simulation.

## Animation states

| State | Silhouette | Timing cue | Readability requirement |
|---|---|---|---|
| Idle / pressure | compact, weighted outline | slow breathing / gear or root motion | weapon, head and center of mass remain identifiable |
| Telegraph | silhouette opens and turns toward the future attack line | warning begins before the scheduled strike | player can distinguish warning from impact |
| Strike | one decisive extension with a readable follow-through | impact is keyed to the simulation event | no extra hit window is added by animation |
| Recovery | return toward the weighted idle pose | brief recoil and material settling | recovery does not alter game state |
| Seal break | silhouette recoils; one ring/mark extinguishes | one transition per valid hit | the six-hit count remains visually unambiguous |

## Three mask treatments

- **Hogfather:** heavy forward silhouette, horn and cleaver asymmetry, short brutal anticipation; hide and iron move with different secondary motion.
- **Swamp Golem:** slow mass shift, delayed root/moss follow-through, minimal head movement; the violet eyes remain the visual anchor.
- **Clockwork Executioner:** deliberate mechanical alignment, segmented gear motion and a rigid blade path; avoid noisy gear animation that hides the telegraph.

## Review rules

1. Keep the telegraph pose distinct from the active strike pose.
2. Use silhouette, motion direction and value contrast as well as color.
3. Do not imply that the animation itself controls hit detection.
4. Keep all human movement references fictional and non-instructional.
5. Keep this game note outside the school curriculum and do not use it as a grading or training standard.
