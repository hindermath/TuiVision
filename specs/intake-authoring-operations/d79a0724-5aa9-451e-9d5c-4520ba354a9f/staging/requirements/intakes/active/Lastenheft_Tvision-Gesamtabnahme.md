<!-- intake-authoring:begin -->
# Lastenheft TVR08: Erweiterte Referenzanwendung und Gesamtabnahme

## Requirements intake: Extended reference application and overall acceptance

## Einstieg / Getting started

Dieses Lastenheft beschreibt Etappe TVR08. Spec Kit führt vom Auftrag zur
Beschreibung (`spec.md`), zum Plan (`plan.md`) und zu einzelnen Aufgaben
(`tasks.md`). Vorkenntnisse sind nicht nötig. Die Intake-ID kennzeichnet
den Auftrag. PromptState nennt den Vorlagenstatus. Enabled bedeutet, dass die Befehle vollständig vorliegen. Erst die Veröffentlichung, eine bestandene Serienprüfung und ein ausdrücklicher Auftrag erlauben ihre Nutzung. FR bezeichnet eine Pflicht, AC den
Prüffall dazu. API bedeutet öffentliche Programmierschnittstelle. Das [Glossar](../series/tvision-realignment/terms.md) erklärt weitere Begriffe.
Die Abnahme prüft die vereinbarten Ergebnisse. Ein Modul ist eine abgrenzbare Funktion. Ein Host ist das ausführende System. Eine Simulation bildet nur Teile davon nach.

This intake describes stage TVR08. Spec Kit turns a request into a specification,
plan and tasks. No prior experience is required. Intake ID identifies the
request. PromptState describes the templates. Enabled means both commands are complete. Use requires publication, a passing series review and an explicit request. FR means requirement and AC means acceptance check.
API means public programming interface. See the [glossary](../series/tvision-realignment/terms.md) for further terms. Acceptance checks agreed results. A module is one distinct function. A host runs the program. A simulation models only part of it.

**Status:** ReadyForReview
**PromptState:** Enabled
**Profil / Profile:** level2-lastenheft
**Intake-ID:** 0dc67322-b03f-406b-8234-100000000008
**Zielpfad / Target:** `requirements/intakes/active/Lastenheft_Tvision-Gesamtabnahme.md`
**Feature-Nummer / Feature number:** Noch nicht vergeben / Unassigned
**Zielgruppe / Audience:** Maintainer, Reviewer und die Ausbildungsberufe ab dem ersten Jahr / Maintainers, reviewers, and first-year IT apprentices

## Zweck / Purpose

Den vollständig zugeordneten relevanten Frameworkumfang und seine Referenzanwendungen abnehmen.

Accept the fully mapped relevant framework scope and its reference applications.

## Ausgangslage und Zielzustand / Current and target state

Die bestehende Implementierung und alte Audits beweisen den neuen Zielvertrag
noch nicht. Maßgeblich für diesen Auftrag sind IAD001–IAD016 in
[approved-decisions.md](../series/tvision-realignment/approved-decisions.md). Der Zielzustand wird durch
die folgenden Anforderungen und Abnahmeszenarien konkretisiert.

The existing implementation and earlier audits do not yet prove the new target.
This request is bound to IAD001–IAD016 in the approved decisions. Requirements and
acceptance scenarios below define its intended outcome.

## Umfang und Nichtziele / Scope and non-goals

Den vollständig zugeordneten relevanten Frameworkumfang und seine Referenzanwendungen abnehmen.

Accept the fully mapped relevant framework scope and its reference applications.

Keine implizite Paketveröffentlichung, kein Push/Merge und keine automatische Freigabe fremder Assurance-Programme.

No implicit package publication, push/merge, or automatic approval under external assurance programs.

Die abgenommene Modulliste TVR-3 gilt für TVR08. Jede dieser
Etappe zugewiesene Funktion erhält den vereinbarten Bedienfall mit einem
beobachtbaren Ergebnis. Die gemeinsame Endprüfung erfolgt in TVR08.

The approved module list TVR-3 applies to TVR08. Check each assigned
function using its agreed interaction and observable outcome. TVR08 verifies
the integrated application.

## Anforderungen / Requirements

