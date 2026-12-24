<!-- intake-authoring:begin -->
# Lastenheft TVR04: Vollständige View-, Desktop-, Menü- und Darstellungsverträge

## Requirements intake: Complete view, desktop, menu, and display contracts

## Einstieg / Getting started

Dieses Lastenheft beschreibt Etappe TVR04. Spec Kit führt vom Auftrag zur
Beschreibung (`spec.md`), zum Plan (`plan.md`) und zu einzelnen Aufgaben
(`tasks.md`). Vorkenntnisse sind nicht nötig. Die Intake-ID kennzeichnet
den Auftrag. PromptState nennt den Vorlagenstatus. Enabled bedeutet, dass die Befehle vollständig vorliegen. Erst die Veröffentlichung, eine bestandene Serienprüfung und ein ausdrücklicher Auftrag erlauben ihre Nutzung. FR bezeichnet eine Pflicht, AC den
Prüffall dazu. API bedeutet öffentliche Programmierschnittstelle. Das [Glossar](../series/tvision-realignment/terms.md) erklärt weitere Begriffe.
Eine View ist ein sichtbarer Baustein. Eine Gruppe enthält mehrere davon. Clipping begrenzt die Ausgabe auf den sichtbaren Bereich. Eine Zelle ist eine Zeichenposition im Terminal.

This intake describes stage TVR04. Spec Kit turns a request into a specification,
plan and tasks. No prior experience is required. Intake ID identifies the
request. PromptState describes the templates. Enabled means both commands are complete. Use requires publication, a passing series review and an explicit request. FR means requirement and AC means acceptance check.
API means public programming interface. See the [glossary](../series/tvision-realignment/terms.md) for further terms. A view is a visible component. A group contains several views. Clipping limits output to the visible area. A cell is one terminal position.

**Status:** ReadyForReview
**PromptState:** Enabled
**Profil / Profile:** level2-lastenheft
**Intake-ID:** 0dc67322-b03f-406b-8234-100000000004
**Zielpfad / Target:** `requirements/intakes/active/Lastenheft_Tvision-Views-Desktop-Darstellung.md`
**Feature-Nummer / Feature number:** Noch nicht vergeben / Unassigned
**Zielgruppe / Audience:** Maintainer, Reviewer und die Ausbildungsberufe ab dem ersten Jahr / Maintainers, reviewers, and first-year IT apprentices

## Zweck / Purpose

Die im Pilot begonnenen View-, Event-, Layout- und Darstellungsverantwortungen für den relevanten Frameworkbestand vervollständigen.

Complete the view, event, layout, and display responsibilities started in the pilot for the relevant framework surface.

## Ausgangslage und Zielzustand / Current and target state

Die bestehende Implementierung und alte Audits beweisen den neuen Zielvertrag
noch nicht. Maßgeblich für diesen Auftrag sind IAD001–IAD016 in
[approved-decisions.md](../series/tvision-realignment/approved-decisions.md). Der Zielzustand wird durch
die folgenden Anforderungen und Abnahmeszenarien konkretisiert.

The existing implementation and earlier audits do not yet prove the new target.
This request is bound to IAD001–IAD016 in the approved decisions. Requirements and
acceptance scenarios below define its intended outcome.

## Umfang und Nichtziele / Scope and non-goals

Die im Pilot begonnenen View-, Event-, Layout- und Darstellungsverantwortungen für den relevanten Frameworkbestand vervollständigen.

Complete the view, event, layout, and display responsibilities started in the pilot for the relevant framework surface.

Keine C++-Speicherlayoutidentität und keine neue Layoutsprache als Nebenprodukt.

No identical C++ memory layout or incidental new layout language.

Die abgenommene Modulliste TVR-3 gilt für TVR04. Jede dieser
Etappe zugewiesene Funktion erhält den vereinbarten Bedienfall mit einem
beobachtbaren Ergebnis. Die gemeinsame Endprüfung erfolgt in TVR08.

The approved module list TVR-3 applies to TVR04. Check each assigned
function using its agreed interaction and observable outcome. TVR08 verifies
the integrated application.

## Anforderungen / Requirements

- **FR-001:** Views und Gruppen MÜSSEN klare Besitz-, Einfüge-, Entferne- und Abschlussregeln sowie definierte Zustandsweitergabe besitzen.

  Views and groups MUST define ownership, insertion, removal, closure, and state propagation.

- **FR-002:** Eventrouting MUSS Pre-/Focused-/Post-Verantwortungen, Eventverbrauch und Befehlsverfügbarkeit eindeutig festlegen.

  Event routing MUST define pre/focused/post responsibilities, consumption, and command availability.

- **FR-003:** Fokusübergänge und Modalität MÜSSEN bei Verbergen, Deaktivieren, Entfernen oder Schließen konsistent bleiben.

  Focus transitions and modality MUST remain consistent when views are hidden, disabled, removed, or closed.

- **FR-004:** Koordinaten, Wachstum, Scrollen, Clipping und Überlagerung MÜSSEN an Rändern und nach Resize dem Zielprofil entsprechen.

  Coordinates, growth, scrolling, clipping, and overlap MUST meet the target at boundaries and after resize.

- **FR-005:** Menüs, Untermenüs, Statuszeile und Command-Zustände MÜSSEN mit demselben Befehlsmodell zusammenarbeiten.

  Menus, submenus, status line, and command state MUST share the same command model.

