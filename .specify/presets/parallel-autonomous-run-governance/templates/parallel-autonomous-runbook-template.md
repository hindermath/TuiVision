# Runbook einer parallelen autonomen Kampagne / Parallel Autonomous Campaign Runbook

## Identitaet und Umfang / Identity and Scope

| Field | Value |
|---|---|
| Campaign ID | `[UUID]` |
| Topology | `[ReplicatedTargets/IndependentFeatures/AlternativeSolutions/Pipeline]` |
| Delivery mode | `[LocalImplementation/PublishPR/MergeAndSync]` |
| Maximum concurrency | `[1-3]` |
| Runner profile | `[profile]` |
| Execution environment | `[native/container + identifier]` |

## Berechtigung / Authority

Installation ist keine Ausfuehrungsberechtigung. Lokale, Publish-, Merge-,
Bypass-, Abbruch-, Secret- und Provider-Administrationsberechtigung getrennt
dokumentieren. Bei Unklarheit gilt `LocalImplementation`.

*Installation is not execution authority. Record current local, publish, merge,
bypass, cancellation, secret, and provider-administration authority separately.
Ambiguity defaults to `LocalImplementation`.*

## Richtlinienausnahme / Policy Exception

Bei einem ausdruecklichen Owner-Override Autor, Umfang, Grund,
Autorisierungsdatum, Ablaufbedingung und betroffene Regeln dokumentieren. Die
Ausnahme gilt nur fuer diese Kampagne.

*If the campaign uses an explicit owner override, record the authorizer, exact
scope, reason, authorization date, expiry condition, and policies affected.
The exception applies only to this campaign.*

## Isolation / Isolation

Each worker owns one branch and one linked worktree. Runtime logs, locks, and
local runner bindings stay outside tracked feature artifacts. The normal
checkout is never switched or reset.

Sequential workers in one repository may declare `baseWorkerId`. It must name
a direct dependency in the same repository. The coordinator creates the new
branch from that predecessor's validated exact head, not from a moving branch
name.

## Planung / Scheduling

Ordinary worker failures do not cancel unrelated running workers. Pipeline
descendants wait for validated immutable handoffs. Campaign-integrity,
security, permission, and evidence-integrity failures stop new scheduling.

## Stop und Resume / Stop and Resume

A cooperative stop prevents new workers and lets active workers reach their
safe boundary. After interruption, reconcile process outcome, Git state,
worker result, autonomous state, and evidence before retry.

## Konsolidierung / Consolidation

Alternative solutions require a named human selection. A `MergeAndSync`
campaign first publishes every worker. All workers must then pass provider,
exact-head, check, and review gates before the first deterministic merge.
Checkpoint every verified merge, revalidate remaining bases, and run only
manifest-declared idempotent post-merge actions before `Completed`.

## Kampagnenstart und Nachprüfung / Campaign start and recheck

DE: Ermittle pro Schritt `requiredDocumentationWrites` unabhängig aus Agentenregister,
Generatoren, Einstieg, Handbüchern, Architektur, Statistik und Prüfnachweisen. Vergleiche
vor Start mit `documentationWrites` und dem erlaubten Schreibumfang. Validiere den
benachbarten Autonomous-Prüfer mit `documentation-links`. Sperre gemeinsame Schreibziele.
Belege freie Plätze mit unabhängigen, bereiten Schritten bis zum Limit. Erst nach gültiger
kumulativer Prüfung, frischen Nachweisen und Übergabe den Nachfolger aktivieren.

Für eine Nachprüfung die alte Kampagne schreibgeschützt erhalten. Originalmanifest und
betroffene Übergabe per SHA-256 binden, neue Kampagne mit neuer ID und isolierter Basis auf
den betroffenen Schritt begrenzen. Keine Commit-Rechte ableiten. Im Bericht beide Ergebnisse
getrennt ausweisen.

