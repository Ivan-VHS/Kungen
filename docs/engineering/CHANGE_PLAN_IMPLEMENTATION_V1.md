# Repository change-plan implementation — wave 1

**Date:** 2026-12-28  
**Branch:** `maintenance/plan-wave-1-20261228`  
**Scope:** Safe offline handbook publication.

## Changes in this branch

- The offline site and ZIP are now generated in staging paths first.
- The previous offline site is kept until the new site and archive exist.
- Publication uses same-directory replacements; a failed publish restores the previous site.
- Added tests for failed-build preservation and successful staged publication.
- Added the offline-publication regression test to the documentation validation workflow.

## Existing verification entry points

```sh
python -m unittest tests.test_catalog_workspace -v
python -m unittest tests.test_offline_build -v
mkdocs build --strict
python tools/build_offline.py
```

## Remaining acceptance

- [ ] Validate curriculum IDs, prerequisites and source attribution across all language editions.
- [ ] Check image/video references and offline fallbacks before publication.
- [ ] Mark incomplete translations instead of silently presenting them as complete.
- [ ] Keep authored method concepts distinct from independently verified history or official certification.
- [ ] Preserve safeguarding guidance for partner-dependent and higher-risk practice.

Kungen remains a separate learning handbook and is not included in DAK's federated source portfolio.
