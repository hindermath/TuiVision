<!-- intake-authoring:begin -->
# Lastenheft TVR07: Ressourcen, Hilfe und gezielte Formatmigration

## Requirements intake: Resources, help, and targeted format migration

**Status:** DraftForApproval — nicht aktiv / not active
**PromptState:** Blocked
**Profil / Profile:** level2-lastenheft
**Intake-ID:** 0dc67322-b03f-406b-8234-100000000007
**Vorgesehener Zielpfad / Intended target:** `requirements/intakes/active/Lastenheft_Tvision-Ressourcen-Hilfe.md`
**Feature-Nummer / Feature number:** Bei Aktivierung reservieren / Reserve on activation
**Zielgruppe / Audience:** Maintainer, Reviewer und die Ausbildungsberufe ab dem ersten Jahr / Maintainers, reviewers, and first-year IT apprentices

## Zweck / Purpose

Ressourcen-/Stream- und Hilfefunktionen, benötigte Beschreibungspersistenz und gezielte Migrationen angleichen.

Align resources/streams and help, required description persistence, and targeted migrations.

## Ausgangslage und Zielzustand / Current and target state

Die bestehende Implementierung und alte Audits beweisen den neuen Zielvertrag
noch nicht. Maßgeblich für diesen Entwurf sind IAD001–IAD010 in
[approved-decisions.md](../../approved-decisions.md). Der Zielzustand wird durch
die folgenden Anforderungen und Abnahmeszenarien konkretisiert.

The existing implementation and earlier audits do not yet prove the new target.
This draft is bound to IAD001–IAD010 in the approved decisions. Requirements and
acceptance scenarios below define its intended outcome.

## Umfang und Nichtziele / Scope and non-goals

Ressourcen-/Stream- und Hilfefunktionen, benötigte Beschreibungspersistenz und gezielte Migrationen angleichen.

Align resources/streams and help, required description persistence, and targeted migrations.

Keine pauschale Migration unbenutzter Altdateien, keine Rekonstruktion fehlender historischer Daten und kein beliebiger Objektgraph-Deserializer.

No blanket migration of unused files, reconstruction of missing historical data, or unrestricted object-graph deserializer.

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

- **FR-007:** Lokalisierung und History MÜSSEN der jeweiligen Vertragszuordnung folgen; optionale TuiVision-Erweiterungen dürfen nicht als tvision-Paritätsnachweis zählen.

  Localization and history MUST follow their contract mapping; optional TuiVision extensions must not count as tvision parity evidence.

- **FR-008:** Bei vereinbarter Speicherung von Statuszeilen MUSS das Laden Beschriftung, vollständige Tastenkombination und Befehl zusammen erhalten. Ohne Verbraucher ist die Auslassung zu begründen.

  When status-line persistence is in scope, loading MUST preserve the label, full key combination and command together. Document omission if no consumer needs it.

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
erläutert die Folgen für TVR07. Vertragsbezug / Related contracts: C017–C018, C028–C030.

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
  A5["TVR05"] --> A7["TVR07"]
```

Textalternative: TVR07 benötigt die abgenommenen Ergebnisse von TVR05.
Text alternative: TVR07 requires accepted outputs from TVR05.

Unvertrauenswürdige Ressourcen können über Längen, Typregistrierung und Referenzen Angriffswege öffnen; Grenzen müssen vor dem Lesen gelten.

Untrusted resources may attack through sizes, type registration, and references; limits must apply before reading.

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

- **AC-001:** Ein gültiger Ressourcen-Roundtrip erhält die vereinbarten Werte und Referenzidentitäten.

  A valid resource roundtrip preserves the agreed values and reference identity.

- **AC-002:** Jede als weiter benötigt inventarisierte Altdatei ist lesbar oder besitzt einen geprüften Migrationsweg.

  Every inventoried legacy file still needed is readable or has a tested migration path.

- **AC-003:** Ungültige Header, Typen, Versionen und Größen erzeugen kontrollierte Fehler ohne unzulässigen Datei- oder Objektzugriff.

  Invalid headers, types, versions, and sizes yield controlled errors without unauthorized file or object access.

- **AC-004:** Kontexthilfe ist aus einer realen Anwendung per Tastatur erreichbar; fehlende Themen werden verständlich behandelt.

  Context help is keyboard-accessible from a real application; missing topics are handled clearly.

- **AC-005:** Zwei Statusbefehle mit derselben Grundtaste und unterschiedlichen Modifikatortasten lösen nach Speichern und Laden jeweils nur den zugehörigen Befehl aus. Ein abgeschnittener Datensatz wird verworfen. Ohne Speicherung ist der begründete Ausschluss im Inventar belegt.

  After saving and loading, two commands sharing a base key but using different modifiers each invoke only their own command. Reject a truncated record. If persistence is excluded, record the reason in the inventory.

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
Entwurf ist nicht aktiv. Nach exakter Aktivierung an requirements/intakes/active/Lastenheft_Tvision-Ressourcen-Hilfe.md binden.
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
