<!-- intake-authoring:begin -->
# Lastenheft TVR03: Interaktiver tvdemo-Kern und Framework-Kernsemantik

## Requirements intake: Interactive tvdemo core and framework core semantics

**Status:** DraftForApproval — nicht aktiv / not active
**PromptState:** Blocked
**Profil / Profile:** level2-lastenheft
**Intake-ID:** 0dc67322-b03f-406b-8234-100000000003
**Vorgesehener Zielpfad / Intended target:** `requirements/intakes/active/Lastenheft_Tvision-Tvdemo-Kern.md`
**Feature-Nummer / Feature number:** Bei Aktivierung reservieren / Reserve on activation
**Zielgruppe / Audience:** Maintainer, Reviewer und die Ausbildungsberufe ab dem ersten Jahr / Maintainers, reviewers, and first-year IT apprentices

## Zweck / Purpose

Menü, Statuszeile, Desktop, About, Calendar und Event Viewer über reale Framework-Komponenten als ersten Meilenstein liefern.

Deliver menu, status line, desktop, About, Calendar, and Event Viewer through real framework components as the first milestone.

## Ausgangslage und Zielzustand / Current and target state

Die bestehende Implementierung und alte Audits beweisen den neuen Zielvertrag
noch nicht. Maßgeblich für diesen Entwurf sind IAD001–IAD010 in
[approved-decisions.md](../../approved-decisions.md). Der Zielzustand wird durch
die folgenden Anforderungen und Abnahmeszenarien konkretisiert.

The existing implementation and earlier audits do not yet prove the new target.
This draft is bound to IAD001–IAD010 in the approved decisions. Requirements and
acceptance scenarios below define its intended outcome.

## Umfang und Nichtziele / Scope and non-goals

Menü, Statuszeile, Desktop, About, Calendar und Event Viewer über reale Framework-Komponenten als ersten Meilenstein liefern.

Deliver menu, status line, desktop, About, Calendar, and Event Viewer through real framework components as the first milestone.

Noch keine vollständige tvdemo, kein Rechner/Puzzle, kein Shell-Aufruf, kein Desktop-Speichern und kein vollständiges Hilfesystem.

Not the full tvdemo yet: no calculator/puzzle, shell command, desktop persistence, or full help system.

## Anforderungen / Requirements

- **FR-001:** Der Pilot MUSS Menü-/Statusleiste, Desktop und mehrere Fenster über öffentliche TuiVision-APIs aufbauen.

  The pilot MUST build menu/status, desktop, and multiple windows through public TuiVision APIs.

- **FR-002:** About MUSS modal sein; Calendar und Event Viewer MÜSSEN zwei unterschiedliche modellose Fenster demonstrieren.

  About MUST be modal; Calendar and Event Viewer MUST demonstrate two distinct modeless windows.

- **FR-003:** Fensterwechsel, Fokus, Verschieben, Größenänderung, Zoom, Schließen sowie Tile/Cascade MÜSSEN den ausgewählten tvision-Abläufen entsprechen.

  Window switching, focus, move, resize, zoom, close, and tile/cascade MUST follow the selected tvision flows.

- **FR-004:** Tastatur und unterstützte Mausaktionen MÜSSEN dieselben fachlichen Befehle erreichen; abgefangene Hosttasten erhalten dokumentierte Alternativen.

  Keyboard and supported mouse actions MUST reach the same semantic commands; intercepted host shortcuts receive documented alternatives.

- **FR-005:** Der Vergleich MUSS neben sichtbarem Verhalten auch die Verantwortung und Aufbauweise der verwendeten öffentlichen Komponenten prüfen.

  Comparison MUST examine public component responsibilities and construction as well as visible behavior.

- **FR-006:** Wiederverwendbare Fokus-, Fenster-, Menü- oder Eventlogik MUSS im Framework liegen; lokale Demo-Ersatzlogik benötigt Abstellung vor Abnahme.

  Reusable focus, window, menu, or event logic MUST reside in the framework; local substitute logic must be removed before acceptance.

- **FR-007:** Der erste Produktnachweis MUSS reale macOS-Bedienung sowie benannte Windows-/WSL-Kompatibilitätsergebnisse enthalten.

  The first product proof MUST include real macOS interaction and named Windows/WSL compatibility results.

- **FR-008:** Der Kalender MUSS Monatswechsel per Maus und Tastatur gleich ausführen und die gregorianische Schaltjahrregel einhalten.

  The calendar MUST navigate months consistently by mouse and keyboard and apply Gregorian leap-year rules.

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
erläutert die Folgen für TVR03. Vertragsbezug / Related contracts: C013–C018, C035, C046–C048.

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

Vorgänger / Predecessors: **TVR02**.
Die verbindliche Bedeutung jeder Kante steht im [Serienvorschlag](../../series-proposal.json).

```mermaid
flowchart LR
  A2["TVR02"] --> A3["TVR03"]
```

Textalternative: TVR03 benötigt die abgenommenen Ergebnisse von TVR02.
Text alternative: TVR03 requires accepted outputs from TVR02.

Ähnliche Bildschirmbilder können unterschiedliche Fokus- und Eventsemantik verdecken; deshalb werden Zustände und Befehlsfolgen mitgeprüft.

Similar screens can hide different focus and event semantics, so states and command sequences are also checked.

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

- **AC-001:** Eine festgelegte Bedienfolge öffnet beide Fensterarten, wechselt Fokus, öffnet/schließt About und bestätigt die Modalsperre.

  A fixed interaction sequence opens both window types, changes focus, opens/closes About, and verifies modal blocking.

- **AC-002:** Move/Resize, Zoom, Close sowie Tile/Cascade besitzen jeweils erwarteten und beobachteten Zustand samt Referenzpfad.

  Move/resize, zoom, close, and tile/cascade each have expected and observed state and a reference path.

- **AC-003:** Ein lesbarer C#-Aufbau zeigt die tvision-nahen Komponenten ohne eigene Demo-Eventschleife.

  Readable C# construction shows tvision-aligned components without a separate demo event loop.

- **AC-004:** Automatisierte Zustands-/Event-/Zellprüfungen und reale Bedienabnahme sind getrennt bestanden oder ausdrücklich offen dokumentiert.

  Automated state/event/cell checks and real interaction acceptance are separately passed or explicitly open.

- **AC-005:** Breite Framework-Folgeetappen starten erst nach dokumentierter Pilotabnahme.

  Broad framework follow-up stages begin only after documented pilot acceptance.

- **AC-006:** Vom Dezember führt der rechte Pfeil wie + oder Pfeil abwärts zum Januar des Folgejahrs. Der linke Pfeil führt wie − oder Pfeil aufwärts zurück. Im Februar zeigt das Testdatum 2000 genau 29 Tage und 2100 genau 28 Tage.

  From December the right arrow, plus or Down leads to January of the next year. The left arrow, minus or Up returns. February shows 29 days in 2000 and 28 in 2100.

- **AC-007:** Nach einem Terminal-Resize mit aktivem Kalender bleibt der Monat erhalten. About bindet den Fokus bis zum Schließen und gibt ihn dann an den Kalender zurück. Beim Beenden gelten die Wiederherstellungsprüfungen aus TVR02.

  Resizing preserves the active calendar month. About holds focus until closed, then returns it to the calendar. Apply TVR02 restoration checks on exit.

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
Entwurf ist nicht aktiv. Nach exakter Aktivierung an requirements/intakes/active/Lastenheft_Tvision-Tvdemo-Kern.md binden.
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