- **FR-006:** Unicode-Breite, kombinierende Zeichen, Cursor und Farben MÜSSEN an den benannten Terminalprofilen nachvollziehbar definiert sein.

  Unicode width, combining characters, cursor, and colors MUST be defined for the named terminal profiles.

- **FR-007:** Nur für die TVR04 zugeordneten Familien F01, F02, F03, F05 und F13 MÜSSEN fehlende Typen ergänzt oder als begründete Produktabweichungen genehmigt werden. Andere Etappen behalten ihre Zuständigkeit.

  For families F01, F02, F03, F05 and F13 assigned to TVR04, missing types MUST be added or approved as justified deviations. Other stages keep their responsibilities.

- **FR-008:** Der öffentliche Zellvertrag MUSS Zeichen, belegte Folgeposition, Farbe und Attribute unterscheiden. Terminalstandardfarbe und explizites Schwarz müssen unterscheidbar bleiben.

  The public cell contract MUST distinguish character, occupied trailing position, color and attributes. Terminal default color must remain distinct from explicit black.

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
erläutert die Folgen für TVR04.

Verantwortung / Ownership — C001–C018, C031–C033, C037.
Weitere Bezüge / Related inputs — C034–C036, C047.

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

Vorgänger / Predecessors: **TVR03**.
Die Abhängigkeiten stehen im [Serienmanifest](../series/tvision-realignment/manifest.json).

```mermaid
flowchart LR
  A3["TVR03"] --> A4["TVR04"]
```

Textalternative: TVR04 benötigt die abgenommenen Ergebnisse von TVR03.
Text alternative: TVR04 requires accepted outputs from TVR03.

Globale Zustände und Reentranz können mehrere Anwendungen oder Tests beeinflussen; Isolation und wiederholter Start müssen geprüft werden.

Global state and reentrancy can affect multiple applications or tests. Isolation and repeated startup must be checked.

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

- **AC-001:** Überlappende Fenster, verdeckte Teilbereiche, Randkoordinaten und wiederholtes Resize besitzen reproduzierbare Zustands-/Zellprüfungen.

  Overlapping windows, occluded regions, boundary coordinates, and repeated resize have reproducible state/cell checks.

- **AC-002:** Deaktivierte Befehle lösen keine Aktion aus. Freigegebene Befehle werden genau einmal verarbeitet.

  Disabled commands cause no action. Enabled commands are processed exactly once.

- **AC-003:** Fokus bleibt nach Entfernung der aktiven View auf einem gültigen erreichbaren Ziel.

  Focus remains on a valid reachable target after the active view is removed.

- **AC-004:** ASCII-, breite und kombinierende Zeichen besitzen benannte erwartete Zellen-/Cursorzustände oder belegte Capabilitygrenzen.

  ASCII, wide, and combining text has named expected cell/cursor states or evidenced capability limits.

- **AC-005:** In einem Profil mit Zellbreite zwei für 界 beginnt B in A界B bei Spalte 3 (ab 0). Nach vollständig neu gezeichneter Zeile AXB bleibt keine Folgeposition belegt. Standardfarbe und Schwarz liefern verschiedene Modellwerte.

  For a profile assigning two cells to 界, B in A界B starts at zero-based column 3. Redrawing the whole line as AXB clears the trailing position. Default color and black have distinct model values.

- **AC-006:** Zwei sichtbare und dafür freigegebene Testfenster im ausreichend großen Desktop kacheln und anschließend staffeln. Beide bleiben innerhalb der Fläche, zuerst ohne Überlappung, danach versetzt. Ein verborgenes und ein ungeeignetes Kontrollfenster bleiben unverändert. Kein Dateibetrachter nötig.

  Tile and then cascade two visible eligible test windows on a large enough desktop. Both stay inside the desktop, first without overlap and then offset. One hidden and one ineligible control window stay unchanged. No file viewer is required.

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
$speckit-specify requirements/intakes/active/Lastenheft_Tvision-Views-Desktop-Darstellung.md
Nur mit eigenem Auftrag, veröffentlichtem Ziel, aktuellem positivem Serienreview und erfüllten Voraussetzungen für TVR04. Sonst stoppen.
Nur die Spezifikation erstellen. Keine Implementierung, Folgestufe oder Remote-Aktion.
Require explicit authority, a published target, current passing series review and fulfilled prerequisites for TVR04. Otherwise stop.
Specification only. No implementation, next stage or remote action.
```

### Lokaler Ablauf / Autonomous

<!-- spec-kit-command-id: speckit.autonomous -->
```text
$speckit-autonomous requirements/intakes/active/Lastenheft_Tvision-Views-Desktop-Darstellung.md
LocalImplementation
Nur nach ausdrücklichem Implementierungsauftrag für TVR04, veröffentlichtem Ziel, aktuellem positivem Serienreview und erfüllten Voraussetzungen. Sonst stoppen.
Nur lokal innerhalb dieses Auftrags arbeiten. Kein Push, PR, Merge, Umgehen von Regeln oder Start einer Folgeetappe.
Require an explicit implementation request for TVR04, a published target, current passing series review and fulfilled prerequisites. Otherwise stop.
Local work only. No push, pull request, merge, bypass or next stage.
```

<!-- intake-authoring:end -->
