# Functional Compression Contract — Kungen

**Target:** Kungen learning, practice and curriculum records
**Status:** Four-stage metric engine and all 66 portfolio metric facades committed to the feature branch; CI pending; full caller audit remains.

Собрать 50+ одноцелевых показателей и проверок в четыре механизма, а конкретные диапазоны и названия метрик хранить в каталоге данных, а не в отдельных реализациях.

## Four public orchestration mechanisms

| Mechanism | Responsibility | Existing operation families absorbed |
|---|---|---|
| `resolve` | Проверить входные session/technique/kata/renkei IDs и загрузить канонические описания, интервалы и provenance. | duration/load/count validation, technique/kata lookup, record normalization, provenance validation |
| `plan` | Сформировать безопасный план практики по уровню, prerequisites, supervision, partner consent, recovery и progression. | session planning, kata/renkei progression, supervision admission, partner-safety checks, recovery planning |
| `execute` | Вычислить проверки и показатели из typed metric descriptors; не дублировать отдельный validator для каждого числового поля. | metric evaluation, bounds checking, deterministic load/tempo/rest calculations, learning readiness checks |
| `commit` | Записать журнал, progress, reflection, instructor review and curriculum evidence с привязкой к canonical IDs. | journal/progress write, review evidence, provenance receipt, publication projection |

## Implemented compression

- 66 numeric validators use the shared `resolve → plan → execute → commit` metric pipeline.
- Metric identifiers and accepted ranges are descriptors passed to the engine; no algorithm is duplicated per field.
- Public compatibility facades and original assertions remain in each metric file.

## Implementation owners

- `data/`
- `docs/method/`
- `docs/school/`
- `reaper/portfolio/`
- `reaper/portfolio/session/`
- `kata/`
- `kihon/`
- `kumite/`
- `progression/`
- `recovery/`
- `partner_consent/`
- `tools/`
- `tools/practice_journal.py`
- `data/governance/`
- `docs/practice/`
- `tests/`

## Non-negotiable guards

- 50+ числовых метрик становятся descriptor data, но не сливаются в функцию с десятками флагов.
- Throws, falls, locks, chokes and free sparring require supervision/partner-safety boundaries.
- Kata, bunkai and authored Renkei keep distinct provenance and uncertainty.
- Self-reflection, instructor assessment and external qualification remain separate.

## Migration order

1. Inventory exported functions and real call sites; separate wrappers, data/config and leaf algorithms.
2. Move repeated formats, presets, thresholds, units and profiles into typed registries.
3. Route public operations through the four mechanisms while retaining specialized handlers.
4. Add parity tests for normal, boundary, failure, determinism and compatibility cases.
5. Delete a duplicate public implementation only after proving it has no remaining callers and CI passes.

**Implementation status:** All 66 `reaper/portfolio/` numeric metric contracts now delegate to `metric_engine.rpr`. Original exported validator names, accepted ranges and assertion vectors remain. The supervised-session admission policy and its tests remain separate because they encode safety decisions, not numeric metrics. Full caller-graph review and green CI are still required before merge.