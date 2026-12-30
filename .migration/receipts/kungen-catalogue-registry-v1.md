# Kungen catalogue registry migration receipt v1

**Status:** PARTIAL — exact registry and cross-file consistency checks are represented in Reaper.
**Target:** `training/catalog_registry_policy.rpr`
**Compatibility source retained:** `tools/validate_technique_catalogues.py`

## Ported

- Unique technique IDs and unique taxonomy domain IDs.
- Exactly 100 Renkei entries with the complete ID set F-01..F-50 and X-01..X-50.
- Exact four representative diagram IDs: F-01, F-06, F-21 and F-36.
- Required Markdown source headings for every Renkei ID, using the heading-ID list supplied by the host Markdown parser.
- Existence of all 15 canonical SVG atlas assets, supplied by a host filesystem check.
- Mandatory successful Draft 2020-12 schema results for technique and Renkei data before semantic validation proceeds.

## Host responsibilities retained

JSON file reads, Draft 2020-12 schema execution, Markdown heading extraction and filesystem asset existence checks remain host-side inputs. This Reaper module does not open files or implement the full JSON Schema standard.

## Known gaps and retirement gate

- The host must use the same JSON Schema Draft 2020-12 format checker as the Python validator.
- Markdown heading extraction must preserve escaped IDs and exact source matching.
- Filesystem checks must use regular-file semantics, not directory-name existence alone.
- Integer/float JSON schema type parity must be resolved at the parser boundary.
- Reaper fixture authored but not confirmed executed; no Python/Reaper differential run or caller switch.

Retain the Python validator until all host evidence adapters are qualified, the Reaper fixture passes in CI, real catalogue/schema/Markdown/SVG vectors compare, and the CLI consumes this policy result.
