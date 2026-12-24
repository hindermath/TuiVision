<!-- intake-authoring:begin -->
# Lastenheft TVR03: Interaktiver tvdemo-Kern und Framework-Kernsemantik

## Requirements intake: Interactive tvdemo core and framework core semantics

## Einstieg / Getting started

Dieses Lastenheft beschreibt Etappe TVR03. Spec Kit führt vom Auftrag zur
Beschreibung (`spec.md`), zum Plan (`plan.md`) und zu einzelnen Aufgaben
(`tasks.md`). Vorkenntnisse sind nicht nötig. Die Intake-ID kennzeichnet
den Auftrag. PromptState nennt den Vorlagenstatus. Enabled bedeutet, dass die Befehle vollständig vorliegen. Erst die Veröffentlichung, eine bestandene Serienprüfung und ein ausdrücklicher Auftrag erlauben ihre Nutzung. FR bezeichnet eine Pflicht, AC den
Prüffall dazu. API bedeutet öffentliche Programmierschnittstelle. Das [Glossar](../series/tvision-realignment/terms.md) erklärt weitere Begriffe.
Der Pilot ist die erste kleine Beispielanwendung. Fokus bestimmt, wer Tastatureingaben erhält. Ein modaler Dialog sperrt andere Fenster, ein modelloses Fenster lässt den Wechsel zu. Ein Ereignis beschreibt etwa einen Tastendruck.

This intake describes stage TVR03. Spec Kit turns a request into a specification,
plan and tasks. No prior experience is required. Intake ID identifies the
request. PromptState describes the templates. Enabled means both commands are complete. Use requires publication, a passing series review and an explicit request. FR means requirement and AC means acceptance check.
API means public programming interface. See the [glossary](../series/tvision-realignment/terms.md) for further terms. The pilot is the first small example. Focus determines who receives keyboard input. A modal dialog blocks other windows. A modeless window allows switching. An event can describe a key press.

**Status:** ReadyForReview
**PromptState:** Enabled
**Profil / Profile:** level2-lastenheft
**Intake-ID:** 0dc67322-b03f-406b-8234-100000000003
**Zielpfad / Target:** `requirements/intakes/active/Lastenheft_Tvision-Tvdemo-Kern.md`
**Feature-Nummer / Feature number:** Noch nicht vergeben / Unassigned
**Zielgruppe / Audience:** Maintainer, Reviewer und die Ausbildungsberufe ab dem ersten Jahr / Maintainers, reviewers, and first-year IT apprentices

## Zweck / Purpose

Menü, Statuszeile, Desktop, About, Calendar und Event Viewer über reale Framework-Komponenten als ersten Meilenstein liefern.

Deliver menu, status line, desktop, About, Calendar, and Event Viewer through real framework components as the first milestone.

## Ausgangslage und Zielzustand / Current and target state

Die bestehende Implementierung und alte Audits beweisen den neuen Zielvertrag
noch nicht. Maßgeblich für diesen Auftrag sind IAD001–IAD016 in
[approved-decisions.md](../series/tvision-realignment/approved-decisions.md). Der Zielzustand wird durch
die folgenden Anforderungen und Abnahmeszenarien konkretisiert.

The existing implementation and earlier audits do not yet prove the new target.
This request is bound to IAD001–IAD016 in the approved decisions. Requirements and
acceptance scenarios below define its intended outcome.

## Umfang und Nichtziele / Scope and non-goals

Menü, Statuszeile, Desktop, About, Calendar und Event Viewer über reale Framework-Komponenten als ersten Meilenstein liefern.

Deliver menu, status line, desktop, About, Calendar, and Event Viewer through real framework components as the first milestone.

Noch keine vollständige tvdemo, kein Rechner/Puzzle, kein Shell-Aufruf, kein Desktop-Speichern und kein vollständiges Hilfesystem.

Not the full tvdemo yet: no calculator/puzzle, shell command, desktop persistence, or full help system.

Die abgenommene Modulliste TVR-3 gilt für TVR03. Jede dieser
Etappe zugewiesene Funktion erhält den vereinbarten Bedienfall mit einem
beobachtbaren Ergebnis. Die gemeinsame Endprüfung erfolgt in TVR08.

