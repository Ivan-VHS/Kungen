# Cinematic rendering, movement and visual comfort

This learning module helps reviewers judge cinematic presentation without compromising player control, accessibility or gameplay readability.

## Learning outcomes

A learner should be able to distinguish simulation time from render time; identify camera motion that can cause discomfort; explain why motion blur, chromatic aberration, camera shake and rapid exposure changes must be adjustable; and review the readability of fighters, contact effects and stage hazards.

## Practical review sequence

1. Freeze the combat/simulation tick and vary only camera/post-processing settings. Verify that hit timing, input windows and replay checksums remain unchanged.
2. Review a training-room scene with camera shake and motion blur disabled, then enabled at reduced values. Compare target tracking, hit-confirm readability and comfort.
3. Inspect color-dependent hit sparks with protanopia, deuteranopia and tritanopia palettes and a high-contrast outline mode.
4. Test subtitle scale/background/position and keyboard/controller focus in cinematic overlays.
5. Record device frame pacing separately from subjective motion comfort; an average FPS number is not a substitute for stable frame times.

## Teaching boundary

Kungen owns movement practice, instructor guidance and learner assessment. It does not own HYR shaders, game combat rules, the operating-system display pipeline or audio output. The renderer must not change a strike's timing or authority.

## Review checklist

- Camera shake, per-object motion blur and DOF can be reduced or disabled.
- Screen-space effects do not obscure fighters, hit sparks or warning telegraphs.
- High-contrast and color-vision variants retain semantic distinction.
- Slow-motion/replay presentation does not modify the authoritative simulation record.
- Low-end presets maintain input/readability before decorative fidelity.
