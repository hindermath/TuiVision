---
name: speckit-tasks
description: Break down implementation plans into actionable task lists.
compatibility: Requires spec-kit project structure with .specify/ directory
metadata:
  author: github-spec-kit
  source: preset:security-governance
---

# Speckit Tasks Skill

Before continuing, apply the Security Governance preset:

- convert MSL applicability and justification needs into explicit tasks
- convert security obligations into explicit tasks
- include evidence-production tasks under `docs/security/`
- avoid leaving secure-development work as undocumented assumptions

DE: Vergleiche Beobachtung und Freigabe. Halte ungeklärte Nebenwirkungen nach jedem Versuch offen. Nutze `toolRunId` im `security-checklist-template` je Versuch.
EN: Compare observations with approvals. Keep unresolved effects open after each attempt. Use `toolRunId` in `security-checklist-template` per attempt.

Before continuing, apply the Architecture Governance preset:

- convert architecture obligations into explicit tasks
- include `docs/security/` evidence updates
- add BSI C3A cloud autonomy applicability tasks when cloud services or
  provider-dependent deployments are in scope
- do not leave threat-modeling or ADR work implicit

## Dateien und Zuständigkeit / Files and ownership

DE: Ordne in der Architekturplanung jedem Pfad eine Rolle zu. Unveränderliche Vorgänger
erhalten Quelle, Prüfsumme und Verbraucher. Für gemeinsam gepflegte Dateien benenne einen
Schreiber pro Zeitfenster, Leser, Sperre und Freigabepunkt. Trenne erzeugte Ausgaben von
Quellen. Prüfe die Bindung vor Start und Übergabe. Abweichungen erfordern einen neuen
abgestimmten Stand und eine Prüfung der abhängigen Komponenten.

EN: Classify each path during architecture planning. Record source, digest and consumers for
immutable predecessors. For shared files identify one writer per interval, readers, lock and
release point. Distinguish generated outputs from sources. Verify bindings before start and
handoff. Drift requires a newly agreed baseline and checks of dependent components.

Before continuing, apply the iSAQB Architecture Governance preset:

- convert architecture goals, quality scenarios, views, ADRs, risks, and
  technical debt into explicit tasks
- include concrete evidence-production tasks under `docs/architecture/`
- add architecture-review tasks for significant structure, interface,
  runtime, or deployment changes
- if security-relevant architecture is affected, include the corresponding
  secure-architecture tasks from `architecture-governance`

Before continuing, apply the A11Y Governance preset:

- convert accessibility expectations into explicit tasks
- convert bilingual delivery work into explicit tasks
- do not leave A11Y or language review implicit

## Bedienung und Fehlerkorrektur / Interaction and recovery

DE: Prüfe je Bedienweg Fokus, Eingabe, Auswahl, ausgelöste Aktion, Rückmeldung und Korrektur. Erfasse je nach Oberfläche Größenänderung und Rückkehr zum Terminal sowie Lesereihenfolge, Sprachwechsel, Sprungziel und Rückweg im fertigen Dokument. Trenne automatische Prüfung, Simulation, persönliche Bedienung und Hilfsmittel. Ein Werkzeugwert allein belegt keine Konformität.

EN: For each interaction record focus, input, selection, actual action, feedback and recovery. Where applicable check resize and terminal restoration, reading order, language changes, destinations and return links in the final document. Separate automated checks, simulation, personal use and assistive technology. A score alone cannot establish conformance.

## Getrennte Prüfergebnisse / Separate results

DE: Führe je Ausgabe vier eigene Nachweise. Prüfe erst eine vollständige Bedienaufgabe mit
Fehlerkorrektur, dann Tastaturzugang, Fokus und Rückkehr. Prüfe anschließend Überschriften,
Lesereihenfolge, Sprachen und Alternativtexte. Teste zuletzt mit konkreter Assistenztechnik.
Nenne pro Prüfung Artefakt, Plattform, Hilfsmittelversion, Bedienfolge, Soll, Ist und
Grenze. Fehlende Praxisprüfung bleibt offen. Ein Werkzeugwert allein bestätigt keine
Konformität.