The approved module list TVR-3 applies to TVR03. Check each assigned
function using its agreed interaction and observable outcome. TVR08 verifies
the integrated application.

## Anforderungen / Requirements

- **FR-001:** Der Pilot MUSS Menü- und Statusleiste, Desktop und mehrere Fenster über öffentliche TuiVision-APIs aufbauen.

  The pilot MUST build menu/status, desktop, and multiple windows through public TuiVision APIs.

- **FR-002:** Der Infodialog About MUSS modal sein. Kalender und Ereignisanzeige MÜSSEN zwei unterschiedliche modellose Fenster zeigen.

  About MUST be modal; Calendar and Event Viewer MUST demonstrate two distinct modeless windows.

- **FR-003:** Fensterwechsel, Fokus und Schließen MÜSSEN dem Original folgen. Verschieben, Größenänderung und Zoom richten sich nach dem jeweiligen Fenster. Automatische Anordnung bleibt ohne geeignete Fenster gesperrt.

  Switching, focus and closing MUST follow the reference. Move, resize and zoom depend on window capabilities. Automatic arrangement stays disabled without eligible windows.

- **FR-004:** Tastatur und unterstützte Mausaktionen MÜSSEN dieselben fachlichen Befehle erreichen. Abgefangene Hosttasten erhalten dokumentierte Alternativen.

  Keyboard and supported mouse actions MUST reach the same semantic commands. Intercepted host shortcuts receive documented alternatives.

- **FR-005:** Der Vergleich MUSS neben sichtbarem Verhalten auch die Verantwortung und Aufbauweise der verwendeten öffentlichen Komponenten prüfen.

  Comparison MUST examine public component responsibilities and construction as well as visible behavior.

- **FR-006:** Wiederverwendbare Fokus-, Fenster-, Menü- oder Eventlogik MUSS im Framework liegen. Lokale Demo-Ersatzlogik benötigt Abstellung vor Abnahme.

  Reusable focus, window, menu, or event logic MUST reside in the framework. Local substitute logic must be removed before acceptance.

- **FR-007:** Der erste Produktnachweis MUSS reale macOS-Bedienung sowie benannte Windows-/WSL-Kompatibilitätsergebnisse enthalten.

  The first product proof MUST include real macOS interaction and named Windows/WSL compatibility results.

- **FR-008:** Der Kalender MUSS Monatswechsel per Maus und Tastatur gleich ausführen und die gregorianische Schaltjahrregel einhalten.

  The calendar MUST navigate months consistently by mouse and keyboard and apply Gregorian leap-year rules.

- **FR-009:** Der erneute Aufruf der Ereignisanzeige MUSS die Ausgabe im selben Fenster pausieren und beim nächsten Aufruf fortsetzen.

  Calling Event Viewer again MUST pause output in the same window and resume it on the next call.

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
erläutert die Folgen für TVR03.

Verantwortung / Ownership — Pilot TVR03.
Weitere Bezüge / Related inputs — C013–C018, C035, C046–C048.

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

Vorgänger / Predecessors: **TVR02**.
Die Abhängigkeiten stehen im [Serienmanifest](../series/tvision-realignment/manifest.json).

```mermaid
flowchart LR
  A2["TVR02"] --> A3["TVR03"]
```

Textalternative: TVR03 benötigt die abgenommenen Ergebnisse von TVR02.
Text alternative: TVR03 requires accepted outputs from TVR02.

Ähnliche Bildschirmbilder können unterschiedliche Fokus- und Eventsemantik verdecken. Deshalb werden Zustände und Befehlsfolgen mitgeprüft.

Similar screens can hide different focus and event semantics, so states and command sequences are also checked.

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

- **AC-001:** Eine festgelegte Bedienfolge öffnet beide Fensterarten, wechselt Fokus, öffnet/schließt About und bestätigt die Modalsperre.

  A fixed interaction sequence opens both window types, changes focus, opens/closes About, and verifies modal blocking.

