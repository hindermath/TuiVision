# Intake Review Governance

<!-- current-package: 0.2.12 -->

[Anleitung auf Deutsch](docs/user-guide.md) · [English overview](README.EN.md) · [English guide](docs/user-guide.EN.md)

Finde Lücken und Widersprüche im Auftrag vor der Umsetzung.

<a id="preset-start"></a>

## Einstieg / Getting started

**v0.2.12** · Spec Kit `>=0.8.3` · Priorität / Priority **65**

1. Öffne den Hauptordner deines Spec-Kit-Projekts mit `.specify`. Prüfe den Pfad mit `Get-Location` in PowerShell 7 oder `pwd` in Bash.
2. Prüfe mit `specify preset list`, was bereits installiert ist. Wenn das Preset aufgelistet ist, vergleiche die Ausgabe von `specify preset info intake-review-governance` mit der [Paketbeschreibung](preset.yml).
3. Fehlt das Preset, prüfe die Voraussetzungen und das freigegebene Archiv vor der [Installation](#preset-install). Ist es vorhanden, beginne mit dem [Beispiel](docs/user-guide.md#example).

[Veröffentlichung](https://github.com/hindermath/spec-kit-preset-intake-review-governance/releases) · [Versionshinweise v0.2.12](docs/release-0.2.12-validation.md) · [Früherer Nachweis v0.2.6](docs/release-0.2.6-validation.md)

Installiere v0.2.12 erst, wenn die Version und ihr geprüftes Archiv auf der Release-Seite verfügbar sind.

Install v0.2.12 only once the release page lists this version and its verified archive.

**English**

Find gaps and conflicts in a request before implementation. Start in the project folder containing `.specify`. Check `specify preset list` before installing. [Follow the English instructions](README.EN.md) or [try the example](docs/user-guide.EN.md#example).

## Technische Referenz / Technical reference

Versionsangaben zu früheren Änderungen gelten für den jeweils genannten Stand. Das Paket und die installierte Version können voneinander abweichen.

Earlier changes apply to the versions named there. Your installation may differ from this package.

**Konsistenz zwischen Schnittstellen / Consistency across interfaces**

Vergleiche pro Anforderung die Voraussetzungen, Grenzwerte, erwarteten Ergebnisse und Korrekturschritte aller betroffenen Schnittstellen. Belege Widersprüche mit beiden Fundstellen. Fehlt ein prüfbares Abnahmekriterium oder ist ein Unterschied ungeklärt, fordere eine fachliche Entscheidung an. Lege keine Regel selbst fest.

<span lang="en">Compare prerequisites, boundaries, expected outcomes and recovery steps for each affected interface. Cite both sources of a contradiction. Request a domain decision for an unexplained difference or a missing testable acceptance criterion. Never choose the business rule automatically.</span>

Paketversion / Package version: **0.2.12**. Laufende `Active`-Serien mit
mindestens einem `Active`-Mitglied bleiben ohne weiteren `Eligible`-Kandidaten
gueltig; `eligibleCandidate` ist dann `N/A`. `Ready` verlangt weiterhin genau
einen Kandidaten. Mehrfachkandidaten, Hash-, Pfad- und Abhaengigkeitsfehler
bleiben gesperrt. Schema, Commands und Prioritaet bleiben gleich.

Running Active series with an Active member may have no additional Eligible
candidate. The candidate remains N/A; this grants no execution authority.
Ready still requires exactly one candidate, and all integrity checks remain.

Beispiel für das Zusammenspiel von Authoring 0.3.17, Review 0.2.12 und Sequencing 0.4.1. Das frühere Beispiel mit 0.3.10, 0.2.7 und 0.2.11 ist historisch. Die Versionsliste belegt keinen Feldtest.

Example with Authoring 0.3.17, Review 0.2.12 and Sequencing 0.4.1. The earlier example with 0.3.10, 0.2.7 and 0.2.11 is historical. A version list provides no field test evidence.

Fuer die Python-basierten Pruefungen eine gepflegte Python-Version verwenden.
macOS-System-Python 3.9 kann gueltige UTC-Zeitstempel mit sieben Nachkommastellen
abweisen. Die Release-Pruefung verwendet lokal Python 3.14 und in Intake-CI 3.12.
*Use a maintained Python runtime for Python-backed validation. macOS system
Python 3.9 can reject valid UTC timestamps with seven fractional digits.
Release validation uses Python 3.14 locally and 3.12 in Intake CI.*
Each preset remains independently installable; historical evidence is preserved.

Gemeinsame Konfigurationsvalidatoren akzeptieren auch die bereits etablierte,
leere `Idle`-Serie. `Idle` darf keine Ziele, Wurzeln oder Abhaengigkeiten
enthalten; DirectoryStrict verlangt zusaetzlich ein leeres aktives Inventar.
Indizes eigenstaendiger verschachtelter Git-Repositories sind keine Duplikate
des uebergeordneten Projekts. Gewoehnliche doppelte Indizes bleiben gesperrt.

*The shared validators also accept established empty Idle series, without
targets, roots or dependencies. DirectoryStrict additionally requires an
empty active inventory. Nested Git checkouts own their index; ordinary
duplicate indexes still fail. This aligns all three Intake presets.*

Version **0.2.3** schliesst physische
Collection-Aliase und unbekannte Lifecycle-Zustaende aus. Authoring prueft auch
bestehende Receipt-Ziele und Quellen vor dem Lesen gegen die Repository-Grenze.

This patch rejects physical collection aliases and unknown lifecycle states.
Authoring also checks existing receipt targets and sources for repository
containment before reading. Earlier feature versions below describe history.
See [boundary hardening](docs/lifecycle-boundary-hardening.md).

Optional, stackable intake-quality governance for GitHub Spec Kit. Version
`0.2.1` publishes the agent-neutral `model-routing.json` contract. Version
`0.2.0` provides three commands, eight templates, and read-only
Bash/PowerShell validators. Series reviews use a schema-1.1 request binding
with normalized SHA-256, explicit roots, complete target ordering, and
validated acyclic dependency edges. Single and Campaign schema 1.0 results
remain compatible. Recommended priority: `65`, between Agent Parity (`60`) and
Autonomous Run Governance (`70`). Spec Kit `>=0.8.3` is required.

Version `0.2.6` also reviews a project-declared learner contract. It verifies
audience and prior knowledge, first-use explanations, language and readability,
and text-first dependencies, status, decisions, and next actions without
making those project choices itself.

<a id="commands"></a>

## Befehle / Commands

### Einstieg und Ergebnisdateien / Getting Started and Result Files

Voraussetzung: initialisiertes Zielprojekt, Spec Kit `>=0.8.3`, eindeutige
Intake-/Serien-/Kampagnenziele und relevante Policy. Das [Manifest](preset.yml)
liefert eigene Commands und Policy-, Request-, Result-, Report-, Checklisten-
und Runbook-Starter. Installation erstellt keinen fertigen Review und
aktiviert keinen projektweiten Pflicht-Gate ohne dessen Policy.

*Prerequisites: initialized target project, Spec Kit >=0.8.3, explicit
single/series/campaign targets and policy. The [manifest](preset.yml) supplies
standalone commands and policy, request, result, report, checklist/runbook
starters. Installation creates no completed review or policy activation.*

„Read-only Review“ schützt die Intake-Zieldateien: Die Review-Anweisungen
verlangen Result und Report außerhalb dieser Ziele. Status und Validatoren
prüfen lesend. Repair benötigt Änderungsautorität und vollständigen Re-Review.
Ein Starter ist noch kein Review-Ergebnis.

*Read-only review protects intake targets: review instructions require result
and report outside those targets. Status/validators inspect without writes.
Repair needs mutation authority and full re-review. A starter is not a result.*

Beispiel in der Agentenoberfläche / Example agent invocation:

```text
DE: $speckit-intake-review Pruefe intakes/order-import-validation.md im
Modus Single. Veraendere den Intake nicht; benenne Result-/Report-Pfade.
EN: $speckit-intake-review Review intakes/order-import-validation.md in
Single mode. Preserve the intake; report result and report paths.
```

Findings behandeln, notwendige Reparatur separat beauftragen, danach mit
`$speckit-intake-review-status` die Frische prüfen. `ReadyWithAcceptedRisks`
braucht menschliche Risikoannahme; auch `Ready` startet keine Folgephase.
Drift klären, statt Result-Hashes zum Bestehen umzuschreiben.

*Address findings, separately authorize repair, then check freshness with
intake-review-status. ReadyWithAcceptedRisks needs human risk acceptance;
even Ready starts no next phase. Resolve drift, never forge result hashes.*

Priorität 65 startet keinen Review nach Authoring. Kleinere Zahlen haben
höhere Auflösungspriorität; Presets/Overrides können gleichnamige Starter
ersetzen. Eigene Reihenfolgen separat prüfen; Hashbindung, Frische und
Policy-Gates bleiben fachliche Bedingungen.

*Priority 65 does not execute review after authoring. Lower numbers have higher
precedence; presets/overrides can replace same-name starters. Check custom
orderings separately; hashes, freshness and policy gates remain requirements.*

Leserpfad / Reader path: [Install](#install) → [Commands](#commands) →
[Safety](#safety) → [Completed Series](#abgeschlossene-serien--completed-series).

- `$speckit-intake-review`: read-only semantic review for a single intake,
  ordered series, or parallel campaign.
- `$speckit-intake-repair`: explicitly authorized repair followed by mandatory
  full re-review.
- `$speckit-intake-review-status`: read-only freshness and consumer-gate check.

<a id="install"></a>

<a id="preset-install"></a>

## Installation / Install

```bash
specify preset add --from https://github.com/hindermath/spec-kit-preset-intake-review-governance/archive/refs/tags/v0.2.12.zip --priority 65
specify preset list
specify preset resolve intake-review-policy-template
```

Das Projekt legt die Regeln für die Prüfung fest. Bei einer Kampagne gilt die Einstellung `intakeReview`.

Your project defines the review policy. Projects activate the gate through the policy template; campaigns may
activate it through their schema-1.2 `intakeReview` object.

<a id="safety"></a>

## Schutzregeln / Safety

Prüfung und Status lesen den Auftrag. Eine Reparatur braucht eine eigene Freigabe. Nur Menschen dürfen Restrisiken akzeptieren. Prüfe bei Serien die aktuelle Anfrage, die Reihenfolge und alle Abhängigkeiten.

Review and status never modify intake targets. Repair needs explicit mutation
authority. An agent cannot accept residual risk or invent an operator
exception. The validators are read-only and grant no delivery authority.

An accepted Series result must use schema 1.1 and bind its repository-relative
request through `requestEvidence`. The validators reject request drift,
identity or role mismatch, incomplete ordering, unknown or duplicate edges,
cycles, and roots that differ from the graph's zero-indegree targets.
<a id="requirements-collections--requirements-sammlungen"></a>

## Anforderungssammlungen / Requirements Collections

Version 0.2.1 reviews `requirements/intake-governance-config.json` schema 2.0
together with the selected intake or Series. It validates BCP-47 documentation
language, naming profile, portable artifact roles, resolved paths, computed
inventory, canonical index, hashes, receipts, references, and eligibility.
Implementation language and locale are not language evidence. `Ready` and
`Eligible` grant no implementation or remote permission.

*Version 0.2.1 prüft sprachbewusste Requirements-Sammlungen zusammen mit Intake
oder Series. Dokumentationssprache, Rollen, Pfade, Hashes, Referenzen und
Eligibility bleiben nachvollziehbar; Review-Erfolg ist keine Lieferfreigabe.*

## Abgeschlossene Serien / Completed Series

`Completed`-Mitglieder liegen in der konfigurierten Archivsammlung. Noch
nicht abgeschlossene Serienmitglieder liegen in der aktiven Sammlung;
Backlog und History sind keine ausfuehrbaren Serienquellen. Eine laufende
Serie darf archivierte Vorgaenger enthalten. Eine abgeschlossene Serie
behaelt ihre Mitglieder und hat null `Eligible`-Ziele (`eligibleCandidate: N/A`).

`activeIntakeCount` zaehlt die physischen passenden Dateien direkt in der
aktiven Sammlung; das zusaetzliche Feld `activeSeriesTargetCount` zaehlt nur
aktive Serienmitglieder. `seriesTargetCount` umfasst auch archivierte Mitglieder.
`SeriesManifest` erlaubt eigenstaendige aktive Intakes ausserhalb der Serie.
Ein fehlendes leeres Aktivverzeichnis zaehlt dort als null; ein Dateipfad statt
eines Verzeichnisses bleibt ungueltig. `DirectoryStrict` verlangt das aktive
Verzeichnis und gleicht dessen Bestand mit den aktiven Serienmitgliedern ab.

Die Pruefung meldet Status-/Ablagewidersprueche als `RIG017`, verschiebt aber
keine Dateien. Eine Korrektur benoetigt einen eigenen Aenderungsauftrag.

*Completed members belong to the configured archive. Non-completed members
belong to the active collection; backlog and history are not executable
sources. Active series may retain archived predecessors. Completed series
retain all members and expose no eligible candidate. Physical active files,
active series members, and all series members have separate counts.
SeriesManifest permits standalone active intakes and an absent empty active
directory. DirectoryStrict requires that directory and compares its contents
with active series members. RIG017 reports lifecycle mismatches without moving
files or granting repair authority.*

Pruefnachweis und Release-Grenzen / Validation and release boundaries: [Lifecycle evidence](docs/completed-series-lifecycle.md).

## Einsatz und Feldtests / Practical use and field testing

- **Praktischer Einsatz** — [Show-CommandTui400][practice-1] und [absdd-image-sandbox][practice-2] führen v0.2.9 als aktiviert.
- **Feldtest** — [Szenario A][practice-field] (`Positive`) mit C# auf macOS 27.2, .NET SDK 11.0.100, `LocalImplementation`. Vier geprüfte Lastenhefte erreichten Ready.
- **Kontinuierliche Verbesserung** — Nach unterschiedlichen Rechenergebnissen soll das Review Präzision und Rundung ausdrücklich prüfen. [Gegenproben im Runbook][practice-next-de]
- **Aussagegrenzen** — Die Register belegen die Installation. Szenario A nennt keine getestete Preset-Version. Die Ablehnung widersprüchlicher Anforderungen bleibt offen.

- **Practical use** — [Show-CommandTui400][practice-1] and [absdd-image-sandbox][practice-2] list v0.2.9 as enabled.
- **Field testing** — [Scenario A][practice-field] (`Positive`) with C# on macOS 27.2, .NET SDK 11.0.100, `LocalImplementation`. Four reviewed briefs reached Ready.
- **Continuous improvement** — After two results differed, reviewers should check precision and rounding explicitly. [Runbook follow-up checks][practice-next-en]
- **Evidence boundaries** — The registries establish installation. Scenario A does not identify the tested preset version. Rejection of conflicting requirements remains open.

[practice-1]: https://github.com/hindermath/Show-CommandTui400/blob/23ea9610ebe285dbbf437d86482b57db2714759b/.specify/presets/.registry
[practice-2]: https://github.com/hindermath/absdd-image-sandbox/blob/6b9d216d52f3e45bab8395c3b4827d6807e79c5e/.specify/presets/.registry
[practice-field]: https://github.com/hindermath/home-baseline/blob/13e2a2aea8d8a602f99ba8fcbbebb72129aa4f6b/docs/runbooks/preset-e2e/evidence/scenario-a-mac-b-csharp.md#evidence-intake-and-series
[practice-next-de]: https://github.com/hindermath/home-baseline/blob/aee99015dae1104203b55abf166aa67f89993fd1/docs/runbooks/preset-e2e/README.md#gegenproben-aus-dem-gemeinsamen-ac-lauf
[practice-next-en]: https://github.com/hindermath/home-baseline/blob/aee99015dae1104203b55abf166aa67f89993fd1/docs/runbooks/preset-e2e/README.md#follow-up-checks-from-the-joint-ac-run