EN: Keep four records per output. Exercise a complete user task with recovery, then keyboard
access, focus and exit. Check headings, reading order, languages and text alternatives.
Finally test with actual assistive technology. Record artifact, platform, tool version,
actions, expected and actual results and limits per check. Missing practical tests stay
open. A tool score alone cannot establish compliance.

Before continuing, apply the Cross-Platform Governance preset:

- add explicit tasks for both `*.sh` and `*.ps1` variants in the same
  change
- add tasks for the Unix man-page and the bilingual PowerShell help
  block
- add a task to expose the PowerShell variant as a Cmdlet with an
  approved `Verb-Noun` name
- add a parity-verification task using the script-parity checklist

## Start aus dem ausgelieferten Paket / Packaged startup

DE: Übernimm die Beispiele aus dem fertigen Handbuch. Starte das ausgelieferte Paket je unterstützter Umgebung mit frischem Benutzerprofil aus einem anderen Ordner, auch mit Leerzeichen im Pfad. Belege Startordner, aufgelöste Laufzeit, geladene Komponenten, Soll- und Istausgabe, Fehlerkorrektur und Beenden. Ein fehlgeschlagener Start bleibt ein Fehler.

EN: Copy examples from the final manual. In each supported environment launch the delivered package under a fresh user profile from an unrelated working directory, including a path with spaces. Record the resolved runtime, loaded components, expected and actual output, recovery and exit. Failure to start is a failure.

## Ausführungsumgebung / Execution environment

DE: Belege pro Ziel den Host oder Gast, Betriebssystem, Architektur, Shell, Arbeitsordner,
aufgelöste Build-Werkzeuge, aktive Laufzeit, tatsächliche Ausgabepfade und erforderliche
Umgebungsvariablen ohne Geheimnisse. Prüfe das erzeugte Paket aus einem frischen
Benutzerkontext. Vergleiche nach Wiederaufnahme die Bindung. Abweichungen vor Produkttests
klären und betroffene Starts wiederholen.

EN: For each target record host or guest, OS, architecture, shell, working directory,
resolved build tools, active runtime, actual output paths and required environment variables
without secrets. Launch the built package in a fresh user context. Compare bindings after
resume. Resolve drift before product testing and repeat affected launches.

Before continuing, apply the Agent Parity Governance preset:

- add explicit tasks to update every maintained agent surface in the
  same change
- add tasks to propagate shared rules into project templates and the
  local constitution mirror
- add a parity-verification task using the agent-parity checklist

## Befehlsgleichheit nach Installation / Generated command parity

DE: Prüfe nach Installation und Aktualisierung je aktiviertem Agenten den tatsächlich aufgelösten Befehl, Rollen, Vorlagen und Hilfe gegen die freigegebene Quelle. Erfasse fehlende Einträge und veraltete Inhalte getrennt vom Bedarf zur Neugenerierung. Sichere lokale Ergänzungen, prüfe die Vorschau und vergleiche nach genehmigter Neugenerierung erneut. Fehlende Beiträge, nicht ersetzte Platzhalter oder ein ungültiger Skriptpfad im erzeugten Befehl blockieren die Freigabe. Prüfe bei mehreren Quellen die vollständige Zusammensetzung. Erzeuge betroffene Ausgaben aus dieser geprüften Fassung neu.

EN: After installation and update, compare each enabled agent’s resolved command, roles, templates and help with the approved source. Record missing and stale content separately from required regeneration. Preserve local overrides, preview changes and compare again after authorized regeneration. Missing contributions, unresolved placeholders or an invalid script path in a generated command block acceptance. For multiple sources verify the full composition. Regenerate affected outputs from that verified composition.

<!-- documentation-review:start -->
## Dokumentation bei jeder Änderung prüfen / Review documentation on every change

