<!-- intake-authoring:begin -->
# Lastenheft TVR06: Editor-, Datei- und Textanwendungen

## Requirements intake: Editor, file, and text applications

## Einstieg / Getting started

Dies ist Entwurf 3 für Etappe TVR06. Spec Kit führt vom Auftrag zur
Beschreibung (`spec.md`), zum Plan (`plan.md`) und zu einzelnen Aufgaben
(`tasks.md`). Vorkenntnisse sind nicht nötig. Die Intake-ID kennzeichnet
den Auftrag. PromptState zeigt, ob die Befehle nutzbar sind. Blocked heißt
gesperrt. Jetzt nur lesen und prüfen. FR bezeichnet eine Pflicht, AC den
Prüffall dazu. API bedeutet öffentliche Programmierschnittstelle. Das [Glossar](../../terms.md) erklärt weitere Begriffe.
TvEdit ist die Beispielanwendung zum Bearbeiten. Ein Consumer nutzt Bausteine des Frameworks. Clipboard bedeutet Zwischenablage, Undo macht eine Änderung rückgängig. Persistenz erhält Daten über das Programmende hinaus.

This is draft 3 for stage TVR06. Spec Kit turns a request into a specification,
plan and tasks. No prior experience is required. Intake ID identifies the
request. PromptState indicates whether commands can run. Blocked means
read and review only. FR means requirement and AC means acceptance check.
API means public programming interface. See the [glossary](../../terms.md) for further terms. TvEdit is the editing example. A consumer uses framework components. A clipboard transfers text. Undo reverses an edit. Persistence keeps data after exit.

**Status:** DraftForApproval — nicht aktiv / not active
**PromptState:** Blocked
**Profil / Profile:** level2-lastenheft
**Intake-ID:** 0dc67322-b03f-406b-8234-100000000006
**Vorgesehener Zielpfad / Intended target:** `requirements/intakes/active/Lastenheft_Tvision-Editor-Dateien.md`
**Feature-Nummer / Feature number:** Bei Aktivierung reservieren / Reserve on activation
**Zielgruppe / Audience:** Maintainer, Reviewer und die Ausbildungsberufe ab dem ersten Jahr / Maintainers, reviewers, and first-year IT apprentices

## Zweck / Purpose

Editor- und Dateifunktionen samt Clipboard über öffentliche Frameworkpfade und TvEdit als Consumer liefern.

Deliver editor/file features and clipboard through public framework paths with TvEdit as a consumer.

## Ausgangslage und Zielzustand / Current and target state

Die bestehende Implementierung und alte Audits beweisen den neuen Zielvertrag
noch nicht. Maßgeblich für diesen Entwurf sind IAD001–IAD015 in
[approved-decisions.md](../../approved-decisions.md). Der Zielzustand wird durch
die folgenden Anforderungen und Abnahmeszenarien konkretisiert.

The existing implementation and earlier audits do not yet prove the new target.
This draft is bound to IAD001–IAD015 in the approved decisions. Requirements and
acceptance scenarios below define its intended outcome.

## Umfang und Nichtziele / Scope and non-goals

Editor- und Dateifunktionen samt Clipboard über öffentliche Frameworkpfade und TvEdit als Consumer liefern.

Deliver editor/file features and clipboard through public framework paths with TvEdit as a consumer.

Kein allgemeiner Dateimanager, keine Shellintegration und keine versprochene Kompatibilität aller Altformate.

No general file manager, shell integration, or promised compatibility with every older format.

Die Modulliste ist noch offen. Nach der Freigabe in TVR01 gilt sie für TVR06. Jede dieser
Etappe zugewiesene Funktion erhält den vereinbarten Bedienfall mit einem
beobachtbaren Ergebnis. Die gemeinsame Endprüfung erfolgt in TVR08.

The module list is pending. Once approved in TVR01 it applies to TVR06. Check each assigned
function using its agreed interaction and observable outcome. TVR08 verifies
the integrated application.

## Anforderungen / Requirements

- **FR-001:** TEditor, TFileEditor und TEditWindow MÜSSEN Verantwortungen und öffentliche Verwendungsweise des Konformitätsprofils abdecken.

  TEditor, TFileEditor, and TEditWindow MUST cover the responsibilities and public usage in the conformance profile.

- **FR-002:** Öffnen, Bearbeiten, Speichern und Speichern unter MÜSSEN Erfolg, Abbruch und Fehler als getrennte Ergebnisse behandeln.

  Open, edit, save, and save-as MUST distinguish success, cancellation, and failure.

