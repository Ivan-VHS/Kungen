# Kungen repository engineering agreement
> **Shared engineering baseline:** Read [SYSTEM_CONTEXT.prompt](SYSTEM_CONTEXT.prompt) and [IVAN_VHS_STYLE_MANIFESTO.md](IVAN_VHS_STYLE_MANIFESTO.md) alongside this file. This file contains repository-specific rules; the shared context supplies the portfolio-wide workflow and ownership contracts. Preserve this repository's product role, local safety boundaries and authoritative APIs. Where a shared preference conflicts with a local safety, architecture, licensing or compatibility contract, the local contract takes precedence.


Kungen is a martial-arts handbook and authored curriculum. It is not a Reaper application, language runtime or backend service.

## Content ownership and evidence

- Preserve the distinction between sourced history, accepted technical vocabulary, personal observation and Kungen-authored concepts.
- Do not claim effectiveness, safety, historical authenticity, lineage or formal status without appropriately described evidence.
- Preserve training-safety rules, consent, instructor-supervision boundaries and the local practitioner/editorial standards.
- Do not rewrite handbook curriculum or research material as Reaper code.

## Technical assets

Apply the shared portfolio code standard only to software, scripts, documentation tooling, MkDocs configuration, build/validation workflows and technical assets. Keep strict documentation checks and the existing content structure.

## Cross-repository code standard


## Repository subject boundary — mandatory

- This repository is exclusively about karate or material that directly supports karate.
- Apply [KUNGEN Repository Scope Standard](docs/reference/project-scope-standard.md) before adding or changing any feature, document, data set, design, product concept, application or automation.
- Do not add unrelated fashion, generic sportswear, unrelated combat-sport product lines, general shopping features or external brand collaborations.
- Karate-related CI, site tooling, design systems and repository administration are allowed only as supporting infrastructure.

## KUNGEN karate doctrine — mandatory content contract

- The active KUNGEN style and curriculum are karate-only: Kihon, Kata, Bunkai, Renkei/KCS, Maai, Taisabaki, Kumite and Shinsa.
- Okinawan history is cultural-historical context; Shotokan is the primary technical and teaching reference. Do not claim an ancient lineage, uninterrupted succession, JKA affiliation, external federation recognition or instructor accreditation.
- Do not add foreign martial arts as technique donors, curriculum branches or hidden requirements. Comparative martial-arts material is archive-only and has no authority over active KUNGEN lessons, technique catalogues, Renkei, visuals or assessments.
- The former Motaseta and cross-discipline synthesis proposals are retired. Do not reactivate those names or techniques. Close-range material is limited to karate Maai/Taisabaki, protective position, stopping, safe exit and return to Kamae.
- Preserve stable IDs when revising the 100 Renkei forms and machine-readable technique catalogues. Any changed form must remain traceable to karate Kihon, Kata/Bunkai or safe karate movement.
- Every new curriculum claim must be reflected in the style profile, JSON schema/data, handbook navigation, documentation register, automated validator and CI evidence.
- Follow docs/reference/project-scope-standard.md and docs/method/kungen-karate-style-standard.md before adding curriculum, product, visual, or training content.

## Kungen-specific safeguards

- This repository is a personal learning and reference system, not an official federation, certification authority or claim of an authenticated lineage.
- Separate sourced reference material, personal observations, experimental notes and instructor-dependent material.
- Do not present unsafe solo drills as universally suitable. Clearly identify practices that require a qualified instructor, training partner or suitable training space.
- Preserve image/video licenses, source attribution and consent boundaries. Never invent provenance or medical benefits.
- Prefer practical, verifiable instruction over decorative claims or unsupported completeness.

## Standard-to-implementation closure (mandatory)

Apply the [Continuity Doctrine v1](docs/CONTINUITY_DOCTRINE_V1.md) and maintain the [Continuity Evidence Ledger](docs/CONTINUITY_EVIDENCE_LEDGER_V1.json). All controls **C001–C100** are mandatory within this repository's own product, platform and ownership boundaries.

For every control, connect the normative requirement to:
- the real, domain-owned implementation or an executable guard proving the surface is intentionally absent;
- positive, negative, boundary and failure-path tests appropriate to that control;
- the exact command and CI workflow that execute those checks;
- the latest verified revision and concrete remaining work.

Candidate file paths, documentation, manifests, screenshots and unexecuted commands are not implementation evidence. Keep a control `planned` or `blocked` until its executable path exists. Use `partial` only for a real bounded implementation with an assigned check and explicit limitation. Use `implemented` only when the implementation and its verification have actually passed for the recorded scope.

The continuity audit validates ledger structure and evidence references; its passing result does **not** certify all 100 controls. Do not promote statuses to make the report look complete.

Run locally:

```sh
node --check tools/validate_continuity_doctrine.mjs
node tools/validate_continuity_doctrine.mjs --self-test
node tools/validate_continuity_doctrine.mjs
```



## Reaper-mandated execution authority v1 (mandatory)

- Reaper is the only admission, policy and dispatch authority for executable foreign-language layers in this repository. Do not directly launch a foreign interpreter, shell, language CLI, plugin or child program outside a verified Reaper dispatch path.
- Foreign-language execution is default-deny. Enable an adapter only after a Reaper dispatcher, bounded frontend, semantic bridge, typed-IR verifier, backend, source maps, differential conformance, explicit capability, operator approval and resource limits are all present and tested.
- The universal foreign dispatcher is not qualified. Keep foreign execution blocked; never use a raw interpreter or shell as a fallback. A catalogue entry, .rpr wrapper or parser check is not execution evidence.
- Reaper owns application/domain policy and orchestration. Preserve this repository's declared native boundary (native desktop presentation and filesystem adapters; editorial and curriculum content remains content); native code is allowed only behind a versioned ABI, reviewed adapter and Reaper admission. Do not rewrite qualified native mechanisms merely for language uniformity.
- Preserve JSON/YAML/Markdown/HTML/CSS/SQL/Dockerfile and other interchange artifacts as data or target descriptors. Reaper owns applicable validation, query contracts, generation and orchestration, not destructive extension renaming.
- Keep legacy sources until positive, negative, malformed-input, boundary and differential parity evidence passes. See [Reaper-mandated execution authority](docs/REAPER_MANDATORY_EXECUTION_V1.md) and its executable policy/tests.
