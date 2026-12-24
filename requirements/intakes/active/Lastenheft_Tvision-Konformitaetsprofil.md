<!-- intake-authoring:begin -->
# Lastenheft TVR01: Produktvertrag und tvision-Konformitätsprofil

## Requirements intake: Product contract and tvision conformance profile

## Einstieg / Getting started

Dieses Lastenheft beschreibt Etappe TVR01. Spec Kit führt vom Auftrag zur
Beschreibung (`spec.md`), zum Plan (`plan.md`) und zu einzelnen Aufgaben
(`tasks.md`). Vorkenntnisse sind nicht nötig. Die Intake-ID kennzeichnet
den Auftrag. PromptState nennt den Vorlagenstatus. Enabled bedeutet, dass die Befehle vollständig vorliegen. Erst die Veröffentlichung, eine bestandene Serienprüfung und ein ausdrücklicher Auftrag erlauben ihre Nutzung. FR bezeichnet eine Pflicht, AC den
Prüffall dazu. API bedeutet öffentliche Programmierschnittstelle. Das [Glossar](../series/tvision-realignment/terms.md) erklärt weitere Begriffe.
Ein Profil ordnet die Regeln für das Framework, also die wiederverwendbaren Bausteine, ihren Prüfungen zu. Ein Pin bezeichnet einen festen Quellstand. Ein Header beschreibt verfügbare Typen und Funktionen.

This intake describes stage TVR01. Spec Kit turns a request into a specification,
plan and tasks. No prior experience is required. Intake ID identifies the
request. PromptState describes the templates. Enabled means both commands are complete. Use requires publication, a passing series review and an explicit request. FR means requirement and AC means acceptance check.
API means public programming interface. See the [glossary](../series/tvision-realignment/terms.md) for further terms. A profile links framework rules to tests. The framework supplies reusable components. A pin identifies a fixed revision. Headers describe types and functions.

**Status:** ReadyForReview
**PromptState:** Enabled
**Profil / Profile:** level2-lastenheft
**Intake-ID:** 0dc67322-b03f-406b-8234-100000000001
**Zielpfad / Target:** `requirements/intakes/active/Lastenheft_Tvision-Konformitaetsprofil.md`
**Feature-Nummer / Feature number:** Noch nicht vergeben / Unassigned
**Zielgruppe / Audience:** Maintainer, Reviewer und die Ausbildungsberufe ab dem ersten Jahr / Maintainers, reviewers, and first-year IT apprentices

## Zweck / Purpose

Das relevante tvision-Framework am genehmigten Pin vollständig nach Familien erfassen und dem neuen TuiVision-Ziel zuordnen.

Inventory the relevant pinned tvision framework by family and map it to the new TuiVision target.

## Ausgangslage und Zielzustand / Current and target state

Die bestehende Implementierung und alte Audits beweisen den neuen Zielvertrag
noch nicht. Maßgeblich für diesen Auftrag sind IAD001–IAD016 in
[approved-decisions.md](../series/tvision-realignment/approved-decisions.md). Der Zielzustand wird durch
die folgenden Anforderungen und Abnahmeszenarien konkretisiert.

The existing implementation and earlier audits do not yet prove the new target.
This request is bound to IAD001–IAD016 in the approved decisions. Requirements and
acceptance scenarios below define its intended outcome.

## Umfang und Nichtziele / Scope and non-goals

Das relevante tvision-Framework am genehmigten Pin vollständig nach Familien erfassen und dem neuen TuiVision-Ziel zuordnen.

Inventory the relevant pinned tvision framework by family and map it to the new TuiVision target.

Kein Frameworkumbau, keine neue Runtime-Migration, kein erneuter Vollreview sämtlicher historischer Evidence.

No framework changes, new runtime migration, or full rerun of all historical evidence reviews.

## Anforderungen / Requirements

- **FR-001:** Das Konformitätsprofil MUSS Bedienung, Komponenten und öffentliche API als getrennte Vergleichsachsen festlegen.

  The conformance profile MUST define interaction, components, and public API as separate comparison axes.

- **FR-002:** Jede Zeile C001–C048 und jede nachträglich hinzugekommene TuiVision-Typfamilie MUSS einem Lieferabschnitt und einem Zielentscheid zugeordnet werden.

  Every C001–C048 row and every later TuiVision type family MUST have an owning stage and target disposition.

- **FR-003:** Jede relevante Familie des gepinnten tvision-Bestands MUSS im Inventar enthalten sein. Fehlende TuiVision-Typen werden als neue Arbeit erfasst.

  Every relevant pinned tvision family MUST appear in the inventory. Absent TuiVision types become new work.