- **AC-002:** Den Kalender verschieben und schließen. Zoom und Änderung seiner Fenstergröße bleiben gesperrt. Die Ereignisanzeige verschieben, verkleinern, zoomen, zurücksetzen und schließen. Bei nur diesen Fenstertypen bleiben Kacheln (Tile) und Staffeln (Cascade) deaktiviert. Je Befehl Quelle, Erwartung und Beobachtung festhalten.

  Move and close Calendar. Its zoom and size change stay disabled. Move, shrink, zoom, restore and close Event Viewer. With only these window types, Tile and Cascade stay disabled. Record source, expectation and observation per command.

- **AC-003:** Ein lesbarer C#-Aufbau zeigt die tvision-nahen Komponenten ohne eigene Demo-Eventschleife.

  Readable C# construction shows tvision-aligned components without a separate demo event loop.

- **AC-004:** Automatisierte Zustands-, Ereignis- und Zellprüfungen sowie die reale macOS-Bedienung und die vereinbarten Prüfungen auf nativem Windows und WSL2/Ubuntu müssen getrennt bestanden sein. Ein fehlender Pflichtbeleg sperrt die Pilotabnahme.

  Automated state, event and cell checks, real macOS interaction and agreed native Windows and WSL2/Ubuntu checks must each pass. Missing mandatory evidence blocks pilot acceptance.

- **AC-005:** TVR04 bleibt gesperrt, bis alle Pilotpflichtfälle bestanden sind und die verantwortliche Person die Abnahme mit Verweisen auf die Prüfprotokolle dokumentiert.

  TVR04 remains blocked until all mandatory pilot cases pass and the owner records acceptance with links to the test records.

- **AC-006:** Im Dezember auf den rechten Monatspfeil klicken. Januar des Folgejahrs erscheint. Links klicken führt zurück. Dieselben Wechsel mit Plus oder Pfeil abwärts und Minus oder Pfeil aufwärts wiederholen. Links und rechts bezeichnen hier Mausziele. Februar 2000 zeigt 29 Tage, Februar 2100 genau 28.

  In December click the right month arrow for January of the next year. Click the left one to return. Repeat using plus or Down and minus or Up. Left and right refer to mouse targets. February has 29 days in 2000 and 28 in 2100.

- **AC-007:** Nach einem Terminal-Resize mit aktivem Kalender bleibt der Monat erhalten. About bindet den Fokus bis zum Schließen und gibt ihn dann an den Kalender zurück. Beim Beenden gelten die Wiederherstellungsprüfungen aus TVR02.

  Resizing preserves the active calendar month. About holds focus until closed, then returns it to the calendar. Apply TVR02 restoration checks on exit.

- **AC-008:** Ereignisanzeige öffnen, pausieren und fortsetzen. Ein künstlicher Tastendruck vor und nach der Pause erscheint jeweils einmal, während der Pause gar nicht. Es bleibt genau eine Ereignisanzeige geöffnet.

  Open, pause and resume Event Viewer. A synthetic key event before and after the pause appears once each. During the pause it is absent. Exactly one viewer stays open.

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
$speckit-specify requirements/intakes/active/Lastenheft_Tvision-Tvdemo-Kern.md
Nur mit eigenem Auftrag, veröffentlichtem Ziel, aktuellem positivem Serienreview und erfüllten Voraussetzungen für TVR03. Sonst stoppen.
Nur die Spezifikation erstellen. Keine Implementierung, Folgestufe oder Remote-Aktion.
Require explicit authority, a published target, current passing series review and fulfilled prerequisites for TVR03. Otherwise stop.
Specification only. No implementation, next stage or remote action.
```

### Lokaler Ablauf / Autonomous

<!-- spec-kit-command-id: speckit.autonomous -->
```text
$speckit-autonomous requirements/intakes/active/Lastenheft_Tvision-Tvdemo-Kern.md
LocalImplementation
Nur nach ausdrücklichem Implementierungsauftrag für TVR03, veröffentlichtem Ziel, aktuellem positivem Serienreview und erfüllten Voraussetzungen. Sonst stoppen.
Nur lokal innerhalb dieses Auftrags arbeiten. Kein Push, PR, Merge, Umgehen von Regeln oder Start einer Folgeetappe.
Require an explicit implementation request for TVR03, a published target, current passing series review and fulfilled prerequisites. Otherwise stop.
Local work only. No push, pull request, merge, bypass or next stage.
```

<!-- intake-authoring:end -->
