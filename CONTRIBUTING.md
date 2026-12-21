# Contributing to Kungen

This repository is a documentation-first learning and reference system. Contributions should improve clarity, navigation, source quality and safe practical use.

## Before editing

1. Read [the project README](README.md), [documentation index](docs/README.md) and [repository structure profile](docs/REPOSITORY_STRUCTURE_PROFILE.md).
2. Place material in the existing domain that owns it: method, practice, research, reference, safety or design.
3. Distinguish sourced historical facts, traditional terminology, author-created material, hypotheses and items requiring instructor review.
4. Check image, diagram and text provenance and license terms.

## Branches and pull requests

Use a short-lived branch such as docs/..., fix/..., research/... or chore/.... Open a pull request against main. Explain the purpose, affected pages, sources checked, navigation changes and validation performed.

## Moving documentation

Preserve history with git mv. Update README links, docs indexes, MkDocs navigation, cross-references, tool scripts and publication workflows in the same change. Avoid duplicate pages that become competing sources of truth.

## Verification

Run the documented offline build and documentation checks. For structure changes also run:

~~~sh
bash tools/verify_repository_structure.sh
~~~

Do not describe an idea as a validated technique or official curriculum without appropriate evidence and review.
