<!-- intake-authoring:begin -->
# Lastenheft TVR05: Dialoge, Formulare und Standardcontrols

## Requirements intake: Dialogs, forms, and standard controls

## Einstieg / Getting started

Dieses Lastenheft beschreibt Etappe TVR05. Spec Kit führt vom Auftrag zur
Beschreibung (`spec.md`), zum Plan (`plan.md`) und zu einzelnen Aufgaben
(`tasks.md`). Vorkenntnisse sind nicht nötig. Die Intake-ID kennzeichnet
den Auftrag. PromptState nennt den Vorlagenstatus. Enabled bedeutet, dass die Befehle vollständig vorliegen. Erst die Veröffentlichung, eine bestandene Serienprüfung und ein ausdrücklicher Auftrag erlauben ihre Nutzung. FR bezeichnet eine Pflicht, AC den
Prüffall dazu. API bedeutet öffentliche Programmierschnittstelle. Das [Glossar](../series/tvision-realignment/terms.md) erklärt weitere Begriffe.
Ein Control ist ein Bedienelement. Ein Validator prüft Eingaben. Ein Mnemonic ist eine Buchstabentaste zur Auswahl. FormSession verwaltet Werte während der Bearbeitung.

This intake describes stage TVR05. Spec Kit turns a request into a specification,
plan and tasks. No prior experience is required. Intake ID identifies the
request. PromptState describes the templates. Enabled means both commands are complete. Use requires publication, a passing series review and an explicit request. FR means requirement and AC means acceptance check.
API means public programming interface. See the [glossary](../series/tvision-realignment/terms.md) for further terms. A control is an interface element. A validator checks input. A mnemonic is a shortcut letter. FormSession manages values during editing.

**Status:** ReadyForReview
**PromptState:** Enabled
**Profil / Profile:** level2-lastenheft
**Intake-ID:** 0dc67322-b03f-406b-8234-100000000005
**Zielpfad / Target:** `requirements/intakes/active/Lastenheft_Tvision-Dialoge-Controls.md`
**Feature-Nummer / Feature number:** Noch nicht vergeben / Unassigned
**Zielgruppe / Audience:** Maintainer, Reviewer und die Ausbildungsberufe ab dem ersten Jahr / Maintainers, reviewers, and first-year IT apprentices

## Zweck / Purpose

Standardcontrols, Dialog-/Dateiauswahl und Datenübernahme auf den neuen Zielvertrag ausrichten.

Align standard controls, dialog/file selection, and data transfer with the new target contract.

## Ausgangslage und Zielzustand / Current and target state

Die bestehende Implementierung und alte Audits beweisen den neuen Zielvertrag
noch nicht. Maßgeblich für diesen Auftrag sind IAD001–IAD016 in
[approved-decisions.md](../series/tvision-realignment/approved-decisions.md). Der Zielzustand wird durch
die folgenden Anforderungen und Abnahmeszenarien konkretisiert.

The existing implementation and earlier audits do not yet prove the new target.
This request is bound to IAD001–IAD016 in the approved decisions. Requirements and
acceptance scenarios below define its intended outcome.

## Umfang und Nichtziele / Scope and non-goals

Standardcontrols, Dialog-/Dateiauswahl und Datenübernahme auf den neuen Zielvertrag ausrichten.

Align standard controls, dialog/file selection, and data transfer with the new target contract.

Keine neue Anwendungsdomäne und keine pauschale Übernahme von Terminal.Gui-Widgetsemantik.

No new application domain or blanket adoption of Terminal.Gui widget semantics.

Die abgenommene Modulliste TVR-3 gilt für TVR05. Jede dieser
Etappe zugewiesene Funktion erhält den vereinbarten Bedienfall mit einem
beobachtbaren Ergebnis. Die gemeinsame Endprüfung erfolgt in TVR08.

The approved module list TVR-3 applies to TVR05. Check each assigned
function using its agreed interaction and observable outcome. TVR08 verifies
the integrated application.

## Anforderungen / Requirements

- **FR-001:** Buttons, Labels, Eingabe, Listen, Cluster, Scrollbars, History, Validatoren und relevante Baum-/Textcontrols MÜSSEN im Inventar abgedeckt sein.

  Buttons, labels, input, lists, clusters, scrollbars, history, validators, and relevant tree/text controls MUST be covered in the inventory.

- **FR-002:** Tab, Shift-Tab, Mnemonics, Default- und Cancel-Aktionen MÜSSEN den festgelegten Fokus- und Aktivierungsregeln folgen.

  Tab, Shift-Tab, mnemonics, default, and cancel actions MUST follow the defined focus and activation rules.

- **FR-003:** Dialoge MÜSSEN Eingabedaten übernehmen, validieren und bei Bestätigung oder Abbruch nach den vereinbarten tvision-Szenarien zurückgeben.

  Dialogs MUST accept, validate, and return input data on confirmation or cancellation according to the agreed tvision scenarios.

