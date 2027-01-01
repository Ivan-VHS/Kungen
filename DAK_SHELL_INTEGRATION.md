# DAK Shell integration contract

**Repository:** `Ivan-VHS/Kungen`
**Status:** scoped integration contract added on the DAK Shell cross-platform feature branch; runtime adapter acceptance remains tied to the evidence listed below.

## Contribution

**Role:** offline-help-reference.

**Surface:** Optional help panel content in Mora and DAK Shell documentation.

## Exposed capability scope

- Read-only curriculum and terminology reference
- Offline help content and versioned source links
- Attribution/provenance metadata

**Platform scope:** Desktop hosts; content can be bundled for offline use.

**Authority model:** read-only.

## Verification commands

```sh
reaper kungen_app.rpr
```

## Explicit non-goals

- No user assessment or dojo-management workflow
- No claim of external accreditation or historical lineage
- No privileged OS integration

## Integration rule

DAK Shell consumes only a versioned public contract and a host adapter that has passed its own tests. This document does not claim that an unfinished adapter, platform port, runtime integration or release artifact already exists. Update this contract together with implementation and test evidence when the exposed scope changes.