- **FR-003:** Auswahl, Suchen/Ersetzen und Undo MÜSSEN benannte Grenzfälle und Unicode-Text berücksichtigen.

  Selection, search/replace, and undo MUST cover named boundaries and Unicode text.

- **FR-004:** Bei geändertem Text MUSS der Editor Speichern, Verwerfen oder Abbrechen anbieten. Nur erfolgreiches Speichern oder ausdrückliches Verwerfen erlaubt das Schließen.

  For modified text the editor MUST offer save, discard or cancel. Only successful saving or explicit discard allows closing.

- **FR-005:** Internes und Host-Clipboard MÜSSEN getrennte Fähigkeiten besitzen. Fehlender Hostzugriff darf nicht als erfolgreicher Hosttransfer erscheinen.

  Internal and host clipboard MUST have distinct capabilities. Unavailable host access must not be reported as successful host transfer.

- **FR-006:** Dateizugriffe MÜSSEN validierte Pfade, begrenzte Datenmengen und nachvollziehbaren Umgang mit I/O-Fehlern verwenden.

  File access MUST use validated paths, bounded data sizes, and explicit I/O error handling.

- **FR-007:** Wortnavigation MUSS zusammenhängende Leerzeichen, Tabulatoren und Zeilenwechsel überspringen und Unterstriche im Bezeichner erhalten.

  Word navigation MUST skip consecutive spaces, tabs and line breaks and keep underscores within identifiers.

- **FR-008:** Extern geänderte Dateien und vorhandene Ziele bei „Speichern unter“ DÜRFEN NUR nach ausdrücklicher Zustimmung ersetzt werden.

  Externally changed files and existing save-as targets MUST NOT be replaced without explicit consent.

- **FR-009:** Falls freigegeben, MUSS der [Dateibetrachter](../../modules.md) Dateien nur lesend öffnen und die Anordnung der Fenster erlauben. Die Schreibtests bleiben Aufgabe von TvEdit.

  If approved, the [file viewer](../../modules.md) MUST open files read-only and support window arrangement. TvEdit owns the write tests.

## Qualität, Sicherheit und Barrierefreiheit / Quality, security and accessibility

A11Y steht für Barrierefreiheit. WCAG benennt die dafür geprüften Regeln.
Ein Nachweis (Evidence) hält das Ergebnis fest. NIST SSDF beschreibt
sichere Entwicklung. CWE Top 25 nennt häufige Fehlerarten. Ein
[Begriffsverzeichnis](../../terms.md) erklärt weitere Kürzel und Werkzeuge.

A11Y means accessibility. WCAG defines the criteria used here. Evidence
records a result. NIST SSDF covers secure development and CWE Top 25 lists
common weaknesses. The [glossary](../../terms.md) explains further terms and tools.

Der [gemeinsame Vertrag](../../common-contract.md) ist Bestandteil dieses
Entwurfs. NIST SSDF und CWE Top 25 gelten. Native Aufrufe, Eingabegrenzen,
minimale Rechte, sichere Serialisierung und geschützte Zugangsdaten sind
verbindlich zu prüfen. SBOM/VEX/SLSA, ASVS, AI-SBOM, Zero Trust, SAMM und
regulatorische Anwendbarkeit werden dort mit Begründung zugeordnet. Jede spätere
plan.md/tasks.md nennt die betroffenen Nachweise und begründet N/A.

The shared contract forms part of this draft. NIST SSDF and CWE Top 25 apply.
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
.NET-Technikvergleich in TVR02. Der [Quellenvergleich](../../reference-review.md)
erläutert die Folgen für TVR06.

Verantwortung / Ownership — C022–C024.
Weitere Bezüge / Related inputs — C019–C021.

Terminal.Gui is an independent .NET driver reference for TVR02. The review
explains this stage’s scope. TuiVision retains its own public API and runtime.

Das [Inventar](../../conformance-inventory.json) ordnet die relevanten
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
Die Abhängigkeiten stehen im [Serienvorschlag](../../series-proposal.json).

```mermaid
flowchart LR
  A5["TVR05"] --> A6["TVR06"]
```

Textalternative: TVR06 benötigt die abgenommenen Ergebnisse von TVR05.
Text alternative: TVR06 requires accepted outputs from TVR05.

Externe Dateiänderungen, Codierung und Clipboard-Fehler können Nutzertext gefährden; Konfliktfälle brauchen explizite Ergebnisse.

External file changes, encoding, and clipboard failures can endanger user text. Conflicts need explicit outcomes.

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

- **AC-001:** TvEdit öffnet, bearbeitet und speichert eine kontrollierte Testdatei über die sichtbaren Bedienpfade.

  TvEdit opens, edits, and saves a controlled test file through visible interaction paths.

