## Spec-kit-Workflow

DE: Die Versionsangaben beschreiben den zentralen Release-Sollstand. Diese
Quellenpflege aktualisiert keine installierten Presets oder Home Runtime.
Rollout und Community-Einreichung brauchen getrennte Auftraege.
EN: Version references describe the central release target, not installation
state. Source binding updates install no presets and sync no Home Runtime.
Rollout and community submission require separate requests.

Neue Features in diesem Workspace werden nach dem **Specification-Driven Development (SDD)**-Workflow entwickelt.
Der Workflow verwendet das `speckit`-CLI-Tool (GitHub Copilot Skill).

Schritte für ein neues Feature:

1. **Spezifikation erstellen** — `speckit specify "Feature-Name"` → `specs/{branch}/spec.md`
2. **Klärungsfragen** — `speckit clarify` → offene Fragen in `spec.md` beantworten
3. **Implementierungsplan** — `speckit plan` → `specs/{branch}/plan.md`
4. **Aufgabenliste** — `speckit tasks` → `specs/{branch}/tasks.md`
5. **Implementieren** — `speckit implement` → Aufgaben aus `tasks.md` abarbeiten
6. **Validieren** — `bash ~/scripts/check-homogeneity.sh "$PWD"` oder
   `pwsh ~/scripts/check-homogeneity.ps1 -TargetDir "$PWD"` → Compliance-Score prüfen

Alle Spec-Artefakte werden im Branch-Verzeichnis `specs/{branch}/` gespeichert und versioniert.

### Governance-Presets

Registrierte Level-0-, Level-1- und Level-2-Repositories installieren
Spec-Kit-Governance-Presets aus der zentralen Matrix
`scripts/config/spec-kit-constitution-governance-presets.json`. Das Standard-Set dieser
Workspace-Familie ist:

| Preset-ID | Name | Version | Priorität |
|---|---|---:|---:|
| `constitution-governance` | Constitution Governance | `v0.1.5` | `5` |
| `security-governance` | Security Governance | `v0.7.5` | `10` |
| `secure-development-assurance-governance` | Secure Development Assurance Governance | `v0.1.11` | `15` |
| `architecture-governance` | Architecture Governance | `v0.6.6` | `20` |
| `isaqb-architecture-governance` | iSAQB Architecture Governance | `v0.2.6` | `30` |
| `a11y-governance` | A11Y Governance | `v0.4.7` | `40` |
| `cross-platform-governance` | Cross-Platform Governance | `v0.2.6` | `50` |
| `agent-parity-governance` | Agent Parity Governance | `v0.4.6` | `60` |
| `model-routing-governance` | Model Routing Governance | `v0.2.9` | `61` |
| `intake-authoring-governance` | Intake Authoring Governance | `v0.3.14` | `64` |
| `intake-review-governance` | Intake Review Governance | `v0.2.9` | `65` |
| `intake-sequencing-governance` | Intake Sequencing Governance | `v0.2.14` | `66` |
| `autonomous-run-governance` | Autonomous Run Governance | `v0.4.12` | `70` |
| `parallel-autonomous-run-governance` | Parallel Autonomous Run Governance | `v0.2.13` | `80` |
| `project-statistics-governance` | Project Statistics Governance | `v0.1.5` | `90` |


Authoring erzeugt aus ausdruecklich benannten geordneten UTF-8-Quellen genau
einen Intake und ein Receipt, startet aber keine Folgeaktion. Review prueft den
gespeicherten Intake unabhaengig. Sequencing verwaltet Reihenfolge, bindende
Abhaengigkeiten und naechste Kandidaten, startet aber keine Arbeit. Das
Registry-Profil `model-routing-twelve-governance-presets` waehlt alle vier;
Neun-, Zehn- und Elf-Preset-Profile bleiben kompatibel. Konkrete Modelle bleiben
maschinenlokal. Lernendenlaeufe bleiben separat
beauftragungspflichtig.
Series-Reviews verwenden Request und Result nach Schema 1.1. Der normalisierte
Request-Hash, Zielrollen, exakte Reihenfolge, Roots und der azyklische
Vorgaengergraph werden gemeinsam validiert; unklare Beziehungen fuehren zu
`NeedsClarification`.

