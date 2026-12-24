<!-- intake-authoring:begin -->
# Lastenheft TVR02: Host-Terminalbetrieb und Eingabegrundlage

## Requirements intake: Host terminal lifecycle and input foundation

## Einstieg / Getting started

Dieses Lastenheft beschreibt Etappe TVR02. Spec Kit führt vom Auftrag zur
Beschreibung (`spec.md`), zum Plan (`plan.md`) und zu einzelnen Aufgaben
(`tasks.md`). Vorkenntnisse sind nicht nötig. Die Intake-ID kennzeichnet
den Auftrag. PromptState nennt den Vorlagenstatus. Enabled bedeutet, dass die Befehle vollständig vorliegen. Erst die Veröffentlichung, eine bestandene Serienprüfung und ein ausdrücklicher Auftrag erlauben ihre Nutzung. FR bezeichnet eine Pflicht, AC den
Prüffall dazu. API bedeutet öffentliche Programmierschnittstelle. Das [Glossar](../series/tvision-realignment/terms.md) erklärt weitere Begriffe.
Der Host ist das System, in dem das Terminal läuft. Ein Adapter kapselt Aufrufe des Betriebssystems. Fallback bedeutet Ersatzweg, Resize eine Größenänderung. Ein Handle ist eine Kennung für eine Systemressource.

This intake describes stage TVR02. Spec Kit turns a request into a specification,
plan and tasks. No prior experience is required. Intake ID identifies the
request. PromptState describes the templates. Enabled means both commands are complete. Use requires publication, a passing series review and an explicit request. FR means requirement and AC means acceptance check.
API means public programming interface. See the [glossary](../series/tvision-realignment/terms.md) for further terms. The host runs the terminal. An adapter isolates operating system calls. A fallback is an alternative path. Resize means a size change. A handle identifies a system resource.

**Status:** ReadyForReview
**PromptState:** Enabled
**Profil / Profile:** level2-lastenheft
**Intake-ID:** 0dc67322-b03f-406b-8234-100000000002
**Zielpfad / Target:** `requirements/intakes/active/Lastenheft_Tvision-Host-Terminalbetrieb.md`
**Feature-Nummer / Feature number:** Noch nicht vergeben / Unassigned
**Zielgruppe / Audience:** Maintainer, Reviewer und die Ausbildungsberufe ab dem ersten Jahr / Maintainers, reviewers, and first-year IT apprentices

## Zweck / Purpose

Eine echte Host-Terminalanbindung als Grundlage des Piloten schaffen und deren Plattformgrenzen offenlegen.

Provide a real host terminal layer for the pilot and expose its platform boundaries.

## Ausgangslage und Zielzustand / Current and target state

Die bestehende Implementierung und alte Audits beweisen den neuen Zielvertrag
noch nicht. Maßgeblich für diesen Auftrag sind IAD001–IAD016 in
[approved-decisions.md](../series/tvision-realignment/approved-decisions.md). Der Zielzustand wird durch
die folgenden Anforderungen und Abnahmeszenarien konkretisiert.

The existing implementation and earlier audits do not yet prove the new target.
This request is bound to IAD001–IAD016 in the approved decisions. Requirements and
acceptance scenarios below define its intended outcome.

## Umfang und Nichtziele / Scope and non-goals

Eine echte Host-Terminalanbindung als Grundlage des Piloten schaffen und deren Plattformgrenzen offenlegen.

Provide a real host terminal layer for the pilot and expose its platform boundaries.

Keine Shell-/PTY-Funktion, keine terminalweite Administratorberechtigung, kein Ersatz der gesamten tvision-Plattformimplementierung.

No shell/PTY capability, terminal-wide administrator privilege, or wholesale replacement of tvision platform code.

Die abgenommene Modulliste TVR-3 gilt für TVR02. Jede dieser
Etappe zugewiesene Funktion erhält den vereinbarten Bedienfall mit einem
beobachtbaren Ergebnis. Die gemeinsame Endprüfung erfolgt in TVR08.

The approved module list TVR-3 applies to TVR02. Check each assigned
function using its agreed interaction and observable outcome. TVR08 verifies
the integrated application.

## Anforderungen / Requirements

