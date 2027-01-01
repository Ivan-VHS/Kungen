# Kungen — Sovereign Roadmap 2027.1

**Срез единого портфельного плана.** Самостоятельной дорожной картой этот файл не является.  
**Канонический источник:** [Ivan-VHS/Reaper / SOVEREIGN-ROADMAP.md](https://github.com/Ivan-VHS/Reaper/blob/main/SOVEREIGN-ROADMAP.md)  
**Машинный реестр:** [sovereign-roadmap.v1.json](https://github.com/Ivan-VHS/Reaper/blob/main/sovereign-roadmap.v1.json)  
**Локальная привязка:** sovereign-roadmap.binding.v1.json  
**Версия:** 2027.1 · **Репозиторий:** Ivan-VHS/Kungen

## Назначение и границы

**Роль:** Authored karate curriculum, handbook and safeguarding.  
**Фокус:** Karate school identity, methodology, curriculum, teaching materials, practice safety and governance.

- Identify authored methodology accurately; do not invent historical lineage claims.
- Keep safety, safeguarding, supervision and consent operational.
- Keep curriculum and external-recognition efforts as separate evidence tracks.
- Use accessible and reviewed multilingual material.

## Порядок портфеля

- **S0:** единая инвентаризация, владение, binding и консолидация документов.
- **S1:** семантика и toolchain Reaper.
- **S2:** типизированные межрепозиторные контракты и безопасная автоматизация.
- **S3:** нативная система, hardware и evidence.
- **S4:** исследовательские и производственные workbenches.
- **S5:** игровой движок и игра-клиент.
- **S6:** релизы, совместимость и независимая проверка.

Локальный список ниже показывает только задачи-владельцы этого репозитория. Зависимости и статусы синхронизируются с каноническим JSON. Нельзя переупорядочивать задачи локально или считать зависимость выполненной без receipt.

## Задачи репозитория

### KUNG-001 — Ratify authored methodology, terminology and source provenance
**Фаза:** S4 · **Статус:** planned  
**Зависимости:** нет  
**Приёмка:** clear distinction between authored material and historical claims

### KUNG-002 — Build traceable curriculum, lesson and assessment progression
**Фаза:** S4 · **Статус:** planned  
**Зависимости:** KUNG-001  
**Приёмка:** technique, objectives, prerequisites and instructor guidance linked

### KUNG-003 — Enforce safeguarding, supervision and training safety procedures
**Фаза:** S4 · **Статус:** planned  
**Зависимости:** KUNG-002  
**Приёмка:** risk review, consent, supervision and incident response checks

### KUNG-004 — Publish multilingual, accessible handbook and review evidence
**Фаза:** S6 · **Статус:** planned  
**Зависимости:** KUNG-001, KUNG-002, KUNG-003  
**Приёмка:** translation parity, link validation and versioned approvals

## Критерий завершения

Статус **verified** допустим только при наличии результата реализации на точном commit, свежих успешных обязательных checks и artifact/test evidence с SHA-256. Отсутствующие или устаревшие данные не являются PASS.

## Исполнение

Reaper формирует порядок и проверяет условия. Реализация производится в этом репозитории его нативными инструментами и языками. До прохождения S2 удалённое автономное изменение репозитория запрещено; локальные изменения — только на чистой topic branch с явным подтверждением, ограниченными путями и восстановлением.