- **AC-002:** Abbruch, fehlende Rechte und ein simulierter Schreibfehler nach Teilfortschritt melden keinen Erfolg. Die bisherige Zieldatei bleibt bytegleich. Eine neue Datei erscheint nicht als teilweise geschriebenes Ziel. Andere Dateien bleiben unverändert. Der bearbeitete Text bleibt geöffnet und als geändert markiert.

  Cancellation, denied access and a simulated failure partway through saving never report success. Preserve the existing target byte for byte. Never expose a partial new target. Leave other files untouched. Keep edits open and marked modified.

- **AC-003:** Suchen/Ersetzen, Undo, Auswahl und Clipboard besitzen positive und negative Szenarien.

  Search/replace, undo, selection, and clipboard have positive and negative scenarios.

- **AC-004:** Ressourcenpersistenz wird nur dann zur harten Voraussetzung, wenn ein festgelegter Editor-Consumer sie benötigt.

  Resource persistence becomes a hard prerequisite only when a defined editor consumer needs it.

- **AC-005:** In `a_b  cd` führt das nächste Wort von Position 0 nach 5 und das vorige zurück nach 0. Bei Tabulator und Zeilenwechsel zwischen den Wörtern werden dieselben Wortanfänge erreicht. An den Dokumentgrenzen bleibt der Cursor gültig.

  In `a_b  cd` next word moves from offset 0 to 5 and previous word returns to 0. With tab and newline separators the same word starts are reached. The cursor stays valid at document boundaries.

- **AC-006:** Eine Testdatei bearbeiten und danach extern ändern. Das Überschreiben ablehnen. Mit einem vorhandenen anderen Ziel bei „Speichern unter“ wiederholen. In beiden Fällen bleiben Zieldaten, Dateizuordnung und ungespeicherte Eingabe erhalten. In getrennten Erfolgsfällen die Ersetzung bestätigen und das Ergebnis erneut öffnen.

  Edit a test file and change it externally. Decline overwrite. Repeat with another existing save-as target. Preserve target bytes, document association and pending edits in both cases. In separate success cases confirm replacement and reopen the saved data.

- **AC-007:** Beim Schließen das Speichern wählen und einen Fehler auslösen. Der geänderte Text bleibt offen. Abbrechen erhält ihn ebenfalls. In getrennten Läufen erlauben erfolgreiches Speichern und bewusstes Verwerfen den Abschluss.

  Choose save during close and trigger an error. The modified document stays open. Cancel also preserves it. In separate runs successful saving and explicit discard allow closing.

- **AC-008:** Bei freigegebenem Betrachter mit F3 zwei Testdateien öffnen, unabhängig scrollen und schließen. Die Inhalte bleiben bytegleich. Andernfalls die genehmigte Ausnahme belegen.

  If approved, open two test files with F3, scroll independently and close them. Contents stay byte-identical. Otherwise record the approved exclusion.

## Annahmen und Freigabegrenze / Assumptions and approval boundary

TVR01 legt die [Modulliste](../../modules.md) zur Entscheidung vor. Konkrete Terminalversionen, einzelne
Interfaces und die Inventarisierung benötigter Altdateien gehören in spätere
Pläne. Dieser Entwurf startet keinen Featurelauf und besitzt keine Remote- oder
Veröffentlichungsbefugnis. Vor Aktivierung sind die konkreten Intake-/Serien-
und Governance-Stände zu prüfen. Relative Entwurfslinks werden dabei auf die
kanonischen Dokumentziele umgebunden und erneut gehasht.

TVR01 submits the [module list](../../modules.md) for approval. Later plans determine terminal versions,
interfaces, and needed legacy files. This draft grants no feature, remote, or
publication authority. Before activation, review exact intake/series/governance
candidates, rebind draft links to canonical locations, and rehash the result.

<!-- intake-authoring:prompts -->
## Spec-Kit-Prompts / Spec Kit prompts

<!-- spec-kit-command-id: speckit.specify -->
### Specify

```text
BLOCKED - DO NOT RUN
Entwurf ist nicht aktiv. Nach exakter Aktivierung an requirements/intakes/active/Lastenheft_Tvision-Editor-Dateien.md binden.
Draft is not active. Bind to the exact intended path after activation.
```

<!-- spec-kit-command-id: speckit.autonomous -->
### Autonomous

```text
BLOCKED - DO NOT RUN
Keine Implementierungsbefugnis durch diesen Dokumentationsauftrag.
This documentation task grants no implementation authority.
```

<!-- intake-authoring:end -->
