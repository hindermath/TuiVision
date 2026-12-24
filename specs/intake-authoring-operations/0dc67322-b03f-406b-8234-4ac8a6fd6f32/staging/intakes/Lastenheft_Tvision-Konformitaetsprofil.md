<!-- intake-authoring:begin -->
# Lastenheft TVR01: Produktvertrag und tvision-Konformitätsprofil

## Requirements intake: Product contract and tvision conformance profile

**Status:** DraftForApproval — nicht aktiv / not active
**PromptState:** Blocked
**Profil / Profile:** level2-lastenheft
**Intake-ID:** 0dc67322-b03f-406b-8234-100000000001
**Vorgesehener Zielpfad / Intended target:** `requirements/intakes/active/Lastenheft_Tvision-Konformitaetsprofil.md`
**Feature-Nummer / Feature number:** Bei Aktivierung reservieren / Reserve on activation
**Zielgruppe / Audience:** Maintainer, Reviewer und die Ausbildungsberufe ab dem ersten Jahr / Maintainers, reviewers, and first-year IT apprentices

## Zweck / Purpose

Das relevante tvision-Framework am genehmigten Pin vollständig nach Familien erfassen und dem neuen TuiVision-Ziel zuordnen.

Inventory the relevant pinned tvision framework by family and map it to the new TuiVision target.

## Ausgangslage und Zielzustand / Current and target state

Die bestehende Implementierung und alte Audits beweisen den neuen Zielvertrag
noch nicht. Maßgeblich für diesen Entwurf sind IAD001–IAD010 in
[approved-decisions.md](../../approved-decisions.md). Der Zielzustand wird durch
die folgenden Anforderungen und Abnahmeszenarien konkretisiert.

The existing implementation and earlier audits do not yet prove the new target.
This draft is bound to IAD001–IAD010 in the approved decisions. Requirements and
acceptance scenarios below define its intended outcome.

## Umfang und Nichtziele / Scope and non-goals

Das relevante tvision-Framework am genehmigten Pin vollständig nach Familien erfassen und dem neuen TuiVision-Ziel zuordnen.

Inventory the relevant pinned tvision framework by family and map it to the new TuiVision target.

Kein Frameworkumbau, keine neue Runtime-Migration, kein erneuter Vollreview sämtlicher historischer Evidence.

No framework changes, new runtime migration, or full rerun of all historical evidence reviews.

## Anforderungen / Requirements

- **FR-001:** Das Konformitätsprofil MUSS Bedienung, Komponenten und öffentliche API als getrennte Vergleichsachsen festlegen.

  The conformance profile MUST define interaction, components, and public API as separate comparison axes.

- **FR-002:** Jede Zeile C001–C048 und jede nachträglich hinzugekommene TuiVision-Typfamilie MUSS einem Lieferabschnitt und einem Zielentscheid zugeordnet werden.

  Every C001–C048 row and every later TuiVision type family MUST have an owning stage and target disposition.

- **FR-003:** Jede relevante Familie des gepinnten tvision-Bestands MUSS im Inventar enthalten sein; fehlende TuiVision-Typen werden als neue Arbeit erfasst.

  Every relevant pinned tvision family MUST appear in the inventory; absent TuiVision types become new work.

- **FR-004:** Übernommene tvision-Verträge MÜSSEN als TuiVision-Anforderungen formuliert werden; bestehende Abweichungen werden im betroffenen Umfang neu bewertet.

  Adopted tvision contracts MUST become explicit TuiVision requirements; earlier deviations are reassessed in the affected scope.

- **FR-005:** Jede API-Familie MUSS begründete C#-Anpassungen sowie betroffene Consumer, Tests und Migrationshinweise nennen.

  Each API family MUST state justified C# adaptations, affected consumers and tests, and migration guidance.

- **FR-006:** Die native Plattformgrenze MUSS C# mit gekapselten OS-Aufrufen erlauben und eine native tvision-Pflichtbibliothek ausschließen.

  The platform boundary MUST allow encapsulated native OS calls from C# and exclude a required native tvision library.

- **FR-007:** Das Profil MUSS macOS primär und natives Windows sowie WSL2/Ubuntu sekundär festlegen.

  The profile MUST make macOS primary and native Windows plus WSL2/Ubuntu secondary.

- **FR-008:** Die neue Reihe MUSS vor dem Evidence-Follow-up priorisiert werden; relevante offene Findings bleiben vor jeder Etappe zu prüfen.

  The new series MUST take priority over the evidence follow-up; relevant open findings remain subject to review before each stage.

- **FR-009:** Das Profil MUSS den tvision-Stand für Bedienung und API getrennt vom Terminal.Gui-Technikvergleich führen. Geänderte Referenzdateien erfordern eine Bewertung der betroffenen Verträge.

  The profile MUST separate tvision interaction and API contracts from the Terminal.Gui technical comparison. Assess the affected contracts for each changed reference file.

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
erläutert die Folgen für TVR01. Vertragsbezug / Related contracts: C001–C048.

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

Vorgänger / Predecessors: **Keine fachlichen Vorgänger / No functional predecessor**.
Die verbindliche Bedeutung jeder Kante steht im [Serienvorschlag](../../series-proposal.json).

```mermaid
flowchart LR
  A1["TVR01 Konformitaetsprofil"] --> B["Nachfolgende Etappen / Following stages"]
```

Textalternative: TVR01 legt das Zielprofil fest, auf dem alle späteren Etappen aufbauen.
Text alternative: TVR01 defines the target profile used by all following stages.

Ein reiner Dateikatalog beweist keine Vertragsgleichheit. Member-Verträge werden vor ihrer Implementierung konkretisiert und gegen reale Consumer geprüft.

A file catalog does not prove contract equality. Member contracts are refined before implementation and checked against real consumers.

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

- **AC-001:** Alle 48 Altvertrags-IDs sind eindeutig abgebildet; sämtliche inventarisierten Header und aktuellen src-Dateien besitzen eine Zuständigkeit.

  All 48 previous contract IDs are uniquely mapped; every inventoried header and current src file has an owner.

- **AC-002:** Jede Familie besitzt ein Ziel, einen Referenzpfad, einen Abnahmepfad und eine explizite Abweichungsentscheidung oder eine genau terminierte Vertiefung vor ihrer Umsetzung.

  Every family has a target, reference path, acceptance path, and explicit deviation decision or a defined pre-implementation refinement.

- **AC-003:** Die acht Intakes, fünf Agentkandidaten, Konstitutionen und Policy-Kandidaten widersprechen sich nicht in Ziel, Plattform oder Befugnissen.

  The eight intakes, five agent candidates, constitutions, and policy candidates agree on goals, platforms, and authority.

- **AC-004:** Die alten abgeschlossenen Serienmitglieder, Receipts und Auditdateien bleiben bytegleich.

  Old completed series members, receipts, and audit files remain byte-identical.

- **AC-005:** Alle 50 Pfade aus Audit 030 sind zugeordnet. 14 geänderte Pfade und 19 geänderte Header sind erkennbar. Ein vertauschter Dateibaum oder v1.9.0 als aktuelle Treiberreferenz führt zur Ablehnung.

  All 50 audit paths are mapped. The 14 changed paths and 19 changed headers are identifiable. A swapped tree or v1.9.0 as current driver reference fails validation.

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
Entwurf ist nicht aktiv. Nach exakter Aktivierung an requirements/intakes/active/Lastenheft_Tvision-Konformitaetsprofil.md binden.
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
