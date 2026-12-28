# Engineering Standard 2027 — Kungen adoption

**Baseline:** [Ivan-VHS Engineering Standard 2027](https://github.com/Ivan-VHS/Reaper/blob/main/.github/ENGINEERING_STANDARD_2027.md), v1.0, 2026-12-28. This record supplements `AGENTS.md`, the Kungen repository-scope standard and editorial/safety rules.

## Repository-specific acceptance rules

1. Keep the repository exclusively about karate or material that directly supports karate. Engineering standards apply to the site, documentation tooling, data, assets, builds and repository administration—not as permission to create an unrelated software product.
2. Distinguish sourced history, accepted technical vocabulary, personal observation and Kungen-authored concepts. Cite sources for historical and technical claims.
3. Do not claim effectiveness, safety, lineage, official status or certification without appropriate evidence. Kungen remains a personal learning/reference system, not a federation or certification authority.
4. Preserve instructor-supervision, training-partner, consent and safe-space boundaries for drills where they matter. Do not present unsafe solo practice as universally suitable.
5. Preserve image/video provenance, licenses, permissions and consent. Do not invent sources, authorship or medical benefits.
6. Treat the handbook's curriculum and source material as canonical content. Generate indexes, sites and document formats from declared sources; do not create duplicate competing curriculum records.
7. Validate links, localization, navigation, metadata and generated publication output. Keep content-review checks distinct from claims about martial-arts correctness.

## Existing verification and first improvements

- Recursive tree snapshot: **732 entries**; **40** workflow definitions.
- Preserve the documentation preflight and release workflow. Audit overlap between publishing, documentation, browser and repository-governance jobs before creating more.
- Maintain a source/provenance register and a release checklist for external images, diagrams and videos.

## GitHub protection gap observed

The active API-visible main ruleset contains only a branch-deletion prohibition. It does not itself declare PR requirements, required status checks or a non-fast-forward prohibition. Classic branch protection could not be read by the connected integration (HTTP 403), so separate protection remains unverified.

**Required settings follow-up:** require PRs, block force-push and require the real documentation/link/build checks on `main`. Content review must remain a distinct editorial responsibility.
