# Evidenz einer parallelen autonomen Kampagne / Parallel Autonomous Campaign Evidence

## Kampagne / Campaign

| Field | Value |
|---|---|
| Campaign ID | `[UUID]` |
| Manifest SHA-256 | `[sha256]` |
| Execution environment | `[native/container]` |
| Environment identifier | `[host platform or image digest]` |
| Agent family | `[agent]` |
| Policy override | `[authorizer, date, scope, expiry or N/A]` |
| Configured concurrency | `[count]` |
| Maximum observed concurrency | `[count]` |

## Worker / Workers

| Worker | Run ID | Repository | Head | Autonomous state | Gates | Result |
|---|---|---|---|---|---|---|
| `[id]` | `[UUID]` | `[repo]` | `[sha]` | `[path + hash]` | `[evidence]` | `[status]` |

## Uebergaben / Handoffs

| Producer | Consumer | Path | SHA-256 | Validation |
|---|---|---|---|---|
| `[worker]` | `[worker]` | `[path]` | `[sha256]` | `[Pass/Open]` |

## Konsolidierung / Consolidation

Die All-ready-Barriere, gegebenenfalls die menschliche Alternativauswahl, die
deterministische Merge-Reihenfolge, jeden exakt geprueften Head, Provider-
Preflights, Teilmerges, Stop/Resume und alle Post-Merge-Aktionen dokumentieren.
Evidenz beschreibt Berechtigung, erteilt sie aber nicht.

*Record the all-ready barrier, human alternative selection where applicable,
deterministic merge order, every exact reviewed head, provider preflights,
partial merges, stop/resume, and all post-merge actions. Evidence documents
authority but never grants it.*

## Nutzungshilfe / Reader help

DE: Mehrere autorisierte Feature-Läufe mit getrennten Arbeitskopien koordinieren. Diese Vorlage ist ein auszufüllender Starter, kein bestandener Nachweis. Vorhandene passende Evidence weiterverwenden.
Die bestehenden technischen Feldnamen und Statuswerte nicht übersetzen oder
nur zum Bestehen eines Tests verändern. Einführung, Begriffe, Beispiel,
Ergebnis und Fehlerhilfe stehen im [deutschen Leserpfad](https://github.com/hindermath/spec-kit-preset-parallel-autonomous-run-governance/blob/main/docs/user-guide.md).

EN: Coordinate multiple authorized feature runs with isolated working copies. This template is a starter to complete, not passed evidence. Reuse suitable existing evidence.
Keep technical field names and states unchanged; never alter them just to pass.
See the [English reader path](https://github.com/hindermath/spec-kit-preset-parallel-autonomous-run-governance/blob/main/docs/user-guide.EN.md)
for introduction, terms, example, result and troubleshooting.

## Optionale lokale Serie / Optional local series

Je Schritt `runId`, `featureInput`, `normalizedSha256`, `handoffPath` und
gegebenenfalls `handoffFiles` sowie `resourceKey` angeben. Vorgänger,
Versuch, Status, Werkzeug, Ergebnis und Rohprüfwerte getrennt belegen.
In `LocalImplementation` bleiben alle Schritte im selben Arbeitsordner.
Persönliche Abnahme, Veröffentlichung und Bereinigung separat entscheiden.

Per step supply `runId`, `featureInput`, `normalizedSha256`, `handoffPath`
and optional `handoffFiles` and `resourceKey`. Record predecessor, attempt,
status, tool, result and raw digests separately. In `LocalImplementation`
all steps share one worktree. Keep human acceptance, publication and cleanup
separate.

## Optionale Laufstatistik / Optional run statistics

DE: Bei aktivierter Statistik jede tatsächlich ausgeführte Aufgabe der Serie
mit Lauf-, Serien- und Feature-ID dem Kampagnen- und Worker-Ergebnis zuordnen.
SHA-256 von Laufzustand und Ergebnis sichern. Pro Feature einmal zählen.
Kampagnenhülle, geplante Zuweisung und Wiederholungsversuche zählen nicht.
Zeitliche Überschneidung allein belegt keinen Kampagnenlauf.

EN: When statistics are enabled, link each executed feature in a series by
run, series and feature ID to its campaign and worker result. Retain the state
and result SHA-256 digests. Count each feature once. Exclude campaign containers,
planned assignments and retries. Time overlap alone does not prove campaign execution.

DE: Bearbeitet ein Worker zwei Features nacheinander in einer Kampagne,
zählen zwei belegte Ausführungen als `parallel`. Ein bloß gestartetes drittes
Feature bleibt `started` mit Modus `unknown` und zählt noch nicht als
Ausführung. Behalte die Identität beim Worker-Wechsel. Prüfe die Originale
vor der Bereinigung. Die Vorlage startet keine Messung.

EN: When one worker executes two campaign features in sequence, both evidenced
executions count as `parallel`. A third feature that only started remains
`started` with mode `unknown` and does not count towards executions. Preserve
identity across worker changes. Verify originals before cleanup. This template
does not start measurement.

## Dokumentationsprüfung / Documentation review

DE: Vor dem Start je Worker oder Serienschritt `documentationWrites` angeben.
Gleiche Pfade nacheinander bearbeiten. Je Feature `documentation-impact.json`
bei der Planung und am fertigen Diff prüfen. Entscheidung, betroffene und
geprüfte Dokumente, Tests und offene Aufgaben festhalten. Ergebnis 1.2 über
`documentationImpactSha256` binden. Bei Resume gültige Versuche erhalten.
Vor Übergabe und Konsolidierung gemeinsame Dateien und Verweise erneut prüfen.
Bei fehlenden, widersprüchlichen oder veralteten Belegen anhalten.

EN: Declare `documentationWrites` per worker or series step before launch.
Serialize overlapping paths. Review each feature's `documentation-impact.json`
during planning and against the final diff. Record the decision, changed and
reviewed documents, checks and follow-ups. Bind result 1.2 using
`documentationImpactSha256`. Preserve valid attempts on resume. Recheck
shared files and references before handoff and consolidation. Stop on
missing, contradictory or stale evidence.
