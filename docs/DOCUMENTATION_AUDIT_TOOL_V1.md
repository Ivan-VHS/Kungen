# KUNGEN standalone-document audit tool v1

**CLI:** `python tools/audit_document_standalone.py`  
**Implementation:** `tools/audit_document_standalone.py`  
**Tests:** `tests/test_audit_document_standalone.py`  
**Output schema:** `kungen.documentation-standalone-audit.v1`

## Purpose

The auditor scans Markdown and MDX documents and reports whether the minimum context for independent reading is visibly present. It is an advisory editorial tool: it does not rewrite pages, approve training content, validate historical claims or prove that technical statements match implementation.

## Core score

Each document receives a score from 0 to 5 for these signals:

| Signal | What the heuristic looks for |
|---|---|
| Title | A descriptive H1 heading. |
| Summary | A meaningful opening paragraph after the title. |
| Purpose | A purpose/audience heading or equivalent metadata. |
| Scope | A scope, boundaries, exclusions or limitations statement. |
| Status | A maturity/document-status heading or equivalent metadata. |

The report also records optional signals for source authority, verification, examples and visuals. Optional signals do not affect the 0–5 core score.

The scan ignores generated folders such as `.git`, `.venv`, `site`, `build`, `dist`, `node_modules` and Python cache directories. It sorts paths deterministically and returns unreadable UTF-8 files separately. A missing or non-directory root is reported as an unreadable-root error rather than an empty successful audit.

## Commands

Human-readable summary:

```sh
python tools/audit_document_standalone.py
```

Machine-readable report:

```sh
python tools/audit_document_standalone.py --json
```

Audit a temporary or alternate tree:

```sh
python tools/audit_document_standalone.py --root path/to/checkout --json
```

Optional strict threshold (use only after a repository-wide editorial baseline has been agreed):

```sh
python tools/audit_document_standalone.py --fail-under 3
```

The default is advisory and exits successfully unless files cannot be read. `--fail-under` is opt-in so legacy, archival and specialist reference pages are not silently made release-blocking by a heuristic keyword score.

## Limitations

A keyword, heading or table match is only a signal. The tool cannot judge whether the scope is technically correct, whether a diagram is useful, whether a proof is valid, or whether the page is safe and accurate. A human review and the repository's source/tests remain authoritative.

## Verification

```sh
python -m unittest tests.test_audit_document_standalone -v
```