DE: Prüfe bei der Planung und erneut am endgültigen Diff alle betroffenen Leserwege
vom Einstieg bis zu Anleitungen, Beispielen, Vorlagen und Sprachfassungen.
Aktualisiere und prüfe betroffene Dokumente im selben Änderungssatz. Alle
gepflegten Agentenflächen müssen diese Pflicht erhalten. Belege je Änderung
genau eine Entscheidung im gemeinsamen Nachweis. Fehlende oder veraltete
Anweisungen blockieren den Abschluss.

EN: At planning and again against the final diff, trace affected reader paths
from entry points to guides, examples, templates and language partners.
Update and verify affected documents in the same change. Every maintained
agent surface must carry this obligation. Record exactly one decision per
change in the shared evidence. Missing or stale instructions block closeout.

- `schemaVersion` 1.2 · sortierte Pfade / sorted paths `changedPaths` · `changeSetSha256`
- Je / per `changeId` — `UpdateRequired` | `NoUpdateRequired` | `GeneratedUpdate` | `FollowUp`
- Nachweise / evidence — `planningReview`, `finalReview`, `affectedDocuments`,
  `reviewedDocuments`, `validationResults`, `exampleVerification`, `languageParity`

## Dokumente vor der Übergabe / Documents before handoff

DE: Vergleiche bei Planung und Abschluss alle Leserwege mit dem Gesamtdiff seit dem
gebundenen Start. Je betroffenem Pfad genau ein Eigentümer in `affectedDocuments`. Ein
Eintrag in `reviewedDocuments` ist nur eine Prüfung. Geänderte Quelle separat als
`UpdateRequired` führen. Für `GeneratedUpdate` nur Ausgaben angeben, die Quelle in
`generatedSource.path` referenzieren. Nach dem Rendern Ausgabe neu lesen, Hash und relative
Ziele prüfen. Fehlende, ignorierte oder doppelt zugeordnete Pflichtdateien sperren die
Übergabe.

Prüfe Beispiele vom dokumentierten Startordner aus mit den ausgelieferten Dateien.
Vergleiche Ergebnis, Fehler, Korrektur und Ende. Protokolliere die beobachteten Werte. Nutze
vor jeder Übergabe dieselbe vertrauenswürdige 1.2-Prüfung wie beim Abschluss. Bei Korrektur
nur betroffene Prüfungen und Abhängigkeiten in einer neuen, separat autorisierten Kopie
unabhängig wiederholen. Originalstatus und Quittungen erhalten. Neue ID mit Vorgänger-ID,
Hash, Basis, Umfang und Anlass verknüpfen.

EN: At planning and closeout check reader paths against the cumulative diff from the bound
base. Assign one owner per affected path in `affectedDocuments`. Listing a file in
`reviewedDocuments` only records inspection. Give each edited source its own
`UpdateRequired` decision. List only outputs under `GeneratedUpdate` and reference the
source in `generatedSource.path`. Reopen rendered files, verify hashes and relative targets.
Missing, ignored or multiply assigned required files block handoff.

Exercise examples from the documented starting directory against shipped files. Record
observed success, error, correction and exit. Before each handoff use the same trusted 1.2
check as at closeout. For corrections independently repeat affected checks and their
dependants in a fresh, separately authorized copy. Preserve the original status and
receipts. Link the new ID to the former ID, digest, base, scope and reason.

<!-- documentation-review:end -->

DE: Prüfe das vollständige Projektinventar mit dem lesenden Paketwerkzeug
`.specify/presets/agent-parity-governance/scripts/check-documentation-parity.py` und dem Pfad zu `surfaces.json`.
Belege Ergebnis und fachliche Prüfung. Fehlende Dateien, ungeklärte Unterschiede
oder fehlerhafte Ausgaben bleiben offen. Erhalte lokale Ergänzungen.

EN: Check the full project inventory using the package's read-only
`.specify/presets/agent-parity-governance/scripts/check-documentation-parity.py` with the path to `surfaces.json`.
Record the result and content review. Missing files, unexplained differences
or incorrect outputs remain open. Preserve local extensions.

