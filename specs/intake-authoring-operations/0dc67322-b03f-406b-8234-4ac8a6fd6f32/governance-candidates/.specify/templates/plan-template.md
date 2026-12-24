# Implementation Plan: [FEATURE]

**Branch**: `[###-feature-name]` | **Date**: [DATE] | **Spec**: [link]
**Input**: Feature specification from `/specs/[###-feature-name]/spec.md`

**Note**: This template is filled in by the `/speckit-plan` command. See `.specify/templates/plan-template.md` for the execution workflow.

## Summary

[Extract from feature spec: primary requirement + technical approach from research]

## Technical Context

<!--
  ACTION REQUIRED: Replace the content in this section with the technical details
  for the project. The structure here is presented in advisory capacity to guide
  the iteration process.
-->

**Language/Version**: [e.g., Python 3.11, Swift 5.9, Rust 1.75 or NEEDS CLARIFICATION]
**Primary Dependencies**: [e.g., FastAPI, UIKit, LLVM or NEEDS CLARIFICATION]
**Storage**: [if applicable, e.g., PostgreSQL, CoreData, files or N/A]
**Testing**: [e.g., pytest, XCTest, cargo test or NEEDS CLARIFICATION]
**Target Platform**: [e.g., Linux server, iOS 15+, WASM or NEEDS CLARIFICATION]
**Project Type**: [e.g., library/cli/web-service/mobile-app/compiler/desktop-app or NEEDS CLARIFICATION]
**Performance Goals**: [domain-specific, e.g., 1000 req/s, 10k lines/sec, 60 fps or NEEDS CLARIFICATION]
**Constraints**: [domain-specific, e.g., <200ms p95, <100MB memory, offline-capable or NEEDS CLARIFICATION]
**Scale/Scope**: [domain-specific, e.g., 10k users, 1M LOC, 50 screens or NEEDS CLARIFICATION]

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

[Gates determined based on constitution file]

- **Level-2 environment**: If this plan targets a listed Level-2 project, it
  MUST cite the matching row from the Level-2 Project Environment Registry in
  `constitution.md` and use its runtime, build/test, docs/A11Y, statistics, and
  agent-surface baselines.
- **Memory-safe languages (MSL)**: State the primary implementation language
  and confirm it is on the MSL allow-list in `constitution.md`, Principle XI.
  If the primary language is not an MSL (e.g. C, C++, Assembly, `cc65`), cite
  the justification recorded in the Level-2 `constitution.md`.
- **Secure code generation**: Confirm that AI-generated code will follow the
  language-specific secure-coding rules in `constitution.md`, Principle XII
  (OWASP Top 10 avoidance, parameterised queries, output encoding, quoted
  variables, current cryptographic algorithms, no internal state exposure).
- **Secure software architecture**: Confirm the architecture follows the
  secure-architecture principles in `constitution.md`, Principle XIII (trust
  boundaries, defense in depth, least privilege, fail-safe defaults, attack
  surface reduction, separation of concerns, secure configuration, supply-chain
  security). State how trust boundaries and layered security apply.
- **Security documentation**: Identify which mandatory security documents apply
  (threat model, S-ADRs, arc42 Section 8 security concepts, security checklist,
  dependency audit, security quality scenarios). State whether `docs/security/`
  needs new or updated documents. Templates: `.specify/templates/`.
- **Security standards applicability**: Determine which standards from
  `constitution.md`, Principles XIV-XIX apply. `NIST SSDF` and `CWE Top 25`
  always apply to Level-2; add `OWASP ASVS`, `SBOM`, `VEX`, `SLSA`, `CAPEC`,
  `AI-SBOM`, `NIST Zero Trust`, `BSI C3A`, `BSI C5`, `OWASP SAMM`,
  regulatory applicability (`NIS2`, `CRA`, `EU AI Act`, `DORA`),
  `OWASP Cheat Sheet Series` / `OWASP Proactive Controls`, and
  `OpenSSF Scorecard` where relevant. Mark non-applicable standards as `N/A`
  with justification.