- **FR-001:** Jede Inventarfamilie MUSS einen abgeschlossenen Lieferabschnitt oder eine ausdrücklich genehmigte Produktabweichung besitzen.

  Each inventory family MUST have a completed delivery stage or explicitly approved product deviation.

- **FR-002:** Die Anwendung MUSS alle gemäß IAD016 aufgenommenen [Module](../series/tvision-realignment/modules.md) integrieren. Die vereinbarte Shell ist verpflichtend. Der historische Videomodus ist ausgeschlossen.

  The application MUST integrate all [modules](../series/tvision-realignment/modules.md) approved under IAD016. The agreed shell is mandatory. Historical video mode is excluded.

- **FR-003:** macOS-Abnahme und sekundäre Windows-/WSL2-Ubuntu-Kompatibilität MÜSSEN pro Szenario mit Versions- und Commitbindung ausgewiesen werden.

  macOS acceptance and secondary Windows/WSL2-Ubuntu compatibility MUST be recorded per scenario with version and commit binding.

- **FR-004:** API-/Formatmigrationen, Beispiele und Lernmaterial MÜSSEN konsistent und Deutsch zuerst/Englisch danach dokumentiert sein.

  API/format migrations, examples, and learning material MUST be consistent and German-first/English-second.

- **FR-005:** Runtime-, A11Y-, Build-/Test-, Coverage- und Lieferkettennachweise MÜSSEN getrennt und mit offenen Grenzen dargestellt werden.

  Runtime, accessibility, build/test, coverage, and supply-chain evidence MUST be separated and state open limits.

- **FR-006:** Die Gesamtabnahme DARF weder native Linux-Hostabnahme aus WSL ableiten noch formale Security-/A11Y-Freigaben aus bloßen Testzahlen ableiten.

  Overall acceptance MUST NOT infer standalone native Linux acceptance from WSL or formal security/accessibility approval from test counts.

- **FR-007:** Ein vollständig abgeschlossener Featurelauf MUSS den vorgeschriebenen completion-report.md und den vollständigen Chatbericht liefern.

  A fully completed feature run MUST provide the required completion-report.md and full chat report.

- **FR-008:** Die Gesamtabnahme MUSS den Pilotablauf je tatsächlich verwendetem Hostpfad wiederholen und Abweichungen zwischen Vergleichsquelle, Simulation und Beobachtung ausweisen.

  Final acceptance MUST repeat the pilot on each actual host path and distinguish reference expectations, simulations and observations.

- **FR-009:** Die Anwendung MUSS „Shell öffnen“ anbieten. PowerShell 7 (`pwsh`) hat Vorrang. Fehlt sie, gilt Windows PowerShell (`powershell.exe`) auf nativem Windows und `bash` auf macOS und Unix einschließlich WSL2/Ubuntu.

  The application MUST offer Open shell. Prefer PowerShell 7 (`pwsh`). If absent use Windows PowerShell (`powershell.exe`) on native Windows and `bash` on macOS and Unix including WSL2/Ubuntu.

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
erläutert die Folgen für TVR08.

Verantwortung / Ownership — C038, C043–C048.
Weitere Bezüge / Related inputs — C033, C039–C042.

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

Vorgänger / Predecessors: **TVR06, TVR07**.
Die Abhängigkeiten stehen im [Serienmanifest](../series/tvision-realignment/manifest.json).

```mermaid
flowchart LR
  A6["TVR06"] --> A8["TVR08"]
  A7["TVR07"] --> A8["TVR08"]
```

Textalternative: TVR08 benötigt die abgenommenen Ergebnisse von TVR06, TVR07.
Text alternative: TVR08 requires accepted outputs from TVR06, TVR07.

Aggregierte Erfolgszahlen können fehlende reale Nachweise verdecken. Die Abschlussmatrix muss jede Nachweisart getrennt führen.

Aggregate success counts may hide missing real evidence. The final matrix must separate each proof type.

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

- **AC-001:** Alle Familien und vereinbarten Szenarien besitzen eindeutige Ergebnisse. Es gibt keine unzugeordneten Restfunktionen.

  All families and agreed scenarios have explicit outcomes. No residual function is unassigned.

- **AC-002:** Die fünf Assembly-Coverage-Grenzen von jeweils mindestens 70 Prozent und die erforderlichen Lösungsgates sind bestanden.

  The five assembly coverage thresholds of at least 70 percent and required solution checks pass.