- **FR-004:** Übernommene tvision-Verträge MÜSSEN als TuiVision-Anforderungen formuliert werden. Bestehende Abweichungen werden im betroffenen Umfang neu bewertet.

  Adopted tvision contracts MUST become explicit TuiVision requirements. Earlier deviations are reassessed in the affected scope.

- **FR-005:** Jede API-Familie MUSS begründete C#-Anpassungen sowie betroffene Consumer, Tests und Migrationshinweise nennen.

  Each API family MUST state justified C# adaptations, affected consumers and tests, and migration guidance.

- **FR-006:** Die native Plattformgrenze MUSS C# mit gekapselten OS-Aufrufen erlauben und eine native tvision-Pflichtbibliothek ausschließen.

  The platform boundary MUST allow encapsulated native OS calls from C# and exclude a required native tvision library.

- **FR-007:** Das Profil MUSS macOS primär und natives Windows sowie WSL2/Ubuntu sekundär festlegen.

  The profile MUST make macOS primary and native Windows plus WSL2/Ubuntu secondary.

- **FR-008:** Die neue Reihe MUSS vor dem Evidence-Follow-up priorisiert werden. Relevante offene Findings bleiben vor jeder Etappe zu prüfen.

  The new series MUST take priority over the evidence follow-up. Relevant open findings remain subject to review before each stage.

- **FR-009:** Das Profil MUSS den tvision-Stand für Bedienung und API getrennt vom Terminal.Gui-Technikvergleich führen. Geänderte Referenzdateien erfordern eine Bewertung der betroffenen Verträge.

  The profile MUST separate tvision interaction and API contracts from the Terminal.Gui technical comparison. Assess the affected contracts for each changed reference file.

- **FR-010:** TVR01 MUSS die bereits abgenommene [Modulauswahl](../series/tvision-realignment/modules.md) für ein nahezu vollständiges tvdemo mit dem Freigabebeleg IAD016 abgleichen. Die bereits vereinbarte Shell ist als Pflichtfunktion für TVR08 einzutragen.

  TVR01 MUST check the approved [module selection](../series/tvision-realignment/modules.md) for a near-complete tvdemo against approval record IAD016. Include the agreed shell as mandatory for TVR08.

## Qualität, Sicherheit und Barrierefreiheit / Quality, security and accessibility

A11Y steht für Barrierefreiheit. WCAG benennt die dafür geprüften Regeln.
Ein Nachweis (Evidence) hält das Ergebnis fest. NIST SSDF beschreibt
sichere Entwicklung. CWE Top 25 nennt häufige Fehlerarten. Ein
[Begriffsverzeichnis](../series/tvision-realignment/terms.md) erklärt weitere Kürzel und Werkzeuge.

A11Y means accessibility. WCAG defines the criteria used here. Evidence
records a result. NIST SSDF covers secure development and CWE Top 25 lists
common weaknesses. The [glossary](../series/tvision-realignment/terms.md) explains further terms and tools.

Der [gemeinsame Vertrag](../series/tvision-realignment/common-contract.md) ist Bestandteil dieses
Auftrags. NIST SSDF und CWE Top 25 gelten. Native Aufrufe, Eingabegrenzen,
minimale Rechte, sichere Serialisierung und geschützte Zugangsdaten sind
verbindlich zu prüfen. SBOM/VEX/SLSA, ASVS, AI-SBOM, Zero Trust, SAMM und
regulatorische Anwendbarkeit werden dort mit Begründung zugeordnet. Jede spätere
plan.md/tasks.md nennt die betroffenen Nachweise und begründet N/A.

The shared contract forms part of this request. NIST SSDF and CWE Top 25 apply.
Review native calls, input boundaries, least privilege, safe serialization, and
credentials. The common matrix explains other standards and justified N/A.
Later plan.md/tasks.md files record applicable evidence and N/A reasons.

WCAG 2.2 AA gilt soweit anwendbar. Tastaturpfade, semantischer Text, Fokus,
Kontrast und textorientierte Alternativen gehören zur Abnahme. macOS ist primär;
natives Windows und WSL2/Ubuntu sind sekundär. Reale und simulierte Nachweise
bleiben getrennt. Das spätere Code-Gate nutzt TuiVision.sln und fünfmal mindestens
70 Prozent Line Coverage; DocFX-Regeneration erfordert DocFX-A11Y.

Apply relevant WCAG 2.2 AA keyboard, semantic text, focus, contrast, and text
alternatives. macOS is primary. Native Windows and WSL2/Ubuntu are secondary.
Keep real and simulated evidence separate. Later code gates use TuiVision.sln
and five coverage thresholds of at least 70 percent. Regenerated docs require A11Y.