#### Preset-Prioritäten lesen

Kleinere Zahlen haben bei Spec Kit die höhere Auflösungspriorität. Die Zahl
entscheidet nur bei gleichnamigen Templates, Befehlen oder Addenda, welche
Preset-Schicht zuerst berücksichtigt wird. `replace` lässt die höchste Schicht
gewinnen; `prepend`, `append` und `wrap` kombinieren geordnete Schichten.
Projektlokale Overrides stehen vor installierten Presets. Gleiche Zahlen werden
nach Preset-ID sortiert, sollten für eine verständliche Policy aber vermieden
werden.

Priorität installiert, aktiviert oder startet nichts und erteilt keine
Remote- oder Admin-Rechte. `64 → 65 → 70 → 80` beschreibt die fachliche
Schichtung von Authoring, Review, autonomem Einzel-Lauf und paralleler
Koordination, nicht eine automatische Befehlskette. Die wirksame Auflösung wird
mit `specify preset list`, `specify preset info <id>` und
`specify preset resolve <template>` geprüft.

#### Zusammenspiel von Intake und autonomen Läufen

Die vier Workflow-Presets können eine kontrollierte, hashgebundene Kette
bilden:

```text
Quellen
  -> speckit.intake-create
  -> Intake + Receipt (`ReadyForReview`)
  -> speckit.intake-review
  -> `Ready` oder menschlich akzeptiertes `ReadyWithAcceptedRisks`
  -> speckit.autonomous oder speckit.parallel-autonomous
```

Die Pfeile sind manuelle Übergaben. `ReadyForReview` ist noch keine
Review-Freigabe. Wenn die Repository-Policy Intake Review verlangt, prüft
Preset 7 das aktuelle Ergebnis und den normalisierten Intake-Hash vor Branch,
Feature und Specify. Preset 8 prüft ein verpflichtendes Campaign-Review vor
der Worktree-Erstellung, ordnet jeden eindeutigen Intake und jeden Worker zu,
gleicht den Kampagnen-DAG ab und validiert den Review-Hash bei Resume erneut.
Preset 8 koordiniert; Preset 7 steuert weiterhin jeden Worker-Lebenszyklus.

Fehlende Evidence, Hashdrift, offene materielle Fragen, Critical-/High-Findings
oder nicht menschlich akzeptierte Risiken blockieren ein aktiviertes Gate.
Kein Receipt, Review-Ergebnis oder Prioritätswert erteilt Delivery- oder
Admin-Rechte.

`autonomous-run-governance` ist Teil der 15er-Matrix. Vollständige
autonome Läufe bleiben ausdrücklich delegationspflichtig. `LocalImplementation` ist der
sichere Default; Installation erteilt keine Remote-, Merge- oder Bypass-Rechte.
`speckit.autonomous-status` prueft einen Lauf read-only,
`speckit.autonomous-stop` pausiert kooperativ am naechsten sicheren Grenzpunkt,
und `speckit.autonomous-resume` ist fuer `PausedByUser` verpflichtend. Ein
gespeicherter Delivery-Modus ist keine aktuelle Berechtigung. Nach Preset- oder
Governance-Drift werden neue zwingende Korrektheits-, Sicherheits-,
Berechtigungs- und Evidenzregeln minimal mit akzeptierten Plan-, Task- und
Checklist-Artefakten abgeglichen; Effizienzpraeferenzen loesen keine
rueckwirkende Neugenerierung aus.

`parallel-autonomous-run-governance` startet durch seine Installation keine
Kampagne. Ausdruecklich delegierte Kampagnen verwenden getrennte Worktrees,
maximal drei gleichzeitig aktive Worker, optionale agentenneutrale
Runner-Metadaten, kooperatives Stop/Resume und eine providergebundene,
fortsetzbare Konsolidierung. `Completed` folgt erst nach Synchronisation,
manifestdeklarierten Post-Merge-Aktionen und Abschlussvalidierung. Reale
Kampagnen setzen in jedem Worker-Repository ein installiertes und aktiviertes
`autonomous-run-governance >=0.2.2` voraus. Preset 7 mit Prioritaet `70`
liefert den Worker-Lebenszyklus; Preset 8 mit Prioritaet `80` koordiniert die
Kampagne. Ein fehlendes, deaktiviertes oder zu altes Preset 7 beendet den
Preflight vor dem Worker-Start. `requireAutonomousPreset: false` ist nur fuer
isolierte interne Fixtures zulaessig und kein Produktionsmodus.