EN: Derive `requiredDocumentationWrites` per step independently from the agent registry,
generators, entry points, guides, architecture, statistics and evidence. Compare it with
`documentationWrites` and the authorized write scope before launch. Verify the sibling
Autonomous validator supports `documentation-links`. Lock shared writes. Fill slots with
independent ready work up to the limit. Activate successors only after cumulative review,
fresh evidence and handoff pass.

Keep the prior campaign read-only. Bind the original manifest and affected handoff by
SHA-256. Limit the new campaign to the affected step with a new ID and isolated base. Infer
no commit authority. Report both outcomes separately.

## Dokumente vor der Übergabe / Documents before handoff

DE: Vergleiche bei Planung und Abschluss alle Leserwege mit dem Gesamtdiff seit dem
gebundenen Start. Je betroffenem Pfad genau ein Eigentümer in `affectedDocuments`. Ein
Eintrag in `reviewedDocuments` ist nur eine Prüfung. Geänderte Quelle separat als
`UpdateRequired` führen. Für `GeneratedUpdate` nur Ausgaben angeben, die Quelle in
`generatedSource.path` referenzieren. Nach dem Rendern Ausgabe neu lesen, Hash und relative
Ziele prüfen. Fehlende, ignorierte oder doppelt zugeordnete Pflichtdateien sperren die
Übergabe.

Prüfe Beispiele vom dokumentierten Startordner aus mit den ausgelieferten Dateien.
Vergleiche Ergebnis, Fehler, Korrektur und Ende. Protokolliere die beobachteten Werte. Nutze
vor jeder Übergabe dieselbe vertrauenswürdige 1.2-Prüfung wie beim Abschluss. Bei Korrektur
nur betroffene Prüfungen und Abhängigkeiten in einer neuen, separat autorisierten Kopie
unabhängig wiederholen. Originalstatus und Quittungen erhalten. Neue ID mit Vorgänger-ID,
Hash, Basis, Umfang und Anlass verknüpfen.

EN: At planning and closeout check reader paths against the cumulative diff from the bound
base. Assign one owner per affected path in `affectedDocuments`. Listing a file in
`reviewedDocuments` only records inspection. Give each edited source its own
`UpdateRequired` decision. List only outputs under `GeneratedUpdate` and reference the
source in `generatedSource.path`. Reopen rendered files, verify hashes and relative targets.
Missing, ignored or multiply assigned required files block handoff.

Exercise examples from the documented starting directory against shipped files. Record
observed success, error, correction and exit. Before each handoff use the same trusted 1.2
check as at closeout. For corrections independently repeat affected checks and their
dependants in a fresh, separately authorized copy. Preserve the original status and
receipts. Link the new ID to the former ID, digest, base, scope and reason.

## Fortschritt / Progress

DE: Lies den Status ohne Start, Schreibzugriff oder Bestätigung. Ergänze den gespeicherten
Zustand um die belegte Aktivität im Bericht. `Pending` wartet auf Abhängigkeiten, `Running`
arbeitet, `AwaitingEvidence` erwartet Nachweise, `AwaitingReview` eine unabhängige Prüfung
und `AwaitingApproval` eine konkrete Entscheidung. `Retrying` verlangt eine laufende
befristete Wiederholung. Trenne `PausedByUser`, `Blocked` und `Failed`. Bei technisch
`Completed` bleibt die persönliche Abnahme gegebenenfalls `AwaitingAcceptance`. Benenne
Beleg, letzte Aktion, Ursache und nächsten zulässigen Schritt. Der abgeleitete Wert erteilt
keine Rechte.

EN: Read status without launching, writing or approving. Report evidenced activity alongside
stored state. `Pending` waits for prerequisites, `Running` executes, `AwaitingEvidence`
needs evidence, `AwaitingReview` needs independent review and `AwaitingApproval` needs a
specific decision. Use `Retrying` only during a bounded retry. Distinguish `PausedByUser`,
`Blocked` and `Failed`. Technical `Completed` can still mean `AwaitingAcceptance` for
personal acceptance. Give evidence, last action, cause and next permitted step. Derived
progress grants no authority.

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