- **AI-SBOM applicability**: State whether AI is used only as a development
  tool, absent from the released/operated system, or present as a runtime or
  product component. If AI runtime or product components are present, plan the
  G7/BSI AI-SBOM evidence across metadata, system-level properties, models,
  datasets, infrastructure, security properties, and key performance
  indicators. If not, record the `N/A` rationale.
- **Release / supply-chain evidence**: State whether the feature requires
  ASVS verification notes, SBOM/VEX artefacts, AI-SBOM evidence,
  provenance/SLSA evidence, CAPEC references, Zero-Trust applicability notes,
  BSI C3A cloud-autonomy applicability, BSI C5 cloud-compliance assurance,
  regulatory applicability, or SAMM follow-up items, and where that evidence
  will live.
- **Default evidence files**: Prefer `docs/security/asvs-verification.md`,
  `docs/security/supply-chain-evidence.md`,
  `docs/security/zero-trust-applicability.md`,
  `docs/security/samm-assessment.md`, and
  `docs/security/cloud-autonomy-applicability.md`,
  `docs/security/cloud-compliance-assurance.md`, and
  `docs/security/regulatory-applicability.md`. If the repository uses an
  equivalent governance location, state that path explicitly and justify the
  deviation.
- **Spec-Kit presets**: List installed governance presets and confirm their
  applicability. Registered Level-0, Level-1, and Level-2 repositories default
  to the exact eight-preset home-baseline matrix unless a justified exception
  is documented.
- **Security-first**: Confirm no credential files, agent state, logs, history,
  or SQLite state are planned for tracking.
- **Inclusion/A11Y**: Identify affected user-facing artefacts and the WCAG 2.2
  Level AA or text-first review path. Confirm that dependencies, states, and
  decisions do not rely on a visual-only representation.
- **Bilingual delivery**: State how DE-first/EN-second requirements apply.
- **Learner baseline**: State how CEFR B2, first-use explanations of technical
  terms, no assumed Spec Kit experience, and first-training-year comprehension
  for IT specialist apprentices and the two IT management occupations apply.
- **Statistics**: State whether `docs/project-statistics.md` needs an update
  and which manual/Thorsten-Solo baseline applies.
- **Agent guidance parity**: State whether `AGENTS.md`, `CLAUDE.md`,
  `GEMINI.md`, and `.github/copilot-instructions.md` are affected together.
- **macOS-first platform evidence**: Name the local macOS safe-mode command.
  If a native Linux or Windows host is unavailable, plan an isolated native
  Linux container or narrowly scoped native Linux/Windows CI. Bind exact
  commit, command, runner/platform, exit code, payload SHA-256, decision
  SHA-256, and zero-write values. State which partial proofs cannot establish
  a full regression pass.
- **Documentation Impact**: Select exactly one of `UpdateRequired`,
  `NoUpdateRequired`, `GeneratedUpdate`, or `FollowUp`. Identify source of
  truth, owner, affected documents, generated derivations, validation, and
  review evidence. Record audience and reader path, navigation impact, document
  class, language partner, platform/example proof, distribution class,
  Home-sync need, and re-evaluation trigger. A `FollowUp` needs owner, risk,
  due date, trigger, evidence, and scope rationale.

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/speckit-plan command output)
├── research.md          # Phase 0 output (/speckit-plan command)
├── data-model.md        # Phase 1 output (/speckit-plan command)
├── quickstart.md        # Phase 1 output (/speckit-plan command)
├── contracts/           # Phase 1 output (/speckit-plan command)
└── tasks.md             # Phase 2 output (/speckit-tasks command - NOT created by /speckit-plan)
```

### Source Code (repository root)
<!--
  ACTION REQUIRED: Replace the placeholder tree below with the concrete layout
  for this feature. Delete unused options and expand the chosen structure with
  real paths (e.g., apps/admin, packages/something). The delivered plan must
  not include Option labels.
-->

```text
# [REMOVE IF UNUSED] Option 1: Single project (DEFAULT)
src/
├── models/
├── services/
├── cli/
└── lib/

tests/
├── contract/
├── integration/
└── unit/