- **AC-003:** Reale macOS-Bedienung und vereinbarte Kompatibilitätsfälle auf nativem Windows und WSL2/Ubuntu sind je Pflichtfall bestanden. Fehlende oder fehlgeschlagene Pflichtprüfungen sperren die Gesamtabnahme. Die verantwortliche Person dokumentiert die Entscheidung mit Protokollverweisen.

  Pass real macOS interaction and agreed native Windows and WSL2/Ubuntu compatibility cases for every mandatory scenario. Missing or failed mandatory checks block final acceptance. The owner records the decision with evidence links.

- **AC-004:** Releasebezogene Komponenten-/Provenienznachweise und erforderliche VEX-Entscheidungen sind mit dem abgegebenen Artefakt verbunden.

  Release component/provenance evidence and required VEX decisions are bound to the delivered artifact.

- **AC-005:** Bei geöffnetem Kalender die Terminalgröße ändern, About öffnen und schließen. Kalenderfokus und gewählter Monat bleiben erhalten. Nach regulärem Ende und nach kontrollierter Ausnahme in getrennten Läufen stimmen die geänderten Modi mit dem Ausgangszustand überein. Je ein Protokoll für macOS, natives Windows und WSL2/Ubuntu ist zugeordnet.

  Resize with the calendar open, then open and close About. Calendar focus and month are preserved. In separate normal and controlled failure runs, modified modes return to their initial values. Attach one record each for macOS, native Windows and WSL2/Ubuntu.

- **AC-006:** Version und Prüfsumme der in TVR01 nachgewiesenen Liste TVR-3 stimmen überein. Jede aufgenommene Funktion hat je vereinbartem Host einen bestandenen Bedienfall mit Soll und Ist. Für jede Auslassung liegt die genehmigte Entscheidung vor.

  Match the version and hash of list TVR-3 verified in TVR01. Each included function has a passing interaction case with expected and actual results per agreed host. Every omission has an approved decision.

- **AC-007:** Im Dateibetrachter zwei Dateien mit F3 öffnen, über das Menü kacheln und staffeln, mit F6 wechseln, mit F5 zoomen und schließen. Kalender und Ereignisanzeige bleiben von der Anordnung ausgenommen.

  Open two files in the viewer with F3, tile and cascade from the menu, switch with F6, zoom with F5 and close. Calendar and Event Viewer do not participate in arrangement.

- **AC-008:** Alle [Shell-Fälle](../series/tvision-realignment/modules.md) müssen auf macOS, nativem Windows und WSL2/Ubuntu bestehen. Bevorzugte Shell, Ausweichlösung, fehlende Programme, verweigerter Start und Rückkehr nach Größenänderung getrennt belegen.

  Pass all [shell cases](../series/tvision-realignment/modules.md) on macOS, native Windows and WSL2/Ubuntu. Record preferred shell, fallback, missing programs, denied start and return after resize separately.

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
$speckit-specify requirements/intakes/active/Lastenheft_Tvision-Gesamtabnahme.md
Nur mit eigenem Auftrag, veröffentlichtem Ziel, aktuellem positivem Serienreview und erfüllten Voraussetzungen für TVR08. Sonst stoppen.
Nur die Spezifikation erstellen. Keine Implementierung, Folgestufe oder Remote-Aktion.
Require explicit authority, a published target, current passing series review and fulfilled prerequisites for TVR08. Otherwise stop.
Specification only. No implementation, next stage or remote action.
```

### Lokaler Ablauf / Autonomous

<!-- spec-kit-command-id: speckit.autonomous -->
```text
$speckit-autonomous requirements/intakes/active/Lastenheft_Tvision-Gesamtabnahme.md
LocalImplementation
Nur nach ausdrücklichem Implementierungsauftrag für TVR08, veröffentlichtem Ziel, aktuellem positivem Serienreview und erfüllten Voraussetzungen. Sonst stoppen.
Nur lokal innerhalb dieses Auftrags arbeiten. Kein Push, PR, Merge, Umgehen von Regeln oder Start einer Folgeetappe.
Require an explicit implementation request for TVR08, a published target, current passing series review and fulfilled prerequisites. Otherwise stop.
Local work only. No push, pull request, merge, bypass or next stage.
```

<!-- intake-authoring:end -->