- **FR-001:** Anwendungen MÜSSEN einen gemeinsamen Hostvertrag für Start, Eingabe, Ausgabe, Größe, Fähigkeiten und Beenden nutzen.

  Applications MUST use a shared host contract for startup, input, output, size, capabilities, and shutdown.

- **FR-002:** Tastatur, Maus und Terminal-Resize MÜSSEN in kanonische Framework-Ereignisse übersetzt werden; Rohdaten erreichen Controls nur validiert.

  Keyboard, mouse, and terminal resize MUST map to canonical framework events. Controls receive only validated raw input.

- **FR-003:** Native Aufrufe MÜSSEN begrenzte Puffer, geprüfte Längen, definierte Handle-Lebensdauer und nachvollziehbare Fehlerbehandlung besitzen.

  Native calls MUST use bounded buffers, checked lengths, defined handle lifetimes, and explicit error handling.

- **FR-004:** Terminalzustand und temporär aktivierte Modi MÜSSEN nach normalem Ende, fehlgeschlagener Initialisierung und kontrollierter Ausnahme wiederhergestellt werden.

  Terminal state and temporary modes MUST be restored after normal exit, failed initialization, and controlled exceptions.

- **FR-005:** Eingabe- und Ausgabearbeit MUSS abbrechbar sein. Eine dokumentierte Grenze legt das Verhalten bei unvollständigen Sequenzen und Beenden fest.

  Input and output work MUST be cancellable, with documented handling of incomplete sequences and shutdown.

- **FR-006:** Unsupported-, Fallback- und Fehlerzustände MÜSSEN sichtbar und testbar sein. Unterschiedliche Hostfähigkeiten dürfen nicht als voller Erfolg erscheinen.

  Unsupported, fallback, and error states MUST be visible and testable. Differing host capabilities must not be reported as full success.

- **FR-007:** Die Simulation TerminalSession DARF KEINEN realen Terminalnachweis ersetzen. Direkte Aufrufe des Betriebssystems sind ausschließlich in gekapselten C#-Plattformadaptern zulässig.

  TerminalSession emulation MUST NOT replace real terminal evidence. Direct operating system calls are permitted only in isolated C# platform adapters.

- **FR-008:** macOS MUSS zuerst geprüft werden. Natives Windows und WSL2/Ubuntu erhalten benannte sekundäre Profile und Ergebnisse.

  macOS MUST be checked first. Native Windows and WSL2/Ubuntu receive named secondary profiles and results.

- **FR-009:** Jedes Hostprofil MUSS Treiberwahl, Eingabeprüfung, Ereignisübergabe, Größenmessung, Ausgabe und Rückfallpfad getrennt ausweisen. Ein Rückfall darf keine Fähigkeit vortäuschen.

  Each host profile MUST identify driver selection, input validation, event delivery, size measurement, output and fallback separately. Fallback must report actual capabilities.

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
erläutert die Folgen für TVR02.

Verantwortung / Ownership — C034–C036, C039–C042.
Weitere Bezüge / Related inputs — C033.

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

Vorgänger / Predecessors: **TVR01**.
Die Abhängigkeiten stehen im [Serienmanifest](../series/tvision-realignment/manifest.json).

```mermaid
flowchart LR
  A1["TVR01"] --> A2["TVR02"]
```

Textalternative: TVR02 benötigt die abgenommenen Ergebnisse von TVR01.
Text alternative: TVR02 requires accepted outputs from TVR01.

Hostterminals können Tastenkombinationen abfangen. Das Profil muss eine erreichbare Alternativbedienung nennen; Prozessabbruch durch SIGKILL ist keine versprochene Cleanup-Garantie.

Host terminals may intercept shortcuts. Profiles must name an accessible alternative; SIGKILL termination has no promised cleanup guarantee.

### Vergleich am Host / Host comparison