DE: Plane die abschließende Prüfung aller deklarierten Dateien und erzeugten Befehle gegen ihre Vorlagen und genehmigten Ausgaben.

EN: Schedule the final check of all declared files and generated commands against their templates and approved outputs.

## Sollbestand / Expected inventory

DE: Leite die vollständige Liste der Hinweise, Generatorvorlagen und erzeugten Befehle
unabhängig aus Agentenregister und Generatorplan ab. Übergib jeden Pfad einmal mit
`--required` an `check-documentation-parity.py`. Vergleiche die erzeugten Dateien nach dem
Lauf erneut mit getrennten Sollkopien und erhalte lokale Ergänzungen.

EN: Derive all guidance files, generator templates and rendered commands independently from
the agent registry and generator plan. Pass each path to `check-documentation-parity.py`
with repeated `--required`. After generation compare against independent expected files
again and preserve local additions.

# Command Template: `/speckit.tasks`

Use this command to generate an executable task list from `plan.md` and `spec.md`.

## Required Actions

1. Organize tasks by user story for independent delivery.
2. Include Red-Green-Refactor test tasks before implementation tasks.
3. Include documentation tasks:
   - bilingual updates (German block first, then English)
   - XML documentation completeness
   - `docfx docfx.json` run when API/XML docs changed
   - architecture evidence under `docs/architecture/` when structure, interfaces,
     quality attributes, runtime behavior, deployment, or technical debt changes
4. Include coverage and dependency tasks:
   - coverage evidence for `>=70%` minimum and `>=80%` target tracking
   - `dotnet list package --outdated` review and update tasks
5. Include PR preparation task (purpose, touched projects, test evidence, config/API impact).
6. Create evidence before implementation, schedule one representative vertical
   slice first, and use test-first proof for observable contracts.
7. Group tasks by reviewable outcomes instead of individual evidence cells;
   serialize all shared evidence, version, statistics, workflow, and agent-file
   writes.
8. Include trigger-based validation and only the remote closeout tasks allowed
   by the plan's delivery mode.

## Validation Checklist

- Every code change has corresponding tests.
- Documentation and governance tasks are present.
- Task ordering supports incremental, verifiable delivery.
- Coverage and dependency currency tasks are explicitly scheduled.
- Architecture evidence and `N/A` rationale tasks are explicitly scheduled.
- Task count is proportional to reviewable outcomes, and every iterative or remote phase has a clear completion gate.


Audit-ready evidence requirement:

- Ensure this tasks wrapper requires concrete Markdown evidence/checklist updates for every applicable checkpoint.
- If a checkpoint does not apply in the current Spec-Kit run, require `N/A` with a short rationale instead of omitting it.
- If a checkpoint is undecided, require `Open` with owner, follow-up, and re-evaluation trigger.

## Nutzungshilfe / Reader help

