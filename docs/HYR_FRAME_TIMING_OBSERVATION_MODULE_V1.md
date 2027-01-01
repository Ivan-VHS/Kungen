# Frame and timing observation module

**Task:** `2027-01-01-hyr-zig-native-profile`  
**Owner role:** Kungen — curriculum, instructor methodology and safeguarding.

## Learning objective

Teach students and instructors to distinguish a measured time interval from an interpreted movement quality. A fixed frame clock is a neutral measurement aid; it is not a score for a person and must not replace instructor judgment.

## Practice

1. Observe a simple, low-risk movement at a known recording frame rate.
2. Record start and end frames, then calculate elapsed frames and seconds.
3. Repeat the observation and compare measurement variation.
4. Discuss camera frame rate, dropped frames and observer uncertainty.
5. Keep feedback focused on safe technique, comfort and instructor-led correction.

Use integer frame counts and explicit frame-rate metadata so the lesson is reproducible. No fighting-game character, fictional combat mechanic or automated ranking is imported into the school curriculum.

## Safeguards

Do not use timing data to pressure students, rank participants or infer health conditions. Participation is optional and the instructor may stop the exercise. The lesson can be delivered without software; it does not require Python or require students to install a programming toolchain.

## Software timing concepts

A separate optional digital-observation exercise may demonstrate how a game runtime represents discrete input and animation timing: fixed tick, frame index, startup/active/recovery labels and deterministic event order. Keep this as a computer-science observation of a synthetic timeline; do not turn the lesson into combat instruction, participant ranking or pressure to reproduce game speeds.

Raw frame counters must always be presented with their declared tick rate. Render refresh and simulation tick are different measurements.
