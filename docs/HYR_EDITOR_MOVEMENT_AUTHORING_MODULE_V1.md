# HopeYouRise movement-authoring learning module v1

**Task:** 2027-01-01-hyr-zig-native-profile  
**Content owner:** Kungen curriculum  
**Consumer:** HopeYouRise scene and timeline authoring  
**Mode:** instructor-led educational material

## Purpose

This module defines how an editor may represent simple movement demonstrations and timing annotations as authored learning content. It is not a combat system, autonomous fighting agent, tactical planner or a claim that Kungen curriculum data is a game-ready animation asset.

## Authoring record

A lesson clip may include:

- lesson identifier and revision;
- instructor-approved movement name;
- safety note and required supervision;
- integer frame rate and clip duration;
- ordered frame markers for start, transition, pause and finish;
- optional camera/viewpoint note;
- source/provenance and permissions for any captured footage.

Annotations are descriptive and must not silently convert a teaching description into executable damage, hitbox, targeting or opponent-control logic.

## Timeline conventions

The authoring timeline uses integer frame positions. Each marker is anchored to the declared frame rate; wall-clock time is presentation metadata only. The editor must preserve the exact frame index during import/export and reject markers outside the clip duration.

For example, a 60 Hz lesson clip may annotate a stance transition at frame 24 and a rest interval from frame 40 through frame 59. These are observation markers, not a universal prescription for a person's movement.

## Safety and accessibility

- Instructor review and learner consent are required for recorded demonstrations.
- Do not infer health, age, ability or other personal characteristics from a motion clip.
- Provide slow-motion and text-caption alternatives.
- Do not auto-score a learner's body or compare them against an absolute ideal.
- Avoid generating unsupervised sparring or dangerous practice instructions.

## Acceptance

The editor-side importer must preserve lesson ID, frame rate, marker indices, review status and provenance. Unsupported or unreviewed lessons remain clearly marked as reference content rather than executable game logic.
