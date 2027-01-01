# Project Atlas — Kungen

> A traceable learning-system map connecting technique, method, curriculum, practice, assessment and the digital handbook.

**Mission.** KUNGEN Karate-dō digital handbook and school system, connecting the technique catalogue, method architecture, curriculum, supervised practice, competency assessment, readiness governance and publication.

## Start here

[README](README.md) · [Architecture](ARCHITECTURE.md) · [Digital handbook](docs/index.md) · [Control Center](control-center/index.html) · [Component catalogue](control-center/catalog.json) · [CI](https://github.com/Ivan-VHS/Kungen/actions)

## From technique to verified progression

```mermaid
flowchart LR
    N0["Technique catalogue"]
    N1["Method system"]
    N2["Curriculum graph"]
    N3["Practice planning"]
    N4["Competency framework"]
    N5["Readiness governance"]
    N6["Digital handbook and offline build"]
    N0 --> N1
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
```

| Stage | Source | Responsibility |
|---|---|---|
| Technique catalogue | [`data/technique-catalog.json`](data/technique-catalog.json) | Structured technique records with stable identifiers and safety context. |
| Method system | [`docs/method`](docs/method) | Kihon, kata, bunkai, kumite and authored training structures. |
| Curriculum graph | [`docs/curriculum`](docs/curriculum) | Learning paths, prerequisites, progression and annual programme. |
| Practice planning | [`docs/practice`](docs/practice) | Session plans and practice records, kept separate from canonical curriculum. |
| Competency framework | [`docs/education/competency-framework.md`](docs/education/competency-framework.md) | Observable outcomes and assessment criteria. |
| Readiness governance | [`data/governance/readiness.json`](data/governance/readiness.json) | Evidence, instructor judgement and approval state. |
| Digital handbook and offline build | [`docs/index.md · tools/build_offline.py`](docs/index.md) | Publish the approved learning system as navigable online and offline editions. |

## Education and safety contracts

- **Canonical method is versioned:** terminology, technique IDs and source provenance must remain stable across handbook pages and structured data.
- **Curriculum is not a personal log:** canonical prerequisites and learning outcomes are separate from an individual's session records.
- **Assessment is evidence-based:** criteria, observed evidence, instructor judgement and approval state remain distinct.
- **Readiness is not automatic:** a schema-valid record does not itself authorize progression or replace instructor review.
- **Practice is supervised where required:** safety, consent, adaptation and safeguarding constraints travel with the lesson material.
- **Publication is reproducible:** the offline handbook is built from reviewed source material and validated navigation.

## Component constellation

The [Control Center catalogue](control-center/catalog.json) is the authoritative inventory for the handbook, curriculum navigator, technique atlas, kihon foundation, kata/bunkai library, Renkei catalogue, practice planner, session log, competency framework, school governance, templates and publication builder.

## Verification route

- [Control Center catalogue validator](control-center/validate.py)
- [Governance validator](tools/validate_governance.py)
- [Technique catalogue](data/technique-catalog.json)
- [Readiness schema](data/schemas/readiness.schema.json) · [Readiness records](data/governance/readiness.json)
- [Offline handbook builder](tools/build_offline.py)
- [CI and recorded results](https://github.com/Ivan-VHS/Kungen/actions)

The Atlas links canonical teaching materials and governance evidence; it does not replace qualified instruction or imply that reading a page is a practical competency assessment.

---
*Atlas schema: v1 · Repository: `Ivan-VHS/Kungen` · Updated: 2026-12-27*