| Umgebung / Host | Beobachtung DE | Observation EN |
| --- | --- | --- |
| macOS | Vor dem direkten Lesen den Eingabemodus sichern. Bei abgebrochenem Start und doppelter Bereinigung den vorherigen Zustand prüfen. | Save the input mode before direct reads. Check restoration on cancelled startup and repeated cleanup. |
| Windows | ANSI-Steuerfolgen und native Konsolenereignisse getrennt betrachten. Den tatsächlichen Weg der Größenmessung protokollieren. | Distinguish ANSI control sequences and native console records. Trace actual size detection. |
| WSL2/Ubuntu | Linux-Eingabe und Größenänderungen im konkreten Terminal prüfen. | Check Linux input and resize in the named terminal. |

Jeder Lauf nennt die gewünschte und tatsächlich aktive Auswahl. Wird ein
Systemaufruf abgewiesen, werden die eingeschränkte Funktion oder der kontrollierte
Abbruch mit Ursache belegt. Ein zweiter Treiber ist keine Voraussetzung.

Record the requested and actual selections. When a system call fails, show the
limited capability or controlled stop and reason. A second driver is optional.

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

- **AC-001:** Ein minimales Programm liest Text, Sondertasten und Maus, verarbeitet Resize und zeichnet einschließlich Randzellen nachvollziehbar.

  A minimal program reads text, special keys and mouse, handles resize, and renders edge cells correctly.

- **AC-002:** Normalende, Initialisierungsfehler und injizierte kontrollierte Ausnahme hinterlassen die zuvor erfassten veränderten Terminalmodi wiederhergestellt.

  Normal exit, initialization failure, and injected controlled exceptions restore the previously recorded terminal modes that were changed.

- **AC-003:** Fragmentierte, ungültige und übergroße Eingaben erzeugen keinen ungültigen Event und keinen unbegrenzten Ressourcenverbrauch.

  Fragmented, invalid, and oversized input creates no invalid event or unbounded resource consumption.

- **AC-004:** Reale Hostprotokolle nennen OS, Terminal, Architektur, Commit und Runtime. Simulierte Ergebnisse bleiben getrennt.

  Real host records name OS, terminal, architecture, commit, and runtime. Simulated results remain separate.

- **AC-005:** Je Host ist der tatsächlich gewählte Pfad belegt. Bei stabilen Messfolgen 80×25, 100×30, 100×30 nach dem Start in 80×25 entsteht genau ein Größenwechsel. Horizontale Radbewegungen ergeben bei Unterstützung links bzw. rechts, sonst eine dokumentierte Grenze.

  Record the selected path per host. Starting at 80×25, stable samples of 80×25, 100×30 and 100×30 produce one resize. Horizontal wheel events report left or right where supported. Otherwise document the limitation.

- **AC-006:** Eine Prüfung der Aufrufstellen belegt, dass Anwendung und Bedienelemente nur den gemeinsamen Hostvertrag nutzen. Jede direkte Systemanbindung liegt im benannten Adapter.

  Call-site review shows that applications and controls use only the shared host contract. Every direct system binding is in a named adapter.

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
$speckit-specify requirements/intakes/active/Lastenheft_Tvision-Host-Terminalbetrieb.md
Nur mit eigenem Auftrag, veröffentlichtem Ziel, aktuellem positivem Serienreview und erfüllten Voraussetzungen für TVR02. Sonst stoppen.
Nur die Spezifikation erstellen. Keine Implementierung, Folgestufe oder Remote-Aktion.
Require explicit authority, a published target, current passing series review and fulfilled prerequisites for TVR02. Otherwise stop.
Specification only. No implementation, next stage or remote action.
```

### Lokaler Ablauf / Autonomous

<!-- spec-kit-command-id: speckit.autonomous -->
```text
$speckit-autonomous requirements/intakes/active/Lastenheft_Tvision-Host-Terminalbetrieb.md
LocalImplementation
Nur nach ausdrücklichem Implementierungsauftrag für TVR02, veröffentlichtem Ziel, aktuellem positivem Serienreview und erfüllten Voraussetzungen. Sonst stoppen.
Nur lokal innerhalb dieses Auftrags arbeiten. Kein Push, PR, Merge, Umgehen von Regeln oder Start einer Folgeetappe.
Require an explicit implementation request for TVR02, a published target, current passing series review and fulfilled prerequisites. Otherwise stop.
Local work only. No push, pull request, merge, bypass or next stage.
```

<!-- intake-authoring:end -->
