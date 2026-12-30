# Contributing to KUNGEN

## Editorial and safety boundaries

Distinguish sourced historical information, established terminology, personal observations and original proposals. Do not present unverified techniques, lineage claims or training outcomes as established fact. Safety guidance must remain conservative and must not encourage unsupervised hazardous practice.

## Local verification

Install the documented requirements and run the same strict checks used by CI:

```sh
python -m pip install -r requirements.txt
python tools/validate_governance.py
mkdocs build --strict
python tools/build_offline.py
```

## Pull requests

Describe the affected learning or reference material, source changes, safety implications and validation evidence. Keep navigation synchronized with page additions and removals. Respect image and source licenses; do not commit generated site output, secrets, personal training records or unrelated assets.

## Shared Ivan-VHS style contract

Apply the shared [Ivan-VHS / Infernal Systems Manifesto](IVAN_VHS_STYLE_MANIFESTO.md) and repository [AI context](SYSTEM_CONTEXT.prompt). This shared layer supplements, and never weakens, this repository's local architecture, safety, security, licensing, API/ABI, source-of-truth and verification requirements. Reuse existing capabilities before introducing new subsystems; keep side effects, resource limits and maturity evidence explicit; update tests and documentation with affected contracts.

## Local shared-style check

Run the contract guard directly with `bash scripts/validate_ivan_vhs_style.sh`. For automatic local execution, install the development-only pre-commit tool and activate the repository hook:

```sh
python -m pip install pre-commit
pre-commit install
pre-commit run --all-files
```

The same repository-contract guard runs in GitHub Actions. Pre-commit is a development tool, not an application/runtime dependency.