Die ursprünglichen sechs Presets sind seit 2026-05-04 und
`autonomous-run-governance` v0.2.2 ist seit 2026-07-17 im `github/spec-kit`
Community-Katalog enthalten. Registrierte Level-0-, Level-1- und
Level-2-Repositories verwenden standardmäßig alle 15 Presets, sofern keine
begründete Ausnahme dokumentiert ist. Nach Installation oder Update prüfen:
`install-spec-kit-governance-presets.* --check-only` / `-CheckOnly`,
`specify preset list`,
`specify preset info <id>` und bei Template-Fragen `specify preset resolve
<template>`. `.specify/presets/` wird committed, `.specify/presets/.cache/`
nicht. Alle acht Presets erzeugen oder verlangen audit-ready Spec-Kit-Run-Evidenz mit `Applicable` / `N/A` / `Open`, Begruendung, Evidenzpfad, Reviewer, Restrisiko und Follow-up.
`parallel-autonomous-run-governance` v0.2.13 ist eigenstaendig veroeffentlicht;
v0.2.2 wurde mit `github/spec-kit#3591` fuer den Community-Katalog eingereicht.
Bei jeder Preset-Version oder Prioritätsänderung zuerst die zentrale Matrix
aktualisieren und danach README-Tabellen, Constitution, Agenten-Dateien und
Templates gemeinsam prüfen.

Community-Einreichungen werden nur aus Level 0 vorbereitet. Praktischer Einsatz,
commitgebundene E2E-Feldevidence und Aussagegrenze bleiben getrennt. Evidence
nennt Version, Plattform, Szenario, `ExactVersion` / `Historical` /
`LaterVersion` sowie `Positive` / `Partial` / `NotCovered`; nur `Positive` ist
ein begrenzter Funktionsnachweis. Die zentrale Vorlage steht unter
`docs/runbooks/preset-e2e/README.md`.

*Community submissions are prepared only from Level 0. Separate practical use,
commit-bound E2E field evidence, and the claim boundary. State version,
platform, scenario, version relation, and evidence status; only `Positive` is a
bounded functional result. Use the central preset E2E runbook template.*

Plattformnachweise laufen agentenneutral macOS-first: zuerst lokal im passenden
Safe Mode, bei fehlendem Linux-Host in einem isolierten nativen Container oder
eng begrenzter nativer Linux-CI und bei fehlendem Windows-Host in eng begrenzter
nativer Windows-CI. Evidence bindet exakten Commit, Befehl, Runner/Plattform,
Exitcode, Payload-/Entscheidungs-SHA-256 und Nullschreibwerte. Ein Teilnachweis
ist kein vollständiger Regressionspass.

---

## Spec-kit Workflow

New features in this workspace are developed following the **Specification-Driven Development (SDD)** workflow.
The workflow uses the `speckit` CLI tool (GitHub Copilot Skill).

Steps for a new feature:

1. **Create specification** — `speckit specify "Feature Name"` → `specs/{branch}/spec.md`
2. **Clarification questions** — `speckit clarify` → answer open questions in `spec.md`
3. **Implementation plan** — `speckit plan` → `specs/{branch}/plan.md`
4. **Task list** — `speckit tasks` → `specs/{branch}/tasks.md`
5. **Implement** — `speckit implement` → work through tasks in `tasks.md`
6. **Validate** — `bash ~/scripts/check-homogeneity.sh "$PWD"` or
   `pwsh ~/scripts/check-homogeneity.ps1 -TargetDir "$PWD"` → check compliance score

All spec artefacts are stored and versioned in the branch directory `specs/{branch}/`.

