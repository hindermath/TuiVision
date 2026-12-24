<!-- intake-authoring:begin -->
# Lastenheft TVR06: Editor-, Datei- und Textanwendungen

## Requirements intake: Editor, file, and text applications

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
noch nicht. Maßgeblich für diesen Entwurf sind IAD001–IAD010 in
[approved-decisions.md](../../approved-decisions.md). Der Zielzustand wird durch
die folgenden Anforderungen und Abnahmeszenarien konkretisiert.

The existing implementation and earlier audits do not yet prove the new target.
This draft is bound to IAD001–IAD010 in the approved decisions. Requirements and
acceptance scenarios below define its intended outcome.

## Umfang und Nichtziele / Scope and non-goals

Editor- und Dateifunktionen samt Clipboard über öffentliche Frameworkpfade und TvEdit als Consumer liefern.

Deliver editor/file features and clipboard through public framework paths with TvEdit as a consumer.

Kein allgemeiner Dateimanager, keine Shellintegration und keine versprochene Kompatibilität aller Altformate.

No general file manager, shell integration, or promised compatibility with every older format.

## Anforderungen / Requirements

- **FR-001:** TEditor, TFileEditor und TEditWindow MÜSSEN Verantwortungen und öffentliche Verwendungsweise des Konformitätsprofils abdecken.

  TEditor, TFileEditor, and TEditWindow MUST cover the responsibilities and public usage in the conformance profile.

- **FR-002:** Öffnen, Bearbeiten, Speichern und Speichern unter MÜSSEN Erfolg, Abbruch und Fehler als getrennte Ergebnisse behandeln.

  Open, edit, save, and save-as MUST distinguish success, cancellation, and failure.

- **FR-003:** Auswahl, Suchen/Ersetzen und Undo MÜSSEN benannte Grenzfälle und Unicode-Text berücksichtigen.

  Selection, search/replace, and undo MUST cover named boundaries and Unicode text.

- **FR-004:** Ein geänderter Inhalt MUSS vor verlustbehaftetem Schließen den vereinbarten Bestätigungs-/Speicherpfad anbieten.

  Modified content MUST offer the agreed confirmation/save flow before destructive closure.

- **FR-005:** Internes und Host-Clipboard MÜSSEN getrennte Fähigkeiten besitzen; fehlender Hostzugriff darf nicht als erfolgreicher Hosttransfer erscheinen.

  Internal and host clipboard MUST have distinct capabilities; unavailable host access must not be reported as successful host transfer.

- **FR-006:** Dateizugriffe MÜSSEN validierte Pfade, begrenzte Datenmengen und nachvollziehbaren Umgang mit I/O-Fehlern verwenden.

  File access MUST use validated paths, bounded data sizes, and explicit I/O error handling.

- **FR-007:** Wortnavigation MUSS zusammenhängende Leerzeichen, Tabulatoren und Zeilenwechsel überspringen und Unterstriche im Bezeichner erhalten.

  Word navigation MUST skip consecutive spaces, tabs and line breaks and keep underscores within identifiers.

## Qualität, Sicherheit und A11Y / Quality, security, and accessibility

Der [gemeinsame Vertrag](../../common-contract.md) ist Bestandteil dieses
Entwurfs. NIST SSDF und CWE Top 25 gelten; native Aufrufe, Eingabegrenzen,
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
alternatives. macOS is primary; native Windows and WSL2/Ubuntu are secondary.
Keep real and simulated evidence separate. Later code gates use TuiVision.sln
and five coverage thresholds of at least 70 percent; regenerated docs require A11Y.

## Quellen und bewusste Abweichungen / Sources and deliberate adaptations

tvision-Commit: `af3a4295a88502aef39fc7e2b238c7d078d34688`.
Terminal.Gui v2.6.0 (`5cc059119ba9d2c8d8d8db3bb2f7980d7cea6118`) dient dem
.NET-Technikvergleich in TVR02. Der [Quellenvergleich](../../reference-review.md)
erläutert die Folgen für TVR06. Vertragsbezug / Related contracts: C022, C024.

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
Die verbindliche Bedeutung jeder Kante steht im [Serienvorschlag](../../series-proposal.json).

```mermaid
flowchart LR
  A5["TVR05"] --> A6["TVR06"]
```

Textalternative: TVR06 benötigt die abgenommenen Ergebnisse von TVR05.
Text alternative: TVR06 requires accepted outputs from TVR05.

Externe Dateiänderungen, Codierung und Clipboard-Fehler können Nutzertext gefährden; Konfliktfälle brauchen explizite Ergebnisse.

External file changes, encoding, and clipboard failures can endanger user text; conflicts need explicit outcomes.

## Erwartete Artefakte und Evidence / Expected artifacts and evidence

- Spätere Feature-Artefakte: spec.md, plan.md, tasks.md, Vertrags-/API-Mapping,
  benannte Tests, Plattform-/A11Y-Evidence und completion-report.md.
- Jede Evidence nennt Commit, Umgebung, Szenario, erwartetes Ergebnis,
  beobachtetes Ergebnis und Grenze. Alte Tests sind kein neuer Gleichheitsnachweis.
- Die Abnahme verwendet die gemeinsamen Gates; offene manuelle Nachweise bleiben offen.

English: Later feature artifacts include spec/plan/tasks, contract/API mapping,
tests, platform/A11Y evidence, and completion report. Bind evidence to commit,
environment, scenario, expectation, observation, and proof boundary. Old passing
tests are not new equivalence proof; manual gaps remain open.

## Messbare Abnahme / Measurable acceptance

- **AC-001:** TvEdit öffnet, bearbeitet und speichert eine kontrollierte Testdatei über die sichtbaren Bedienpfade.

  TvEdit opens, edits, and saves a controlled test file through visible interaction paths.

- **AC-002:** Cancel, Schreibfehler und fehlende Rechte überschreiben keine fremden Originaldateien und erscheinen nicht als Erfolg.

  Cancellation, write errors, and missing permissions neither overwrite unrelated originals nor appear as success.

- **AC-003:** Suchen/Ersetzen, Undo, Auswahl und Clipboard besitzen positive und negative Szenarien.

  Search/replace, undo, selection, and clipboard have positive and negative scenarios.

- **AC-004:** Ressourcenpersistenz wird nur dann zur harten Voraussetzung, wenn ein festgelegter Editor-Consumer sie benötigt.

  Resource persistence becomes a hard prerequisite only when a defined editor consumer needs it.

- **AC-005:** In `a_b  cd` führt das nächste Wort von Position 0 nach 5 und das vorige zurück nach 0. Bei Tabulator und Zeilenwechsel zwischen den Wörtern werden dieselben Wortanfänge erreicht. An den Dokumentgrenzen bleibt der Cursor gültig.

  In `a_b  cd` next word moves from offset 0 to 5 and previous word returns to 0. With tab and newline separators the same word starts are reached. The cursor stays valid at document boundaries.

## Annahmen und Freigabegrenze / Assumptions and approval boundary

Produktentscheidungen sind getroffen. Konkrete Terminalversionen, einzelne
Interfaces und die Inventarisierung benötigter Altdateien gehören in spätere
Pläne. Dieser Entwurf startet keinen Featurelauf und besitzt keine Remote- oder
Veröffentlichungsbefugnis. Vor Aktivierung sind die konkreten Intake-/Serien-
und Governance-Stände zu prüfen; relative Entwurfslinks werden dabei auf die
kanonischen Dokumentziele umgebunden und erneut gehasht.

Product decisions are settled. Later plans determine terminal versions,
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
