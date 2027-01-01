# Fixed ticks, animation states and safe frame-time observation

**Task:** `2027-01-01-hyr-reaper-runtime-expansion-v2`  
**Owner:** Kungen — instructor curriculum and safeguarding.

## Learning goals

Students and instructors distinguish simulation time, presentation time and observed video frame rate. The lesson uses simple low-risk movement, not sparring or impact simulation.

## Activity

1. Choose a simple movement that is comfortable and instructor-approved.
2. Record at a known frame rate and write down start/end frame indices.
3. Convert the frame difference to elapsed seconds using integer arithmetic.
4. Compare two observations and discuss camera cadence, dropped frames and measurement uncertainty.
5. Explain why a game engine may advance authoritative state at a fixed tick while rendering at a different cadence.

## Technical vocabulary

- **Fixed tick:** discrete authoritative update interval.
- **Presentation frame:** visual output opportunity; not the owner of simulation state.
- **Rollback window:** bounded history for correcting unconfirmed input, not a judgement about a participant.
- **Animation state:** presentation choice that does not prove contact or injury.

## Safeguards

Do not rank students by speed, infer fitness or health from this exercise, or pressure anyone to participate. The instructor controls the movement and may stop the activity. Software installation is not required.