### Governance Presets

Registered level-0, level-1, and level-2 repositories install Spec Kit
governance presets from the central matrix
`scripts/config/spec-kit-constitution-governance-presets.json`. The standard set for this
workspace family is:

Platform evidence follows an agent-neutral macOS-first path: matching local
safe mode first, isolated native Linux container or narrowly scoped native
Linux CI when no Linux host is available, and narrowly scoped native Windows
CI when no Windows host is available. Evidence binds the exact commit,
command, runner/platform, exit code, payload and decision SHA-256, and
zero-write values. A partial proof is not a full regression pass.

| Preset ID | Name | Version | Priority |
|---|---|---:|---:|
| `constitution-governance` | Constitution Governance | `v0.1.5` | `5` |
| `security-governance` | Security Governance | `v0.7.5` | `10` |
| `secure-development-assurance-governance` | Secure Development Assurance Governance | `v0.1.11` | `15` |
| `architecture-governance` | Architecture Governance | `v0.6.6` | `20` |
| `isaqb-architecture-governance` | iSAQB Architecture Governance | `v0.2.6` | `30` |
| `a11y-governance` | A11Y Governance | `v0.4.7` | `40` |
| `cross-platform-governance` | Cross-Platform Governance | `v0.2.6` | `50` |
| `agent-parity-governance` | Agent Parity Governance | `v0.4.6` | `60` |
| `model-routing-governance` | Model Routing Governance | `v0.2.9` | `61` |
| `intake-authoring-governance` | Intake Authoring Governance | `v0.3.14` | `64` |
| `intake-review-governance` | Intake Review Governance | `v0.2.9` | `65` |
| `intake-sequencing-governance` | Intake Sequencing Governance | `v0.2.14` | `66` |
| `autonomous-run-governance` | Autonomous Run Governance | `v0.4.12` | `70` |
| `parallel-autonomous-run-governance` | Parallel Autonomous Run Governance | `v0.2.13` | `80` |
| `project-statistics-governance` | Project Statistics Governance | `v0.1.5` | `90` |

Authoring creates one intake
and receipt from explicit ordered UTF-8 sources without starting a downstream
command. Review evaluates that intake independently. Sequencing manages order,
binding dependencies, and next candidates without starting work. Registry
profile `model-routing-twelve-governance-presets` selects all four; prior
nine-, ten-, and eleven-preset profiles remain compatible. Concrete models
remain machine-local. Learner runs still require
explicit authorization.
Series reviews use schema 1.1 for request and result. They jointly validate the
normalized request hash, target roles, exact order, roots, and the acyclic
predecessor graph; ambiguous relations result in `NeedsClarification`.

#### Reading preset priorities

Lower numbers have higher resolution precedence in Spec Kit. Priority matters
only when templates, commands, or addenda share a name. `replace` lets the
highest-precedence layer win; `prepend`, `append`, and `wrap` compose ordered
layers. Project-local overrides come before installed presets. Equal numbers
are ordered by preset ID, but distinct values communicate policy more clearly.

Priority installs, enables, and starts nothing, and it grants no remote or
administrative authority. `64 → 65 → 70 → 80` describes the conceptual
layering of Authoring, Review, one autonomous run, and parallel coordination;
it is not an automatic command chain. Verify effective resolution with
`specify preset list`, `specify preset info <id>`, and
`specify preset resolve <template>`.

#### How intake and autonomous runs work together

The four workflow presets can form a controlled, hash-bound chain:

```text
Sources
  -> speckit.intake-create
  -> intake + receipt (`ReadyForReview`)
  -> speckit.intake-review
  -> `Ready` or human-approved `ReadyWithAcceptedRisks`
  -> speckit.autonomous or speckit.parallel-autonomous
```

The arrows are manual handoffs. `ReadyForReview` is not review acceptance.
When repository policy requires Intake Review, Preset 7 validates the current
result and normalized intake hash before branch, feature, and Specify. Preset
8 validates required campaign review before worktree creation, maps each
unique intake and worker, aligns the campaign DAG, and revalidates the review
hash on resume. Preset 8 coordinates while Preset 7 continues to govern every
worker lifecycle.

