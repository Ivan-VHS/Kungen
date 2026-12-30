# Kungen × DIND Motion Studio — movement reference hand-off

**Status:** specified reference-data contract; no live pose exporter or motion-capture dataset is included.

Kungen remains the owner of its authored curriculum, terminology, educational notes and source revisions. DIND may optionally link a character-blocking or animation note to a specific Kungen reference while preserving its provenance and review status.

## Contract

The [movement-reference.v1.json](movement-reference.v1.json) contract carries a stable reference ID, technique/stance/phase context, source document and revision, authorship, optional explicitly-unitized pose landmarks and review metadata.

## Important boundaries

- An educational technique description is not a measured motion-capture track.
- Text cannot be silently converted into joint coordinates or frame sequences.
- A reference marked instructor-reviewed is not a guarantee of rendered anatomy, injury safety or physical correctness for every character.
- Unknown angle units, coordinate spaces and timing remain unknown until explicitly declared.

DIND uses the material as an attributed visual reference only. Final animation still needs rig-specific constraints, frame inspection and a separate biomechanics/animation review.

## Activation

This PR adds a versioned hand-off contract and documentation only. It does not copy handbook content, create a motion-capture exporter or enable a live DIND/Kungen adapter.
