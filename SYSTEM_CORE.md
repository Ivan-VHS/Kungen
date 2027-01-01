# Kungen — System Core

**Canonical graph:** `.architecture/system-core.v1.json`  
**Schema:** `.architecture/system-core.v1.schema.json`  
**Validation:** `python tools/validate_system_core.py`

This repository is organized as a domain-owned modular monolith. The composition root coordinates the subsystems below; it does not reimplement their algorithms or absorb responsibilities owned by another project.

## Composition root

`composition` is the sole declared composition entrypoint. Every subsystem must be reachable through its dependency graph; cyclic dependencies are rejected.

## Owned subsystems

### `source-and-provenance`

Source identity, provenance, authorship and epistemic labels.

Sources: `ecosystem-foundation/ecosystem_foundation.py`, `repository_kernel.rpr`

Verification: `tests/test_governance_contract.py`
### `curriculum-model`

Kihon, kata, bunkai, progression and instructional sequencing.

Sources: `docs/curriculum/karate-core-syllabus.md`, `reaper/handbook_workflow_core.rpr`

Verification: `reaper-ports/v1/tests/curriculum_test.rpr`
### `safety-and-consent`

Supervision, contact boundaries, consent and safe progression.

Sources: `docs/safety/human-capability-constitution.md`, `reaper/portfolio/home_safety/37_supervised_session_admission_tests.rpr`

Verification: `tests/test_karate_scope.py`
### `editorial-assurance`

Handbook integrity, structured terminology and editorial conformance.

Sources: `tools/validate_kungen_foundation.py`, `docs/method/kungen-18-principles.md`

Verification: `tests/test_facade.py`, `tests/test_audit_document_standalone.py`

## Lifecycle and evidence

Initial state: `cold`. Readiness is granted only after required dependencies complete their own initialization and verification. The validator checks module identity, dependency closure, cycle freedom, lifecycle references and the existence of every declared source and test file.

## Architecture authority

The system-core graph is the active source of subsystem ownership, dependency order, lifecycle and evidence references. Older numbered catalogues and rule registers are historical input, not independent backlogs or completion scores. A future capability belongs in the owning subsystem with a versioned contract and executable verification; it is not added as another top-level checklist item.

## Boundaries

- The composition root orchestrates owned modules; it does not duplicate their domain algorithms.
- Cross-repository capabilities are consumed through versioned contracts and explicit adapters, never shared mutable state.
- A declared capability is not evidence of execution, hardware access, safety, or production readiness.