- **FR-004:** FormSession darf als C#-Erweiterung bestehen, sofern Standardabläufe dadurch nicht verändert werden. Abweichende Standardsemantik MUSS migriert oder ersetzt werden.

  FormSession may remain a C# extension if standard flows are preserved. Conflicting standard semantics MUST be migrated or replaced.

- **FR-005:** Datei-/Verzeichnisdialoge MÜSSEN Pfade, Rechtefehler, leere Listen und Auswahlgrenzen nachvollziehbar behandeln.

  File/directory dialogs MUST handle paths, permission errors, empty lists, and selection boundaries explicitly.

- **FR-006:** Labels, Zustände, Eingabefehler und Fokus MÜSSEN über semantischen Text erreichbar sein; Farbe allein darf keine Bedeutung tragen.

  Labels, state, validation errors, and focus MUST be available as semantic text. Color alone must not convey meaning.

- **FR-007:** Farbgruppen und Farblisten MÜSSEN leere oder nach einem Wechsel ungültige Einträge behandeln, ohne eine ungültige Auswahl zu melden.

  Color groups and item lists MUST handle empty or stale entries without announcing an invalid selection.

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
erläutert die Folgen für TVR05.

Verantwortung / Ownership — C019–C021.
Weitere Bezüge / Related inputs — C023, C027.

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

Vorgänger / Predecessors: **TVR04**.
Die Abhängigkeiten stehen im [Serienmanifest](../series/tvision-realignment/manifest.json).

```mermaid
flowchart LR
  A4["TVR04"] --> A5["TVR05"]
```

Textalternative: TVR05 benötigt die abgenommenen Ergebnisse von TVR04.
Text alternative: TVR05 requires accepted outputs from TVR04.

Transaktionale FormSession-Erweiterungen und historische getData/setData-Abläufe können kollidieren. Das Standardverhalten muss explizit dokumentiert werden.

Transactional FormSession extensions and historical getData/setData flows may conflict. Standard behavior must be explicit.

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

- **AC-001:** Ein über öffentliche APIs aufgebauter Dialog zeigt vollständige Tastaturnavigation, Bestätigen, Abbruch und ungültige Eingaben.

  A dialog built through public APIs demonstrates full keyboard navigation, confirm, cancel, and invalid input.

- **AC-002:** Mit bekanntem Anfangswert den Dialog öffnen. OK übernimmt den gültigen neuen Wert. Abbruch lässt den Anfangswert unverändert. Ungültige Eingabe hält den Dialog offen, nennt den Fehler in Textform und übernimmt keinen Wert.

  Start with a known value. OK commits a valid edit. Cancel preserves the initial value. Invalid input keeps the dialog open, explains the error in text and commits nothing.

- **AC-003:** Leere Listen, erste/letzte Auswahl, mehrzeiliger Text und nicht fokussierbare Controls besitzen Grenzprüfungen.

  Empty lists, first/last selection, multiline text, and non-focusable controls have boundary checks.

- **AC-004:** Dateiauswahl wird innerhalb kontrollierter Testverzeichnisse mit erlaubten und abgewiesenen Pfaden geprüft.

  File selection is checked in controlled test directories with allowed and rejected paths.

- **AC-005:** Nach Wechsel von einer Liste mit drei Einträgen und Auswahl 3 zu einer Liste mit einem Eintrag ist nur Eintrag 1 auswählbar. Bei leerer Liste entsteht kein Farbauswahlbefehl. Die Tastaturnavigation bleibt möglich.

  Switch from a three-item list with item 3 selected to a one-item list. Only item 1 is selectable. An empty list sends no color command and keyboard navigation remains available.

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
$speckit-specify requirements/intakes/active/Lastenheft_Tvision-Dialoge-Controls.md
Nur mit eigenem Auftrag, veröffentlichtem Ziel, aktuellem positivem Serienreview und erfüllten Voraussetzungen für TVR05. Sonst stoppen.
Nur die Spezifikation erstellen. Keine Implementierung, Folgestufe oder Remote-Aktion.
Require explicit authority, a published target, current passing series review and fulfilled prerequisites for TVR05. Otherwise stop.
Specification only. No implementation, next stage or remote action.
```

### Lokaler Ablauf / Autonomous

<!-- spec-kit-command-id: speckit.autonomous -->
```text
$speckit-autonomous requirements/intakes/active/Lastenheft_Tvision-Dialoge-Controls.md
LocalImplementation
Nur nach ausdrücklichem Implementierungsauftrag für TVR05, veröffentlichtem Ziel, aktuellem positivem Serienreview und erfüllten Voraussetzungen. Sonst stoppen.
Nur lokal innerhalb dieses Auftrags arbeiten. Kein Push, PR, Merge, Umgehen von Regeln oder Start einer Folgeetappe.
Require an explicit implementation request for TVR05, a published target, current passing series review and fulfilled prerequisites. Otherwise stop.
Local work only. No push, pull request, merge, bypass or next stage.
```

<!-- intake-authoring:end -->
