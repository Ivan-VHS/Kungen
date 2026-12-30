# Kungen catalogue validation migration receipt v1

**Status:** PARTIAL — semantic count, identity, ordering and status invariants are represented in Reaper.
**Target:** `training/catalog_validation_policy.rpr`
**Compatibility source retained:** `tools/validate_method_catalogs.py`

## Ported

- Global technique-ID uniqueness and object-shape checks.
- Exact 148 sketch-derived entries.
- Six foundational IDs and all eight family-count invariants (15/24/24/16/16/16/15/16).
- Required non-empty text fields, candidate-only status, and the explicit authorial-language status that makes no Japanese-language claim.
- Exact 24 ordered Renkei forms (RK-01..RK-24) and 48 ordered links (RL-01..RL-48), including uniqueness.

## Host responsibilities retained

The Python script reads files from the repository and runs JSON Schema Draft 2020-12 validation against `data/schemas/low-transition-renkei.schema.json`. Reaper receives parsed maps. The JSON Schema engine remains a host-side validation step until a qualified schema validator exists in Reaper.

## Known gaps

- Python's exact JSON Schema semantics are not reimplemented; this module covers only the additional semantic catalogue constraints.
- Unicode string and integer type parity needs differential cases; Reaper's `kind(number)` does not distinguish integer-valued floats from integers.
- The Reaper fixture has been authored but has not yet been observed executing in CI.
- No Python caller was switched and the compatibility validator remains.

Do not retire the Python validator until the Reaper fixture executes in CI, the retained JSON Schema validation is available through a verified adapter, all current data fixtures match, and the release command runs the combined Reaper/host validation path.