Missing evidence, hash drift, unanswered material questions, Critical/High
findings, or risks without human acceptance block an enabled gate. No receipt,
review result, or priority value grants delivery or administrative authority.

`autonomous-run-governance` is part of the standard fifteen-preset matrix.
Complete autonomous runs still require explicit delegation. `LocalImplementation` is the safe default;
installation grants no remote, merge, or bypass authority.
`speckit.autonomous-status` inspects a run read-only,
`speckit.autonomous-stop` pauses cooperatively at the next safe boundary, and
`speckit.autonomous-resume` is mandatory for `PausedByUser`. A recorded delivery
mode is not current authority.
After preset or governance drift, new mandatory correctness, security,
permission, and evidence-integrity rules are minimally reconciled with accepted
Plan, Tasks, and checklist artifacts; efficiency preferences do not trigger
retroactive regeneration.

Installing `parallel-autonomous-run-governance` does not start a campaign.
Explicitly delegated campaigns use separate worktrees, at most three active
workers, optional agent-neutral runner metadata, cooperative stop/resume, and
provider-gated resumable consolidation. `Completed` follows only after
synchronization, manifest-declared post-merge actions, and final validation.
Real campaigns require installed and enabled
`autonomous-run-governance >=0.2.2` in every worker repository. Preset 7 at
priority `70` supplies the worker lifecycle; Preset 8 at priority `80`
coordinates the campaign. A missing, disabled, or outdated Preset 7 fails
preflight before any worker starts. `requireAutonomousPreset: false` is valid
only for isolated internal fixtures and is not a production mode.

The original six presets have been in the `github/spec-kit` community catalog
since 2026-05-04, and `autonomous-run-governance` v0.2.2 was verified there on
2026-07-17. Registered level-0, level-1, and level-2 repositories default to
all 15 presets unless a justified exception is documented. After install or
update, verify with `install-spec-kit-governance-presets.* --check-only` /
`-CheckOnly`, `specify preset list`, `specify preset info <id>`, and for template questions
`specify preset resolve <template>`. Commit `.specify/presets/`, but not
`.specify/presets/.cache/`. All eight presets produce or require audit-ready Spec-Kit run evidence with `Applicable` / `N/A` / `Open`, rationale, evidence path, reviewer, residual risk, and follow-up.
`parallel-autonomous-run-governance` v0.2.13 is published independently;
v0.2.2 was submitted to the community catalog as `github/spec-kit#3591`.
For every preset version or priority change, update the central matrix first,
then review README tables, constitution, agent guidance files, and templates
together.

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

## Governance-Jahrespruefung und Lieferstufen / Annual governance review and delivery stages

DE: Die urspruenglichen sechs Governance-Presets plus Secure Development
Assurance werden am 3. Oktober jaehrlich geprueft; naechster Termin
2027-10-03, 10:00 Europe/Berlin. Anlasspruefungen verschieben den Termin nicht.
Die Automation liest und berichtet nur; Aenderungen brauchen einen Auftrag.
Lieferung: A Home Baseline/betroffene Home Runtime, B zwei je Vorhaben benannte
public Level-2-Piloten, C restliche betroffene public Level-2-Verbraucher erst
nach separatem Auftrag, D restliche betroffene Flotte nach erneutem Auftrag.
Aktuelle Piloten: Show-CommandTui400 und TinyCalc. Keine implizite Flotten-,
Werkzeuginstallations-, Produktlauf- oder Community-Autoritaet. Admin-Bypass
nur nach erfolgreich abgeschlossenen technischen Checks des exakten Heads.
EN: Review the original six governance presets plus Secure Development
Assurance annually on 3 October; next due 2027-10-03 at 10:00 Europe/Berlin.
Event reviews do not reset the date. Automation only reads and reports.
Deliver central/runtime first, then two named public Level-2 pilots. Remaining
public Level-2 consumers require a separate request; the remaining affected
fleet requires another request. No implicit tool, product or community authority.
See docs/maintenance/governance-review-and-rollout.md in the Level-0 source.