## Quellen und bewusste Abweichungen / Sources and deliberate adaptations

tvision-Commit: `af3a4295a88502aef39fc7e2b238c7d078d34688`.
Terminal.Gui v2.6.0 (`5cc059119ba9d2c8d8d8db3bb2f7980d7cea6118`) dient dem
.NET-Technikvergleich in TVR02. Der [Quellenvergleich](../series/tvision-realignment/reference-review.md)
erläutert die Folgen für TVR01.

Verantwortung / Ownership — Überblick / Overview C001–C048.
Weitere Bezüge / Related inputs — F01–F16.

Terminal.Gui is an independent .NET driver reference for TVR02. The review
explains this stage’s scope. TuiVision retains its own public API and runtime.

Das [Inventar](../../tvision-conformance-inventory.json) ordnet die relevanten
Referenzpfade, aktuellen Verträge und TuiVision-Dateien zu. Moderne tvision-
Verträge werden als TuiVision-Anforderungen übernommen; C#-Lebensdauer,
Typsicherheit und begründete OS-Adapter dürfen von C++ abweichen. Relevante
historische .c/.cc-Dateien und nötige Header aus tv203s werden vor Umsetzung
read-only geprüft. Für Bereiche ohne historische Entsprechung wird N/A begründet.
Keine Quelle wird kopiert oder zeilenweise übersetzt.

The inventory maps reference paths, current contracts, and TuiVision files at
the exact tvision revision. Adopt target contracts as TuiVision requirements,
with justified C# lifetime, type-safety, and OS-adapter differences. Review
relevant historical implementation files and headers before implementation;
justify N/A for unrelated areas. Do not copy or translate source code.

## Abhängigkeiten und Risiken / Dependencies and risks

Vorgänger / Predecessors: **Keine fachlichen Vorgänger / No functional predecessor**.
Die Abhängigkeiten stehen im [Serienmanifest](../series/tvision-realignment/manifest.json).

```mermaid
flowchart LR
  A1["TVR01 Konformitaetsprofil"] --> B["Nachfolgende Etappen / Following stages"]
```

Textalternative: TVR01 legt das Zielprofil fest, auf dem alle späteren Etappen aufbauen.
Text alternative: TVR01 defines the target profile used by all following stages.

Ein reiner Dateikatalog beweist keine Vertragsgleichheit. Member-Verträge werden vor ihrer Implementierung konkretisiert und gegen reale Consumer geprüft.

A file catalog does not prove contract equality. Member contracts are refined before implementation and checked against real consumers.

## Erwartete Artefakte und Evidence / Expected artifacts and evidence

- Spätere Feature-Artefakte: spec.md, plan.md, tasks.md, Vertrags-/API-Mapping,
  benannte Tests, Plattform-/A11Y-Evidence und completion-report.md.
- Jede Evidence nennt Commit, Umgebung, Szenario, erwartetes Ergebnis,
  beobachtetes Ergebnis und Grenze. Alte Tests sind kein neuer Gleichheitsnachweis.
- Es gilt die gemeinsame Abnahmeregel. Ein offener oder fehlgeschlagener Pflichtfall sperrt die Abnahme.

English: Later feature artifacts include spec/plan/tasks, contract/API mapping,
tests, platform/A11Y evidence, and completion report. Bind evidence to commit,
environment, scenario, expectation, observation, and proof boundary. Old passing
tests are not new equivalence proof. Mandatory gaps or failures block acceptance.

## Messbare Abnahme / Measurable acceptance

- **AC-001:** Alle 48 Altvertrags-IDs sind eindeutig abgebildet. Sämtliche inventarisierten Header und aktuellen src-Dateien besitzen eine Zuständigkeit.

  All 48 previous contract IDs are uniquely mapped. Every inventoried header and current src file has an owner.

- **AC-002:** Jede Familie besitzt ein Ziel, einen Referenzpfad, einen Abnahmepfad und eine explizite Abweichungsentscheidung oder eine genau terminierte Vertiefung vor ihrer Umsetzung.

  Every family has a target, reference path, acceptance path, and explicit deviation decision or a defined pre-implementation refinement.

- **AC-003:** Die acht Texte stimmen mit Konstitution 1.21.0, den fünf aktiven Agentendateien, dem Profil und der Quellenregel in Ziel, Plattform und Befugnissen überein. Änderungen gegenüber dem bisherigen Inventar sind ausgewiesen.

  All eight texts agree with constitution 1.21.0, the five active agent files, profile and source policy on goals, platforms and authority. Inventory changes are explicit.