DE: Gemeinsame Regeln auf tatsächlich gepflegten Agentenflächen inhaltlich gleich halten. Diese Command-Erklärung ändert keine Berechtigungen oder Voraussetzungen.
Die bestehenden technischen Feldnamen und Statuswerte nicht übersetzen oder
nur zum Bestehen eines Tests verändern. Einführung, Begriffe, Beispiel,
Ergebnis und Fehlerhilfe stehen im [deutschen Leserpfad](https://github.com/hindermath/spec-kit-preset-agent-parity-governance/blob/main/docs/user-guide.md).

EN: Keep shared rules semantically equivalent across actually maintained agent surfaces. This command explanation changes no authority or prerequisites.
Keep technical field names and states unchanged; never alter them just to pass.
See the [English reader path](https://github.com/hindermath/spec-kit-preset-agent-parity-governance/blob/main/docs/user-guide.EN.md)
for introduction, terms, example, result and troubleshooting.


Audit-ready evidence requirement:

- Ensure this tasks wrapper requires concrete Markdown evidence/checklist updates for every applicable checkpoint.
- If a checkpoint does not apply in the current Spec-Kit run, require `N/A` with a short rationale instead of omitting it.
- If a checkpoint is undecided, require `Open` with owner, follow-up, and re-evaluation trigger.

## Nutzungshilfe / Reader help

DE: Dieselbe fachliche Funktion auf benannten Plattformen prüfen, ohne nicht ausgeführte Tests zu behaupten. Diese Command-Erklärung ändert keine Berechtigungen oder Voraussetzungen.
Die bestehenden technischen Feldnamen und Statuswerte nicht übersetzen oder
nur zum Bestehen eines Tests verändern. Einführung, Begriffe, Beispiel,
Ergebnis und Fehlerhilfe stehen im [deutschen Leserpfad](https://github.com/hindermath/spec-kit-preset-cross-platform-governance/blob/main/docs/user-guide.md).

EN: Check the same functional behaviour on named platforms without claiming unperformed tests. This command explanation changes no authority or prerequisites.
Keep technical field names and states unchanged; never alter them just to pass.
See the [English reader path](https://github.com/hindermath/spec-kit-preset-cross-platform-governance/blob/main/docs/user-guide.EN.md)
for introduction, terms, example, result and troubleshooting.


Audit-ready evidence requirement:

- Ensure this tasks wrapper requires concrete Markdown evidence/checklist updates for every applicable checkpoint.
- If a checkpoint does not apply in the current Spec-Kit run, require `N/A` with a short rationale instead of omitting it.
- If a checkpoint is undecided, require `Open` with owner, follow-up, and re-evaluation trigger.

## Nutzungshilfe / Reader help

DE: Nutzbare Oberflächen und verständliche zweisprachige Dokumentation von Anfang an einplanen. Diese Command-Erklärung ändert keine Berechtigungen oder Voraussetzungen.
Die bestehenden technischen Feldnamen und Statuswerte nicht übersetzen oder
nur zum Bestehen eines Tests verändern. Einführung, Begriffe, Beispiel,
Ergebnis und Fehlerhilfe stehen im [deutschen Leserpfad](https://github.com/hindermath/spec-kit-preset-a11y-governance/blob/main/docs/user-guide.md).

EN: Plan usable interfaces and understandable bilingual documentation from the start. This command explanation changes no authority or prerequisites.
Keep technical field names and states unchanged; never alter them just to pass.
See the [English reader path](https://github.com/hindermath/spec-kit-preset-a11y-governance/blob/main/docs/user-guide.EN.md)
for introduction, terms, example, result and troubleshooting.


Audit-ready evidence requirement:

- Ensure this tasks wrapper requires concrete Markdown evidence/checklist updates for every applicable checkpoint.
- If a checkpoint does not apply in the current Spec-Kit run, require `N/A` with a short rationale instead of omitting it.
- If a checkpoint is undecided, require `Open` with owner, follow-up, and re-evaluation trigger.

## Nutzungshilfe / Reader help

DE: Systemaufbau und Architekturentscheidungen mit wenigen passenden Vorlagen erklären. Diese Command-Erklärung ändert keine Berechtigungen oder Voraussetzungen.
Die bestehenden technischen Feldnamen und Statuswerte nicht übersetzen oder
nur zum Bestehen eines Tests verändern. Einführung, Begriffe, Beispiel,
Ergebnis und Fehlerhilfe stehen im [deutschen Leserpfad](https://github.com/hindermath/spec-kit-preset-isaqb-architecture-governance/blob/main/docs/user-guide.md).

EN: Explain system structure and architecture decisions with a few suitable templates. This command explanation changes no authority or prerequisites.
Keep technical field names and states unchanged; never alter them just to pass.
See the [English reader path](https://github.com/hindermath/spec-kit-preset-isaqb-architecture-governance/blob/main/docs/user-guide.EN.md)
for introduction, terms, example, result and troubleshooting.


Audit-ready evidence requirement:

- Ensure this tasks wrapper requires concrete Markdown evidence/checklist updates for every applicable checkpoint.
- If a checkpoint does not apply in the current Spec-Kit run, require `N/A` with a short rationale instead of omitting it.
- If a checkpoint is undecided, require `Open` with owner, follow-up, and re-evaluation trigger.

## C3A-/C5-Evidence-Vertrag / C3A/C5 evidence contract

DE: Bei anwendbarem C3A alle 30 Gruppen aus `c3a-criteria-catalog` v1.0
sichtbar halten; je ausgewaehltem C-/AC-Identifier Evidence und Variante mit
Begruendung erfassen. SI ist Erlaeuterung, kein bestandener Kontrollpunkt.
N/A braucht Begruendung; Open braucht Grund, Owner, Aktion und Wiedervorlage.
Providerbehauptungen von unabhaengiger Pruefung und Kundenpflichten trennen.
C5 Typ 1 ist zeitpunktbezogen und kein Wirksamkeitsnachweis ueber einen
Zeitraum. Typ 2 braucht Pruefzeitraum und Wirksamkeitsbewertung; Unknown bleibt
eine offene Luecke. C5 erfuellt C3A nicht automatisch. Keine Evidence erfinden,
kein Audit oder Zertifikat behaupten und historische Nachweise nicht umschreiben.

EN: For applicable C3A, retain all 30 groups from `c3a-criteria-catalog` v1.0;
record exact selected C/AC IDs, variant rationale and attributable evidence.
SI informs interpretation, not another passed control. N/A requires rationale;
Open requires reason, owner, action and reevaluation. Distinguish provider
claims, independent review and customer responsibilities. C5 Type 1 is
point-in-time assurance, not sustained operating effectiveness. Type 2 requires
audit period and effectiveness assessment; Unknown remains an open gap.
C5 does not automatically satisfy C3A. Do not fabricate evidence, claim an
audit/certification or rewrite historical records.

## Datenschutz und regulatorische Architektur / Privacy and regulatory architecture

DE: Die projektspezifische Anwendbarkeit von DS-GVO, KI-VO, CRA, NIS2 und
DORA wird durch Security-Evidence gefuehrt; hier keine zweite Rechtsentscheidung
erfinden. Bei installiertem Security-Preset dessen Detailvorlagen nutzen,
sonst gleichwertige projektgefuehrte Nachweise verlinken. Beispielprogramm,
Entwicklungswerkzeuge und Organisation getrennt betrachten; AI-SBOM: N/A
und Ausbildungszweck sind keine allgemeine regulatorische Ausnahme.
Privacy by Design/Default: Datenminimierung, Zweck, Empfaenger, Regionen,
Speicherbegrenzung, Loeschung und Betroffenenrechte in Datenfluessen abbilden.
KI-Tool-/Produktgrenzen, Prompt-, Logging- und Telemetriepfade pruefen.
NIS2-/DORA-relevante Dienstleisterabhaengigkeit, getestete Wiederherstellung,
Verfuegbarkeit, Konzentrationsrisiko und Exit-Faehigkeit rollenbezogen planen.
C3A/C5-Nachweise ersetzen keinen Datenschutz-, NIS2- oder DORA-Nachweis.
EN: Project Security evidence owns GDPR, AI Act, CRA, NIS2 and DORA
applicability; do not create a competing legal decision. Use Security detail
templates when installed, otherwise equivalent project-owned records.
Assess sample product, development tools and organisation separately;
AI-SBOM: N/A and education are not blanket regulatory exemptions.
Map privacy by design/default, minimisation, purpose, recipients, regions,
retention, deletion and subject rights to data flows. Review AI/tool boundaries
and prompt/log/telemetry paths. Plan role-specific supplier dependencies,
tested recovery, availability, concentration risk and exit capability for
NIS2/DORA-related scope. C3A/C5 evidence does not replace regulatory evidence.

- Applicability record / exact scope / owner / review date:
- Personal-data inventory / synthetic-data decision:
- Data flow / purpose / trust boundary / receiver / region:
- Retention / deletion / defaults / subject-rights interface:
- AI/tool usage boundary / prompt and logging safeguards:
- Supplier dependency / tested recovery / exit / concentration risk:
- Legal Open finding / qualified reviewer / next action / due date:

## Nutzungshilfe / Reader help

DE: Sicherheitsentscheidungen zur Systemstruktur nachvollziehbar machen, getrennt von der codebezogenen Security-Prüfung. Diese Command-Erklärung ändert keine Berechtigungen oder Voraussetzungen.
Die bestehenden technischen Feldnamen und Statuswerte nicht übersetzen oder
nur zum Bestehen eines Tests verändern. Einführung, Begriffe, Beispiel,
Ergebnis und Fehlerhilfe stehen im [deutschen Leserpfad](https://github.com/hindermath/spec-kit-preset-architecture-governance/blob/main/docs/user-guide.md).

EN: Make system-structure security decisions traceable, separately from code-level security verification. This command explanation changes no authority or prerequisites.
Keep technical field names and states unchanged; never alter them just to pass.
See the [English reader path](https://github.com/hindermath/spec-kit-preset-architecture-governance/blob/main/docs/user-guide.EN.md)
for introduction, terms, example, result and troubleshooting.


Audit-ready evidence requirement:

- Ensure this tasks wrapper requires concrete Markdown evidence/checklist updates for every applicable checkpoint.
- If a checkpoint does not apply in the current Spec-Kit run, require `N/A` with a short rationale instead of omitting it.
- If a checkpoint is undecided, require `Open` with owner, follow-up, and re-evaluation trigger.

## Regulatorischer Evidence-Vertrag / Regulatory evidence contract

DE: DS-GVO, KI-VO, CRA, NIS2 und DORA getrennt fuer Beispielprogramm,
Entwicklungswerkzeuge und nutzende Organisation pruefen. Rechtliche Rollen,
Land, datierte Rechtsquelle und Anwendungszeitpunkt nennen; direkte Pflichten
von vertraglichen Kunden-/Lieferkettenanforderungen trennen. Unbekannt bleibt
Open mit Owner, Aktion und Frist. N/A braucht Begruendung und Trigger.
AI-SBOM: N/A entscheidet nicht ueber DS-GVO oder KI-VO. Ausbildung ist keine
allgemeine Ausnahme. Security fuehrt die Anwendbarkeit; Architecture
referenziert diese Entscheidung fuer Datenfluesse, Schutz und Resilienz.
Technische Pruefung ist keine Rechtsfreigabe. Historische Evidence erhalten.
EN: Assess GDPR, AI Act, CRA, NIS2 and DORA separately for the sample product,
development tooling and operating organisation. Record roles, jurisdiction,
dated legal source and application date; separate direct and contractual
duties. Unknown remains Open with owner, action and due date; N/A needs
rationale and trigger. AI-SBOM: N/A does not decide GDPR/AI Act applicability.
Education is not a blanket exemption. Security owns applicability;
Architecture links decisions to data flows, safeguards and resilience.
Technical validation grants no legal approval; preserve historical evidence.

Use regulatory-applicability-template as the index and link
gdpr-applicability-template, ai-act-applicability-template,
cra-applicability-template, nis2-applicability-template and
dora-applicability-template where relevant. An unfilled record is not evidence.

## Nutzungshilfe / Reader help

DE: Sichere Entwicklung planen und begründen, ohne eine bestandene Sicherheitsprüfung vorzutäuschen. Diese Command-Erklärung ändert keine Berechtigungen oder Voraussetzungen.
Die bestehenden technischen Feldnamen und Statuswerte nicht übersetzen oder
nur zum Bestehen eines Tests verändern. Einführung, Begriffe, Beispiel,
Ergebnis und Fehlerhilfe stehen im [deutschen Leserpfad](https://github.com/hindermath/spec-kit-preset-security-governance/blob/main/docs/user-guide.md).

EN: Plan and explain secure development without claiming a passed security assessment. This command explanation changes no authority or prerequisites.
Keep technical field names and states unchanged; never alter them just to pass.
See the [English reader path](https://github.com/hindermath/spec-kit-preset-security-governance/blob/main/docs/user-guide.EN.md)
for introduction, terms, example, result and troubleshooting.
