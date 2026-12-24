<!-- intake-authoring:begin -->
# Lastenheft TVR07: Ressourcen, Hilfe und gezielte Formatmigration

## Requirements intake: Resources, help, and targeted format migration

## Einstieg / Getting started

Dieses Lastenheft beschreibt Etappe TVR07. Spec Kit führt vom Auftrag zur
Beschreibung (`spec.md`), zum Plan (`plan.md`) und zu einzelnen Aufgaben
(`tasks.md`). Vorkenntnisse sind nicht nötig. Die Intake-ID kennzeichnet
den Auftrag. PromptState nennt den Vorlagenstatus. Enabled bedeutet, dass die Befehle vollständig vorliegen. Erst die Veröffentlichung, eine bestandene Serienprüfung und ein ausdrücklicher Auftrag erlauben ihre Nutzung. FR bezeichnet eine Pflicht, AC den
Prüffall dazu. API bedeutet öffentliche Programmierschnittstelle. Das [Glossar](../series/tvision-realignment/terms.md) erklärt weitere Begriffe.
Ressourcen sind gespeicherte Anwendungsdaten. Ein Stream ist eine Folge von Daten. Beim Roundtrip werden Daten geschrieben und wieder eingelesen. Migration überführt benötigte Altdateien in ein nutzbares Format.

This intake describes stage TVR07. Spec Kit turns a request into a specification,
plan and tasks. No prior experience is required. Intake ID identifies the
request. PromptState describes the templates. Enabled means both commands are complete. Use requires publication, a passing series review and an explicit request. FR means requirement and AC means acceptance check.
API means public programming interface. See the [glossary](../series/tvision-realignment/terms.md) for further terms. Resources are stored application data. A stream is a sequence of data. A roundtrip writes and reads data back. Migration converts needed legacy files to a usable format.

**Status:** ReadyForReview
**PromptState:** Enabled
**Profil / Profile:** level2-lastenheft
**Intake-ID:** 0dc67322-b03f-406b-8234-100000000007
**Zielpfad / Target:** `requirements/intakes/active/Lastenheft_Tvision-Ressourcen-Hilfe.md`
**Feature-Nummer / Feature number:** Noch nicht vergeben / Unassigned
**Zielgruppe / Audience:** Maintainer, Reviewer und die Ausbildungsberufe ab dem ersten Jahr / Maintainers, reviewers, and first-year IT apprentices

## Zweck / Purpose

Ressourcen-/Stream- und Hilfefunktionen, benötigte Beschreibungspersistenz und gezielte Migrationen angleichen.

Align resources/streams and help, required description persistence, and targeted migrations.

## Ausgangslage und Zielzustand / Current and target state

Die bestehende Implementierung und alte Audits beweisen den neuen Zielvertrag
noch nicht. Maßgeblich für diesen Auftrag sind IAD001–IAD016 in
[approved-decisions.md](../series/tvision-realignment/approved-decisions.md). Der Zielzustand wird durch
die folgenden Anforderungen und Abnahmeszenarien konkretisiert.

The existing implementation and earlier audits do not yet prove the new target.
This request is bound to IAD001–IAD016 in the approved decisions. Requirements and
acceptance scenarios below define its intended outcome.

## Umfang und Nichtziele / Scope and non-goals

Ressourcen-/Stream- und Hilfefunktionen, benötigte Beschreibungspersistenz und gezielte Migrationen angleichen.

Align resources/streams and help, required description persistence, and targeted migrations.

Keine pauschale Migration unbenutzter Altdateien, keine Rekonstruktion fehlender historischer Daten und kein beliebiger Objektgraph-Deserializer.

No blanket migration of unused files, reconstruction of missing historical data, or unrestricted object-graph deserializer.

Die abgenommene Modulliste TVR-3 gilt für TVR07. Jede dieser
Etappe zugewiesene Funktion erhält den vereinbarten Bedienfall mit einem
beobachtbaren Ergebnis. Die gemeinsame Endprüfung erfolgt in TVR08.

The approved module list TVR-3 applies to TVR07. Check each assigned
function using its agreed interaction and observable outcome. TVR08 verifies
the integrated application.

## Anforderungen / Requirements

- **FR-001:** Ressourcen, Registrierung, Referenzidentität und Versionen MÜSSEN einen expliziten modernen TuiVision-Vertrag besitzen.

  Resources, registration, reference identity, and versions MUST have an explicit modern TuiVision contract.

- **FR-002:** Hilfethemen, Compiler, Suche und kontextsensitive Anzeige MÜSSEN anhand realer Consumer-Szenarien geprüft werden.

  Help topics, compiler, lookup, and context display MUST be checked through real consumer scenarios.

- **FR-003:** Unbekannte Typen, Versionen, beschädigte Längen und übergroße Eingaben MÜSSEN sicher und ohne teilweise akzeptierten Zustand abgewiesen werden.

  Unknown types, versions, corrupt lengths, and oversized input MUST be rejected safely without partially accepted state.

- **FR-004:** Vor Formatänderungen MÜSSEN tatsächlich weiter benötigte Dateien inventarisiert und ihre Lese-/Konvertierungswege festgelegt werden.

  Before format changes, files still needed MUST be inventoried with defined read/conversion paths.

