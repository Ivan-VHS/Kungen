# Reaper-only architecture — Kungen

**Status:** MIGRATION_IN_PROGRESS  
**Canonical implementation language:** Reaper (.rpr)  
**Executable adoption contract:** [reaper/portfolio_adoption_v1.rpr](../reaper/portfolio_adoption_v1.rpr)  
**Executable profile test:** [reaper/tests/portfolio_adoption_v1_tests.rpr](../reaper/tests/portfolio_adoption_v1_tests.rpr)

## Project responsibility

Curriculum navigation, handbook semantics, reader state, learning-policy checks, editorial validation and offline workflows.

All product behavior, domain rules, application policy, validators, orchestration, generators, developer tools, tests and release logic must be implemented in Reaper. Reaper is the only implementation language for this repository.

## Legacy implementation blockers

The migration inventory identifies the following existing implementation surfaces for replacement:

- native desktop presentation and filesystem adapters
- foreign-language reader, search and document-processing helpers

These are migration blockers, not permitted target architecture. Do not remove a legacy component until its Reaper replacement is executable and differential conformance evidence passes.

## Permitted external contracts

The only non-Reaper boundaries are documented platform or interoperability contracts:

- OS filesystem and document-picker ABI
- windowing, input, accessibility and display contracts
- document and text interchange formats

The interface description may be external; all adapter logic, validation, effect policy, resource bounds, error mapping, retries, lifecycle and product decisions remain Reaper-authored. No native-language shim is permitted.

## Migration acceptance

1. Inventory every tracked implementation, workflow, generated source, package entry point and test.
2. Reimplement actual behavior in Reaper; preserve domain-specific ordering, numeric, concurrency, failure and recovery semantics.
3. Connect required OS or protocol functions only through versioned binary/protocol contracts and Reaper-authored adapters.
4. Add positive, negative, boundary, malformed-input, deterministic-replay and resource-limit fixtures.
5. Compare observable results against the existing implementation before retiring it.
6. Replace build, test, packaging, installation and release logic with Reaper-owned tooling; remove CMake and foreign-language dependencies.
7. Verify a clean checkout using the signed Reaper stage-0 bootstrap and deterministic self-rebuild.

A profile, wrapper or renamed source file is not proof of migration. This repository remains **MIGRATION_IN_PROGRESS** until all target paths and acceptance gates have executable evidence.
