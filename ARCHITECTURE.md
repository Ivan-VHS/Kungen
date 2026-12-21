# Kungen — Karate-dō Method Architecture

## School identity

**KUNGEN Okinawan New-School Shotokan** is an authored modern synthesis. It does not claim ancient lineage, official JKA or Goju-ryu affiliation, or direct succession from a named Okinawan school. Okinawan culture informs the school's ethos; Shotokan provides the technical and educational backbone; modern cross-training supports carefully defined areas without displacing that backbone.

The unifying method emphasizes economical movement, clear structure, efficient effort, controlled distance and repeatable technical standards.

## One coherent curriculum

```text
Kihon → Kata → Bunkai → Kumite → Review
   ↑                                ↓
   └──────── Shinsa progression ───┘
```

| Area | Responsibility |
|---|---|
| **Kihon** | Individual techniques, stances, guards, transitions and movement vocabulary. |
| **Kata** | Formal sequences for studying structure, rhythm, balance and principles. |
| **Bunkai** | Contextual analysis of kata movement, with safety and uncertainty stated clearly. |
| **Kumite** | Partner practice with consent, control and progressive intensity. |
| **Renkei** | The school's authored grammar of compact combinations and transitions. |
| **Idō** | Footwork, angle changes, distance management and weight transfer. |
| **Ukemi / Nage** | Safe falling and supervised throwing principles as a separate progression. |
| **Shinsa** | Assessment criteria, skill progression and instructor review. |

Japanese terms used as general technical vocabulary retain their accepted meaning. New school-specific names are marked as Kungen-authored terminology, never presented as historical Okinawan terminology.

## Technical doctrine

Shotokan kihon, kata and body mechanics remain the base. The method preserves the established Kungen principles: low and stable movement where the exercise calls for it; economical amplitude; short diagonal steps for positional change; a clear side-line fist action; a direct lead-leg kick connected to controlled support-leg rotation; and combinations supported by selected boxing and Muay Thai mechanics.

Grounded movement, balance recovery, clinch and throwing material are taught as distinct domains with explicit prerequisites and safety boundaries. No single training motif replaces the wider technical curriculum. Each mechanic must be described, demonstrated, tested and assessed independently before it is combined with another.

## Learning and content architecture

Every technique entry carries:
- accepted Japanese term when established and a plain-language name;
- purpose, prerequisites and training context;
- movement phases, key mechanics and common errors;
- safety notes, partner intensity and assessment criteria;
- provenance and links to related kihon, kata, bunkai and renkei records.

Every Renkei combination references catalogued techniques and declares its training context. Progression is earned through repeatable control, not the number of techniques memorized.

The digital handbook, lesson plans, instructor notes and assessments draw from one canonical technique and curriculum catalogue. Historical references, accepted traditional terminology and authored Kungen material remain visibly distinct.

## Digital product architecture

- **Kungen Handbook** is the canonical published reference and curriculum navigator.
- **Technique Atlas** presents searchable technique records and diagrams.
- **Kata / Bunkai Library** connects formal sequences to contextual analysis and safety progression.
- **Renkei Catalogue** presents combinations as linked records, not isolated slogans.
- **Practice Planner and Session Log** may record training without changing official curriculum content.
- **Shinsa Sheets** present transparent assessment criteria and preserve instructor review.

MkDocs is the current publication surface. A future desktop or mobile application must consume the same structured curriculum data rather than maintain a second technique database.

## Visual and interaction system

Use the repository's `docs/uiux/` specification and the Ivan-VHS black / white / yellow design language. Diagrams must clearly identify stance, direction, support leg, movement phase and training context. Decorative graphics must never obscure mechanics or safety instructions. Provide accessible typography, consistent technique cards, mobile-readable tables and print-friendly lesson sheets.

## Invariants

- No false lineage, affiliation or historical attribution.
- Shotokan remains the technical and educational backbone.
- The Kungen method standards govern economy, control and clarity.
- Safety, consent and progressive intensity govern partner work.
- Original Kungen terminology is identified as original, not passed off as tradition.


## Ivan-VHS portfolio architecture

This repository follows the [Ivan-VHS System Architecture v1](https://github.com/Ivan-VHS/Reaper/blob/main/docs/IVAN_VHS_SYSTEM_ARCHITECTURE_V1.md). Its local layer and ownership map is recorded in [docs/IVAN_VHS_SYSTEM_ARCHITECTURE_V1.md](docs/IVAN_VHS_SYSTEM_ARCHITECTURE_V1.md), with the machine-readable profile at [.vhs/repository-architecture.v1.json](.vhs/repository-architecture.v1.json). These are architecture and path maps, not claims that every planned capability is already implemented.