- **FR-005:** Eine allgemeine historische Binärkompatibilität darf nicht behauptet werden; API- und Formatbrüche MÜSSEN einzeln erklärt werden.

  General historical binary compatibility must not be claimed; API and format breaks MUST be explained individually.

- **FR-006:** Save/Reload für vereinbarte Menü-/Dialog-/Desktopbeschreibungen MUSS Laufzeitobjekte und persistierte Daten sauber trennen.

  Save/reload of agreed menu/dialog/desktop descriptions MUST separate runtime objects from persisted data.

- **FR-007:** Lokalisierung und History MÜSSEN der jeweiligen Vertragszuordnung folgen. Optionale TuiVision-Erweiterungen dürfen nicht als tvision-Paritätsnachweis zählen.

  Localization and history MUST follow their contract mapping. Optional TuiVision extensions must not count as tvision parity evidence.

- **FR-008:** Bei vereinbarter Speicherung von Statuszeilen MUSS das Laden Beschriftung, vollständige Tastenkombination und Befehl zusammen erhalten. Ohne Verbraucher ist die Auslassung zu begründen.

  When status-line persistence is in scope, loading MUST preserve the label, full key combination and command together. Document omission if no consumer needs it.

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
erläutert die Folgen für TVR07.

Verantwortung / Ownership — C025–C030.
Weitere Bezüge / Related inputs — C017–C018.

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

Vorgänger / Predecessors: **TVR05**.
Die Abhängigkeiten stehen im [Serienmanifest](../series/tvision-realignment/manifest.json).

```mermaid
flowchart LR
  A5["TVR05"] --> A7["TVR07"]
```

Textalternative: TVR07 benötigt die abgenommenen Ergebnisse von TVR05.
Text alternative: TVR07 requires accepted outputs from TVR05.

Unvertrauenswürdige Ressourcen können über Längen, Typregistrierung und Referenzen Angriffswege öffnen; Grenzen müssen vor dem Lesen gelten.

Untrusted resources may attack through sizes, type registration, and references. Limits must apply before reading.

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

- **AC-001:** Ein gültiger Ressourcen-Roundtrip erhält die vereinbarten Werte und Referenzidentitäten.

  A valid resource roundtrip preserves the agreed values and reference identity.

- **AC-002:** Jede als weiter benötigt inventarisierte Altdatei ist lesbar oder besitzt einen geprüften Migrationsweg.

  Every inventoried legacy file still needed is readable or has a tested migration path.

- **AC-003:** Ungültige Header, Typen, Versionen und Größen führen zu kontrollierter Ablehnung. Vor und nach jedem Versuch stimmen registrierte Objekte und bisherige Daten überein. Kein Teilzustand wird übernommen. Es gibt keinen unzulässigen Datei- oder Objektzugriff.

  Invalid headers, types, versions and sizes are rejected cleanly. Registered objects and previous data match before and after each attempt. No partial state or unauthorized access is allowed.

- **AC-004:** Kontexthilfe ist aus einer realen Anwendung per Tastatur erreichbar. Fehlende Themen werden verständlich behandelt.

  Context help is keyboard-accessible from a real application. Missing topics are handled clearly.

- **AC-005:** Zwei Statusbefehle mit derselben Grundtaste und unterschiedlichen Modifikatortasten lösen nach Speichern und Laden jeweils nur den zugehörigen Befehl aus. Ein abgeschnittener Datensatz wird verworfen. Ohne Speicherung ist der begründete Ausschluss im Inventar belegt.

  After saving and loading, two commands sharing a base key but using different modifiers each invoke only their own command. Reject a truncated record. If persistence is excluded, record the reason in the inventory.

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
$speckit-specify requirements/intakes/active/Lastenheft_Tvision-Ressourcen-Hilfe.md
Nur mit eigenem Auftrag, veröffentlichtem Ziel, aktuellem positivem Serienreview und erfüllten Voraussetzungen für TVR07. Sonst stoppen.
Nur die Spezifikation erstellen. Keine Implementierung, Folgestufe oder Remote-Aktion.
Require explicit authority, a published target, current passing series review and fulfilled prerequisites for TVR07. Otherwise stop.
Specification only. No implementation, next stage or remote action.
```

### Lokaler Ablauf / Autonomous

<!-- spec-kit-command-id: speckit.autonomous -->
```text
$speckit-autonomous requirements/intakes/active/Lastenheft_Tvision-Ressourcen-Hilfe.md
LocalImplementation
Nur nach ausdrücklichem Implementierungsauftrag für TVR07, veröffentlichtem Ziel, aktuellem positivem Serienreview und erfüllten Voraussetzungen. Sonst stoppen.
Nur lokal innerhalb dieses Auftrags arbeiten. Kein Push, PR, Merge, Umgehen von Regeln oder Start einer Folgeetappe.
Require an explicit implementation request for TVR07, a published target, current passing series review and fulfilled prerequisites. Otherwise stop.
Local work only. No push, pull request, merge, bypass or next stage.
```

<!-- intake-authoring:end -->
