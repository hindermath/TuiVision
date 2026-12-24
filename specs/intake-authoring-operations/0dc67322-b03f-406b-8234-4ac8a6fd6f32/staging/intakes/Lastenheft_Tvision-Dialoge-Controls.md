<!-- intake-authoring:begin -->
# Lastenheft TVR05: Dialoge, Formulare und Standardcontrols

## Requirements intake: Dialogs, forms, and standard controls

**Status:** DraftForApproval — nicht aktiv / not active
**PromptState:** Blocked
**Profil / Profile:** level2-lastenheft
**Intake-ID:** 0dc67322-b03f-406b-8234-100000000005
**Vorgesehener Zielpfad / Intended target:** `requirements/intakes/active/Lastenheft_Tvision-Dialoge-Controls.md`
**Feature-Nummer / Feature number:** Bei Aktivierung reservieren / Reserve on activation
**Zielgruppe / Audience:** Maintainer, Reviewer und die Ausbildungsberufe ab dem ersten Jahr / Maintainers, reviewers, and first-year IT apprentices

## Zweck / Purpose

Standardcontrols, Dialog-/Dateiauswahl und Datenübernahme auf den neuen Zielvertrag ausrichten.

Align standard controls, dialog/file selection, and data transfer with the new target contract.

## Ausgangslage und Zielzustand / Current and target state

Die bestehende Implementierung und alte Audits beweisen den neuen Zielvertrag
noch nicht. Maßgeblich für diesen Entwurf sind IAD001–IAD010 in
[approved-decisions.md](../../approved-decisions.md). Der Zielzustand wird durch
die folgenden Anforderungen und Abnahmeszenarien konkretisiert.

The existing implementation and earlier audits do not yet prove the new target.
This draft is bound to IAD001–IAD010 in the approved decisions. Requirements and
acceptance scenarios below define its intended outcome.

## Umfang und Nichtziele / Scope and non-goals

Standardcontrols, Dialog-/Dateiauswahl und Datenübernahme auf den neuen Zielvertrag ausrichten.

Align standard controls, dialog/file selection, and data transfer with the new target contract.

Keine neue Anwendungsdomäne und keine pauschale Übernahme von Terminal.Gui-Widgetsemantik.

No new application domain or blanket adoption of Terminal.Gui widget semantics.

## Anforderungen / Requirements

- **FR-001:** Buttons, Labels, Eingabe, Listen, Cluster, Scrollbars, History, Validatoren und relevante Baum-/Textcontrols MÜSSEN im Inventar abgedeckt sein.

  Buttons, labels, input, lists, clusters, scrollbars, history, validators, and relevant tree/text controls MUST be covered in the inventory.

- **FR-002:** Tab, Shift-Tab, Mnemonics, Default- und Cancel-Aktionen MÜSSEN den festgelegten Fokus- und Aktivierungsregeln folgen.

  Tab, Shift-Tab, mnemonics, default, and cancel actions MUST follow the defined focus and activation rules.

- **FR-003:** Dialoge MÜSSEN Eingabedaten übernehmen, validieren und bei Bestätigung oder Abbruch nach den vereinbarten tvision-Szenarien zurückgeben.

  Dialogs MUST accept, validate, and return input data on confirmation or cancellation according to the agreed tvision scenarios.

- **FR-004:** FormSession darf als C#-Erweiterung bestehen, sofern Standardabläufe dadurch nicht verändert werden; abweichende Standardsemantik MUSS migriert oder ersetzt werden.

  FormSession may remain a C# extension if standard flows are preserved; conflicting standard semantics MUST be migrated or replaced.

- **FR-005:** Datei-/Verzeichnisdialoge MÜSSEN Pfade, Rechtefehler, leere Listen und Auswahlgrenzen nachvollziehbar behandeln.

  File/directory dialogs MUST handle paths, permission errors, empty lists, and selection boundaries explicitly.

- **FR-006:** Labels, Zustände, Eingabefehler und Fokus MÜSSEN über semantischen Text erreichbar sein; Farbe allein darf keine Bedeutung tragen.

  Labels, state, validation errors, and focus MUST be available as semantic text; color alone must not convey meaning.

- **FR-007:** Farbgruppen und Farblisten MÜSSEN leere oder nach einem Wechsel ungültige Einträge behandeln, ohne eine ungültige Auswahl zu melden.

  Color groups and item lists MUST handle empty or stale entries without announcing an invalid selection.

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
erläutert die Folgen für TVR05. Vertragsbezug / Related contracts: C019–C021.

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

Vorgänger / Predecessors: **TVR04**.
Die verbindliche Bedeutung jeder Kante steht im [Serienvorschlag](../../series-proposal.json).

```mermaid
flowchart LR
  A4["TVR04"] --> A5["TVR05"]
```

Textalternative: TVR05 benötigt die abgenommenen Ergebnisse von TVR04.
Text alternative: TVR05 requires accepted outputs from TVR04.

Transaktionale FormSession-Erweiterungen und historische getData/setData-Abläufe können kollidieren; das Standardverhalten muss explizit dokumentiert werden.

Transactional FormSession extensions and historical getData/setData flows may conflict; standard behavior must be explicit.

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

- **AC-001:** Ein über öffentliche APIs aufgebauter Dialog zeigt vollständige Tastaturnavigation, Bestätigen, Abbruch und ungültige Eingaben.

  A dialog built through public APIs demonstrates full keyboard navigation, confirm, cancel, and invalid input.

- **AC-002:** Datenübernahme vor/nach OK und Cancel ist je Szenario beschrieben und geprüft.

  Data transfer before/after OK and Cancel is described and checked for each scenario.

- **AC-003:** Leere Listen, erste/letzte Auswahl, mehrzeiliger Text und nicht fokussierbare Controls besitzen Grenzprüfungen.

  Empty lists, first/last selection, multiline text, and non-focusable controls have boundary checks.

- **AC-004:** Dateiauswahl wird innerhalb kontrollierter Testverzeichnisse mit erlaubten und abgewiesenen Pfaden geprüft.

  File selection is checked in controlled test directories with allowed and rejected paths.

- **AC-005:** Nach Wechsel von einer Liste mit drei Einträgen und Auswahl 3 zu einer Liste mit einem Eintrag ist nur Eintrag 1 auswählbar. Bei leerer Liste entsteht kein Farbauswahlbefehl. Die Tastaturnavigation bleibt möglich.

  Switch from a three-item list with item 3 selected to a one-item list. Only item 1 is selectable. An empty list sends no color command and keyboard navigation remains available.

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
Entwurf ist nicht aktiv. Nach exakter Aktivierung an requirements/intakes/active/Lastenheft_Tvision-Dialoge-Controls.md binden.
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
