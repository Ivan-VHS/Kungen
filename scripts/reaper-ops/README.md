# Kungen Reaper operations

`handbook_integrity.rpr` checks handbook entry identifiers, source citations, asset references and curriculum prerequisite references. It flags unsupported claims of official certification authority.

The module does not publish files or change the editorial status of content. Offline editions remain a publication plan until the handbook builder returns verifiable artifacts.

Run from the repository root:

```sh
python -m reaper --check reaper-ops/handbook_integrity.rpr
python -m reaper reaper-ops/test_handbook_integrity.rpr
```


The authored stance-triad semantic contract is checked separately from handbook integrity:

```sh
python -m reaper --check reaper-ops/stance_semantic_integrity.rpr
python -m reaper reaper-ops/test_stance_semantic_integrity.rpr
```
