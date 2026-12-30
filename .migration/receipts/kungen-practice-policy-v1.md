# Kungen practice journal migration receipt v1

**Status:** PARTIAL — pure session validation rules are now represented in Reaper.
**Target:** `training/practice_journal_policy.rpr`
**Compatibility source retained:** `tools/practice_journal.py`

## Ported

The Reaper policy validates integer duration bounds (1–360 minutes), the nine registered focus areas, the two allowed session modes, note type/length, and a strict Gregorian `YYYY-MM-DD` date. The source-level fixture includes accepted and rejected values, including leap-year and month-length cases.

The caller must supply an already selected date. Reaper does not read the wall clock in this pure policy.

## Retained host responsibilities

The Python journal still owns current-date selection, UUID generation, timestamp generation, JSONL encoding/decoding, append-only storage, symlink/race defenses, file permissions, fsync, bounded file reads and CLI dispatch. No storage code has been replaced or removed.

## Known parity / verification gaps

- Python `date.fromisoformat` accepts additional ISO date forms; this Reaper policy deliberately requires canonical `YYYY-MM-DD`.
- The current Reaper runtime reports integers and floating-point values under the same `number` kind. The policy rejects fractional minutes, but cannot currently distinguish an integer-valued float such as `25.0` from Python's required `int` without a new typed-number predicate.
- Unicode character-count behavior for the 2,000-character note bound needs differential testing.
- The Reaper fixture has not been executed in this migration run.
- No production caller has been switched to the Reaper policy.

## Retirement gate

Retain the Python journal until Reaper has qualified date/time, UUID, JSONL and filesystem capability adapters; the Reaper test is executed in CI; the validation contract is agreed; differential fixtures pass; the caller is switched; and append-only, symlink, permission, race, fsync and size-limit behavior is proven through the target host adapter.