- **AC-004:** Die alten abgeschlossenen Serienmitglieder, Receipts und Auditdateien bleiben bytegleich.

  Old completed series members, receipts, and audit files remain byte-identical.

- **AC-005:** Alle 50 Pfade aus Audit 030 sind zugeordnet. 14 geänderte Pfade und 19 geänderte Header sind erkennbar. Ein vertauschter Dateibaum oder v1.9.0 als aktuelle Treiberreferenz führt zur Ablehnung.

  All 50 audit paths are mapped. The 14 changed paths and 19 changed headers are identifiable. A swapped tree or v1.9.0 as current driver reference fails validation.

- **AC-006:** Für den Abschluss von TVR01 muss die Dokumentation der abgenommenen Liste TVR-3 jeder Zeile Aufnahme, Anpassung oder Ausschluss, Grund, feste Quelle, Etappe und Prüffall zuordnen. Kein Eintrag bleibt offen. Version, Prüfsumme, verantwortliche Person und Datum sind für TVR08 hinterlegt. Eine Abweichung vom Beleg IAD016 sperrt den Abschluss.

  To complete TVR01, the record of approved list TVR-3 must show inclusion, adaptation or exclusion, reason, pinned source, stage and check per proposal. No entry is undecided. Record version, digest, owner and date for TVR08. A mismatch with IAD016 blocks completion.

- **AC-007:** Alle 48 Vertragszeilen haben genau eine verantwortliche Etappe. Nutzende Etappen sind getrennt erkennbar. Für jede Familie ist die Prüfung von Bedienung, Bausteinen und öffentlicher Schnittstelle beschrieben.

  Each of the 48 contract rows has one accountable stage. Other consumers are identified separately. Document interaction, component and public interface checks per family.

## Annahmen und Freigabegrenze / Assumptions and approval boundary

TVR01 dokumentiert die [abgenommene Modulliste](../series/tvision-realignment/modules.md) und prüft [IAD016](../series/tvision-realignment/module-approval.json).
Die Shell in TVR08 steht fest. Umgebungsstände, konkrete Schnittstellen und
benötigte Altdateien werden in den jeweiligen Etappen geklärt.
ReadyForReview bedeutet prüfbereit. Eine Kopie im Freigabepaket erlaubt
keinen Start. Erst nach Veröffentlichung die vollständige Serie prüfen.
Vor jedem Lauf die [Abhängigkeiten](../series/tvision-realignment/dependency-map.md),
die aktuellen Prüfsummen und den ausdrücklichen Auftrag kontrollieren.

TVR01 records the [approved list](../series/tvision-realignment/modules.md) and verifies [IAD016](../series/tvision-realignment/module-approval.json).
The TVR08 shell is agreed. Later stages specify environment versions,
interfaces and required legacy files. ReadyForReview means ready for review.
A staged copy cannot authorize a run. Review the complete published series.
Before any run verify dependencies, current hashes and explicit authority.

<!-- intake-authoring:prompts -->
## Spec-Kit-Prompts / Spec Kit prompts

### Beschreibung erstellen / Specify

<!-- spec-kit-command-id: speckit.specify -->
```text
$speckit-specify requirements/intakes/active/Lastenheft_Tvision-Konformitaetsprofil.md
Nur mit eigenem Auftrag, veröffentlichtem Ziel, aktuellem positivem Serienreview und erfüllten Voraussetzungen für TVR01. Sonst stoppen.
Nur die Spezifikation erstellen. Keine Implementierung, Folgestufe oder Remote-Aktion.
Require explicit authority, a published target, current passing series review and fulfilled prerequisites for TVR01. Otherwise stop.
Specification only. No implementation, next stage or remote action.
```

### Lokaler Ablauf / Autonomous

<!-- spec-kit-command-id: speckit.autonomous -->
```text
$speckit-autonomous requirements/intakes/active/Lastenheft_Tvision-Konformitaetsprofil.md
LocalImplementation
Nur nach ausdrücklichem Implementierungsauftrag für TVR01, veröffentlichtem Ziel, aktuellem positivem Serienreview und erfüllten Voraussetzungen. Sonst stoppen.
Nur lokal innerhalb dieses Auftrags arbeiten. Kein Push, PR, Merge, Umgehen von Regeln oder Start einer Folgeetappe.
Require an explicit implementation request for TVR01, a published target, current passing series review and fulfilled prerequisites. Otherwise stop.
Local work only. No push, pull request, merge, bypass or next stage.
```

<!-- intake-authoring:end -->
