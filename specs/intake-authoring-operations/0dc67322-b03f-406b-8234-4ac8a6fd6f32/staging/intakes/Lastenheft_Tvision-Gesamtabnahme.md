<!-- intake-authoring:begin -->
# Lastenheft TVR08: Erweiterte Referenzanwendung und Gesamtabnahme

## Requirements intake: Extended reference application and overall acceptance

**Status:** DraftForApproval — nicht aktiv / not active
**PromptState:** Blocked
**Profil / Profile:** level2-lastenheft
**Intake-ID:** 0dc67322-b03f-406b-8234-100000000008
**Vorgesehener Zielpfad / Intended target:** `requirements/intakes/active/Lastenheft_Tvision-Gesamtabnahme.md`
**Feature-Nummer / Feature number:** Bei Aktivierung reservieren / Reserve on activation
**Zielgruppe / Audience:** Maintainer, Reviewer und die Ausbildungsberufe ab dem ersten Jahr / Maintainers, reviewers, and first-year IT apprentices

## Zweck / Purpose

Den vollständig zugeordneten relevanten Frameworkumfang und seine Referenzanwendungen abnehmen.

Accept the fully mapped relevant framework scope and its reference applications.

## Ausgangslage und Zielzustand / Current and target state

Die bestehende Implementierung und alte Audits beweisen den neuen Zielvertrag
noch nicht. Maßgeblich für diesen Entwurf sind IAD001–IAD010 in
[approved-decisions.md](../../approved-decisions.md). Der Zielzustand wird durch
die folgenden Anforderungen und Abnahmeszenarien konkretisiert.

The existing implementation and earlier audits do not yet prove the new target.
This draft is bound to IAD001–IAD010 in the approved decisions. Requirements and
acceptance scenarios below define its intended outcome.

## Umfang und Nichtziele / Scope and non-goals

Den vollständig zugeordneten relevanten Frameworkumfang und seine Referenzanwendungen abnehmen.

Accept the fully mapped relevant framework scope and its reference applications.

Keine implizite Paketveröffentlichung, kein Push/Merge und keine automatische Freigabe fremder Assurance-Programme.

No implicit package publication, push/merge, or automatic approval under external assurance programs.

## Anforderungen / Requirements

- **FR-001:** Jede Inventarfamilie MUSS einen abgeschlossenen Lieferabschnitt oder eine ausdrücklich genehmigte Produktabweichung besitzen.

  Each inventory family MUST have a completed delivery stage or explicitly approved product deviation.

- **FR-002:** Die Referenzanwendung MUSS die vereinbarten weiteren tvdemo-Module integrieren; ein unbestimmter Restumfang ist unzulässig.

  The reference application MUST integrate the agreed further tvdemo modules; an undefined remainder is not acceptable.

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
erläutert die Folgen für TVR08. Vertragsbezug / Related contracts: C033, C039–C048.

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

Vorgänger / Predecessors: **TVR06, TVR07**.
Die verbindliche Bedeutung jeder Kante steht im [Serienvorschlag](../../series-proposal.json).

```mermaid
flowchart LR
  A6["TVR06"] --> A8["TVR08"]
  A7["TVR07"] --> A8["TVR08"]
```

Textalternative: TVR08 benötigt die abgenommenen Ergebnisse von TVR06, TVR07.
Text alternative: TVR08 requires accepted outputs from TVR06, TVR07.

Aggregierte Erfolgszahlen können fehlende reale Nachweise verdecken; die Abschlussmatrix muss jede Nachweisart getrennt führen.

Aggregate success counts may hide missing real evidence; the final matrix must separate each proof type.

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

- **AC-001:** Alle Familien und vereinbarten Szenarien besitzen eindeutige Ergebnisse; es gibt keine unzugeordneten Restfunktionen.

  All families and agreed scenarios have explicit outcomes; no residual function is unassigned.

- **AC-002:** Die fünf Assembly-Coverage-Grenzen von jeweils mindestens 70 Prozent und die erforderlichen Lösungsgates sind bestanden.

  The five assembly coverage thresholds of at least 70 percent and required solution checks pass.

- **AC-003:** Reale macOS-Bedienung und sekundäre Windows-/WSL-Kompatibilität besitzen überprüfbare Evidence; offene manuelle Nachweise bleiben als solche sichtbar.

  Real macOS interaction and secondary Windows/WSL compatibility have reviewable evidence; open manual proofs remain explicitly open.

- **AC-004:** Releasebezogene Komponenten-/Provenienznachweise und erforderliche VEX-Entscheidungen sind mit dem abgegebenen Artefakt verbunden.

  Release component/provenance evidence and required VEX decisions are bound to the delivered artifact.

- **AC-005:** Bei geöffnetem Kalender die Terminalgröße ändern, About öffnen und schließen. Kalenderfokus und gewählter Monat bleiben erhalten. Nach regulärem Ende und nach kontrollierter Ausnahme in getrennten Läufen stimmen die geänderten Modi mit dem Ausgangszustand überein. Je ein Protokoll für macOS, natives Windows und WSL2/Ubuntu ist zugeordnet.

  Resize with the calendar open, then open and close About. Calendar focus and month are preserved. In separate normal and controlled failure runs, modified modes return to their initial values. Attach one record each for macOS, native Windows and WSL2/Ubuntu.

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
Entwurf ist nicht aktiv. Nach exakter Aktivierung an requirements/intakes/active/Lastenheft_Tvision-Gesamtabnahme.md binden.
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
