# Kungen — Application Modularization v1

**Product boundary:** Kungen karate school, curriculum and methodology handbook  
**Portfolio task:** `2027-01-01-application-modularization`  
**Status:** canonical target map created; source migration is not yet claimed complete.

## User-facing product

Keep the complete Kungen experience intact. The user reaches the product through: Offline reader application; Canonical Markdown handbook. The internal modules below are ownership boundaries, not separately installed apps or disconnected user workflows.

## Canonical module ownership

| Module | Responsibility | Owns | Contract |
|---|---|---|---|
| `school-charter` | Own authored school identity, principles, terminology, governance and document authority. | school charter, governance policies, terminology | handbook governance contract |
| `technical-curriculum` | Own kihon, combinations, kata, bunkai and training-stage progression as structured canonical content. | curriculum stages, technical syllabus | curriculum content model |
| `partner-practice` | Own kumite, distance, timing, movement, adaptive drills and partner-practice guidance. | drill catalog, practice progressions | practice module contract |
| `teaching-system` | Own lesson plans, class formats, assessment rubrics, instructor development and home-practice guidance. | lesson plan, assessment rubric, instructor guidance | teaching content contract |
| `safety-safeguarding` | Own safety requirements, supervision, conduct, injury-risk guidance and participant-protection material. | safety rules, safeguarding guidance | safety policy contract |
| `offline-reader` | Present the full handbook with navigation, search, bookmarks and reading history without becoming a second source of educational truth. | navigation, search index, bookmark state, reading position | reader state contract |

Implementation roots currently identified: `docs/`, `config/`, `kungen_app.rpr/`, `tests/`. Machine-readable ownership is recorded in `config/application-modules.v1.json`.

## Canonical data and compatibility

- Public APIs, ABI, schemas and stable identifiers remain canonical under their current owners.
- Curriculum terminology, teaching methodology and safeguarding rules remain canonical in the authored Markdown handbook and referenced policy documents.
- Curriculum stages, drills, kata/bunkai material, lesson plans, assessment rubrics and governance records remain content records with provenance.
- Reader preferences, bookmarks and reading position remain separate from canonical educational content and are saved by stable document anchors.
- Handbook revisions, learner annotations, reading progress and curriculum history remain recoverable without editing the canonical source as a side effect.
- Authorship, source citations, review state, revision, terminology version and translation source remain attached to handbook materials.
- Old entry points are not renamed or deleted during this initial inventory. Exact aliases are registered only after caller and entry-path discovery; none are guessed.
- Once identified, a legacy name becomes a temporary thin facade to the canonical module. It must not keep independent state or duplicate behavior.

## Migration order

1. Inventory actual files, callers, settings stores, serialized formats, generated outputs and entry points.
2. Consolidate one responsibility at a time behind its canonical public contract.
3. Route known old names through compatibility facades and migrate internal callers.
4. Verify normal, boundary, failure, persistence, restart and recovery parity.
5. Retire superseded implementations and aliases only after every cleanup gate is evidenced.

## Cleanup gate

Do not delete implementation code, user data, content, settings, project files or history in this phase. Physical cleanup requires no live callers, migrated external consumers, passing parity tests, validated persistence, tested rollback and updated builds/CI/docs/packages. Every retirement must record deleted paths, successor module and verification evidence.

The portfolio-wide rules are maintained in [Reaper's modularization standard](https://github.com/Ivan-VHS/Reaper/blob/main/docs/APPLICATION_MODULARIZATION_PORTFOLIO_STANDARD_V1.md). The schema is [application-modules.v1.schema.json](https://github.com/Ivan-VHS/Reaper/blob/main/schemas/application-modules.v1.schema.json).

## Existing local task-path compatibility

This repository's current local portfolio workflow still consumes `config/.portfolio/task.json`. It is retained as a temporary compatibility mirror of the canonical root `.portfolio/task.json`; its pre-migration content is archived under `config/.portfolio/history/`. Remove this path only after the workflow and all callers migrate and CI verifies the root path exclusively.
