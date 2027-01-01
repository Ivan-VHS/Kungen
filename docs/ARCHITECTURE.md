# Kungen — System Core

**KUNGEN Okinawan New-School Shotokan** is an authored modern curriculum and digital handbook. It makes no claim of ancient lineage, official JKA/Goju-ryu affiliation or direct succession from a named Okinawan school. Shotokan is the technical and educational backbone; Okinawan context and carefully bounded cross-training are described without false attribution.

**KUNGEN Okinawan New-School Shotokan** is an authored modern synthesis. It does not claim ancient lineage, official JKA or Goju-ryu affiliation, or direct succession from a named Okinawan school. Okinawan culture informs the school's ethos; Shotokan provides the technical and educational backbone. Material from other disciplines may appear only as comparative context or when adapted to a clear karate learning objective; it does not create an independent non-karate programme.

The curriculum is organized around clear structure, economical effort, controlled distance, repeatable mechanics and responsible training.

## One coherent curriculum

```text
Kihon → Kata → Bunkai → Kumite → Review
  ↑                                  ↓
  └──────────── Shinsa progression ─┘
```

## Compact curriculum model

| Domain | Responsibility |
|---|---|
| **Kihon** | Techniques, stances, guards, transitions and movement vocabulary. |
| **Kata** | Formal sequences for structure, rhythm, balance and principles. |
| **Bunkai** | Contextual movement analysis with uncertainty and safety stated. |
| **Kumite** | Partner practice governed by consent, control and progressive intensity. |
| **Renkei** | Kungen-authored combinations linked to catalogued techniques. |
| **Idō** | Footwork, angles, distance and weight transfer. |
| **Ukemi / Nage** | Falling and supervised throwing as a separate progression. |
| **Shinsa** | Transparent criteria, skill progression and instructor review. |

## Canonical record and product

Each technique is one structured record containing accepted term/plain name, purpose, prerequisites, context, movement phases, mechanics, common errors, safety, partner intensity, assessment criteria and provenance. General Japanese terminology keeps its accepted meaning; Kungen-authored terms are labelled as original. Renkei entries reference existing technique records rather than duplicating them.

Shotokan kihon, kata and body mechanics remain the base. The method preserves the established Kungen principles: low and stable movement where the exercise calls for it; economical amplitude; short diagonal steps for positional change; a clear side-line fist action; a direct lead-leg kick connected to controlled support-leg rotation; and combinations informed only by supplementary movement mechanics that have been adapted to a stated karate learning objective and reviewed within the KUNGEN curriculum.

## Presentation, safety and review

Use clear diagrams that identify stance, direction, support leg, movement phase and training context. Keep mechanics and safety more prominent than decoration; provide accessible typography, mobile-readable tables and print-ready sheets. Every new item needs terminology, provenance, curriculum and safety review. Partner work requires consent, control, supervision and progressive intensity. Grounded movement, clinch and throwing material remain distinct domains with prerequisites.

## Invariants

- Shotokan remains the technical and educational backbone.
- No false lineage, affiliation or historical attribution.
- Accepted Japanese terminology and original Kungen terms remain distinct.
- Every authored technique has one canonical, revision-traceable record.
- Progression is based on controlled, repeatable skill—not catalogue size.


## Unified handbook-monolith realization contract

Kungen is one canonical karate handbook and curriculum with one coherent editorial and publication pipeline. The monolith is the authoritative curriculum/content graph—kihon, kata, bunkai, kumite and shinsa—not an application-runtime mandate.

- Keep each curriculum concept, technique record, source attribution, safety note and progression requirement in one canonical content home. Site pages, handbook exports, indexes and learning views are projections, not competing curricula.
- Preserve the repository's karate-only scope and distinguish sourced material, authored concepts, personal observations and instructor-dependent material.
- Keep editorial review, provenance and training-safety checks in the publication path. Do not infer lineage, certification, medical benefit or universal suitability from a content transformation.
- Keep technical tooling, MkDocs configuration, validators and release automation as support infrastructure around the handbook; do not split the curriculum into independent product silos or move it into unrelated app repositories.
- Consolidate duplicate content only after link, source, translation, image-license, curriculum progression and safety checks demonstrate that no unique information or attribution is lost.

A unification change is complete only when every published format derives from the same reviewed curriculum source and retains its provenance, safety guidance and editorial state.


## Content, application and verification map

**Document status:** canonical handbook/curriculum architecture. The learning corpus is the product source of truth; the reader and publication site present it but do not create a separate curriculum.

| Concern | Canonical implementation or content | Verification source |
|---|---|---|
| Offline reader entry point | [kungen_app.py](kungen_app.py) | [tests/test_catalog_workspace.py](tests/test_catalog_workspace.py) |
| Handbook navigation and publication | [mkdocs.yml](mkdocs.yml), [docs/README.md](docs/README.md) | MkDocs configuration and repository publication workflow |
| Practice and curriculum conformance | [docs/reference/practitioner-standard.md](docs/reference/practitioner-standard.md) | [tests/reaper/practice_validation_conformance.rpr](tests/reaper/practice_validation_conformance.rpr), [reaper-ports/v1/tests/curriculum_test.rpr](reaper-ports/v1/tests/curriculum_test.rpr) |

The linked files were confirmed in the repository tree on 2026-12-30. This editorial change did not run the reader, content validator or MkDocs build. A successful handbook build verifies publication structure, not the historical accuracy or training safety of every technique page.

## Editorial and training-state boundaries

- **Source provenance:** distinguish established karate terminology, cited historical description, authored KUNGEN material and an instructor-dependent interpretation.
- **Curriculum placement:** state whether material is foundational, an authored extension, a study aid, research context or optional practice.
- **Practice safety:** describe partner consent, contact intensity, required equipment, supervision and safe stopping conditions for techniques that involve contact or throws.
- **Progression:** a page or visual example does not grant rank, certify readiness or replace an instructor's assessment.
- **Historical claims:** do not infer an ancient lineage, official affiliation or direct succession from a modern curriculum design.
- **Medical claims:** do not promise injury prevention, rehabilitation or health benefits without appropriate evidence and scope.

The content lifecycle is:

```mermaid
flowchart TD
    A[Draft technique or lesson] --> B[Check terminology and source]
    B --> C[Review curriculum placement]
    C --> D[Review safety and supervision]
    D -->|accepted| E[Publish in handbook]
    D -->|needs work| A
    E --> F[Build reader and site views]
    F --> G[Validate links, navigation and content integrity]
```

When editing a technique, preserve its observable quality criteria, common errors, safe practice mode and relevant progression prerequisites. Translations and summaries must not silently add techniques or change the level of risk.