# [REMOVE IF UNUSED] Option 2: Web application (when "frontend" + "backend" detected)
backend/
├── src/
│   ├── models/
│   ├── services/
│   └── api/
└── tests/

frontend/
├── src/
│   ├── components/
│   ├── pages/
│   └── services/
└── tests/

# [REMOVE IF UNUSED] Option 3: Mobile + API (when "iOS/Android" detected)
api/
└── [same as backend above]

ios/ or android/
└── [platform-specific structure: feature modules, UI flows, platform tests]
```

**Structure Decision**: [Document the selected structure and reference the real
directories captured above]

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |

<!-- BEGIN spec-kit-diagrams-completion -->
## Mermaid und Spec-Kit-Abschlussbericht / Mermaid and Spec Kit completion report

Neue Lastenhefte enthalten bei hilfreichen Abläufen, Zuständen oder Abhängigkeiten
lesbaren Mermaid-Quelltext im Markdown und eine gleichwertige Textalternative.
Bei einfachen Inhalten die Nichtanwendung kurz begründen. Diagramme bilden die
verbindlichen Text-/Manifestquellen ab; Farbe allein trägt keine Bedeutung.
Nach jedem vollständig abgeschlossenen Spec-Kit-Feature-Lauf den vollständigen
Ergebnisbericht im Chat anzeigen und im Feature-Verzeichnis als
`completion-report.md` versionieren. Einzelne Planungs-/Status-/Review-Kommandos
lösen keinen solchen Bericht aus; blockierte oder pausierte Läufe als
Zwischenbericht kennzeichnen. Vorlage: `.specify/templates/completion-report-template.md`;
Regel: `docs/spec-kit-diagrams-and-completion-reports.md`.
Ergebnis, Tests, Dokumentation, Git-gebundene Umfangszahlen, Verlauf und Restpunkte
belegen. Programmlogik von generierter Evidence, Git-Wandzeit von aktiver
Arbeitszeit und bestandene von ausgefallenen Prüfungen unterscheiden. Finale
Merge-/Sync-Evidence im Chat und bestehenden Closeout-Nachweis ergänzen; keine
zusätzlichen Commits allein für selbstreferenzielle Berichts-/Statistikwerte.
Diese Projektregel und lokale Vorlagen bei Spec-Kit-Updates erhalten.

*New intakes use readable Mermaid Markdown and equivalent text alternatives for
useful workflows, states or dependencies; justify omission for simple content.
Diagrams reflect authoritative text/manifests and never rely on color alone.
After each completed feature run, show the full outcome report in chat and
version completion-report.md in the feature directory using the shared template
and rule above. Individual planning/status/review commands do not trigger it;
paused/blocked runs receive interim reports. Evidence outcomes, tests, docs,
Git-bound counts, delivery history and remaining work. Distinguish code from
volume generated as evidence, elapsed from active time, and passed from failed
checks. Add final merge/sync proof in chat and existing closeout evidence, without
commits solely for self-referential counts or IDs. Preserve local rules/templates
across Spec Kit updates.*
<!-- END spec-kit-diagrams-completion -->

<!-- source-reference-policy:begin -->
## Drei Achsen und fünf Rollen / Three axes and five roles

1. Akzeptierte TuiVision-Anforderungen, Spezifikationen, öffentliche Verträge
   und Tests sind die Norm für aktuelle Produktsemantik.
2. `magiblot/tvision` wird am freigegebenen Commit
   `af3a4295a88502aef39fc7e2b238c7d078d34688` und Tree
   `54d17f6848523c81c0225273e05324f6a201095c` zuerst als moderne
   Designreferenz geprüft. Es ist keine semantische Norm.
3. Borland-Dokumentation und `tv203s/` erklären historische Absicht,
   ursprüngliches Verhalten und Kompatibilitätsgrenzen.
4. Free Vision und Terminal.GUI sind unabhängige Vergleichsmeinungen.
5. `TVDEMOS/`, `TVFM/` und TuiVision-Beispiele sind Consumer-Evidence.

*Accepted TuiVision contracts define current product semantics. The pinned
Magiblot revision is reviewed first for modern design ideas but is not
normative. Borland and `tv203s/` define historical intent. Free Vision and
Terminal.GUI remain independent comparisons, while demos and examples provide
consumer evidence.*

## Verbindlicher Workflow / Required workflow

Bei materiell historisch berührten Änderungen gilt: aktuellen TuiVision-
Vertrag lesen; relevante Magiblot-Dateien am Pin prüfen; passende `tv203s`-
Implementierungen und erforderliche Header prüfen; Consumer und unabhängige
Implementierungen nur bei materieller Relevanz hinzuziehen; danach genau eine
Entscheidung dokumentieren: `AdoptModernization`,
`PreserveHistoricalIntent`, `IntentionalTuiVisionDeviation` oder `N/A`.

*For materially history-related changes, read the current TuiVision contract,
review relevant Magiblot files at the approved pin, review matching `tv203s`
implementations and required headers, consult consumers or independent
implementations when material, and record exactly one named disposition.*

## Konflikte, Provenienz und Gültigkeit / Conflicts, provenance, and validity

Quellenrang allein löst keinen Konflikt. Ein bestehender TuiVision-Vertrag gilt
bis zu seiner ausdrücklich genehmigten Änderung. Magiblot darf die moderne
Implementierungsform inspirieren, erzwingt aber keine C++-Vererbung, kein
Speicherlayout und keine Quelltextform. Materielle historische Abweichungen
werden sichtbar begründet.

Externe Checkouts bleiben außerhalb des verfolgten Repositorys. Gespeichert
werden nur Pin, Tree, geprüfte Pfade, Hashes, eigene Kurzfassungen und
Permalinks. Kopie, Übersetzung oder Vendorisierung externer Quellen ist nicht
Teil dieser Policy. Der Lizenzkontext ist `MultipartNotRepositoryWideMIT` und
wird nicht pauschal als repositoryweites MIT dargestellt.

Die Policy gilt `Prospective`. Abgeschlossene Evidence wird nicht rückwirkend
geöffnet. Re-Evaluation erfolgt nur bei `ChangedTuiVisionProductContract`,
`NewApprovedMagiblotPin` oder `MateriallyNewConsumerEvidence`. Ein neuer Pin
benötigt einen getrennten read-only Provenienz- und Delta-Review; bewegliche
Branches sind keine Evidence.

*Source rank alone never resolves a conflict. External checkouts stay outside
the tracked repository, source copying is excluded, and the multipart license
context is not simplified to repository-wide MIT. The policy is prospective;
only a changed product contract, a newly approved pin, or materially new
consumer evidence triggers re-evaluation.*

### TuiVision-Konformitätsprofil / TuiVision conformance profile

Das Profil `requirements/tvision-conformance-profile.json` überführt ausgewählte
Verhaltens-, Komponenten- und API-Verträge des freigegebenen Pins in eigene
TuiVision-Anforderungen. Der externe Quellbestand bleibt als Ganzes nicht normativ.
Geänderte Produktverträge lösen eine Neubewertung bisher akzeptierter Abweichungen
im betroffenen Umfang aus. Begründete C#-Anpassungen bleiben möglich.

The profile imports selected pinned behavior, component, and API contracts as
TuiVision requirements without making all upstream source normative. Changed
product contracts trigger reassessment of earlier deviations in the affected
scope. Justified C# adaptations remain possible.

DE: Terminal.Gui v2.6.0 (Commit `5cc059119ba9d2c8d8d8db3bb2f7980d7cea6118`,
Tree `15570a1bea3ac58f7d97ea0cba977bcca15e29c5`) dient dem technischen Vergleich der
.NET-Plattformanbindung. Treiberwahl und Größenwechsel am Zielhost belegen.
Audit 029 zu v1.9.0 bleibt historisch. Keine Übernahme als Produkt-API oder Laufzeitabhängigkeit.

EN: Use the pinned Terminal.Gui v2.6.0 revision for .NET platform comparison.
Verify driver selection and resize on each target host. Keep audit 029 on v1.9.0
as history. This does not import a product API or a runtime dependency.
<!-- source-reference-policy:end -->
