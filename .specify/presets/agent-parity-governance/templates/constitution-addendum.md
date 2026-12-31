## Agent Guidance Parity

### Mandate

Shared AI-agent guidance is only valid when all maintained agent surfaces
stay aligned. Divergent agent instructions create silent process drift
where one tool follows a rule another tool ignores.

### Maintained agent surfaces

Each project MUST declare its maintained agent guidance surfaces in the
local constitution or equivalent governance document. Common surfaces
include:

- `AGENTS.md`
- `CLAUDE.md`
- `GEMINI.md`
- `.github/copilot-instructions.md`
- `.cursorrules`
- `.windsurfrules`
- `JUNIE.md`
- other project-specific instruction files

This preset does not require any specific vendor or agent mix. Only
surfaces declared by the project are mandatory for that project.

### Mandatory rules

- Shared operational rules MUST NOT be updated in only one of the
  maintained agent files.
- Any intentional deviation between surfaces MUST be documented
  explicitly in the same change that introduces it (where it deviates
  and why).
- Shared rules MUST also be propagated to:
  - the relevant project templates under `.specify/templates/`
  - `.specify/memory/constitution.md`
- Runtime guidance text MUST name all maintained agent surfaces — never
  list only one or two.

### Spec-Kit model routing

Spec-Kit model routing guidance is part of shared agent guidance. It MUST
stay agent-neutral and MUST NOT pin provider-specific model names in
feature artifacts.

- `spec.md`, `plan.md`, `tasks.md`, and individual feature specs MUST NOT
  encode model names as requirements.
- Each agent SHOULD map the routing guidance to its currently available
  models.
- Specification, clarification, planning, task generation, and analysis
  SHOULD use the strongest available frontier reasoning/coding model.
- Complete long-running implementation runs SHOULD use the strongest
  available long-running agent model, unless maximum judgment quality is
  more important than runtime stability.
- Focused review and CI fixes SHOULD use a coding-optimized model.
- Trivial cleanup, formatting, or low-risk mechanical edits MAY use a
  fast small coding model.
- Stable routing roles are `frontier-reasoning`,
  `long-running-implementation`, `coding-review`, `fast-mechanical`, and
  `script-only`. Installed presets MUST declare their command mapping in
  `model-routing.json`; the strongest applicable wrapper role wins.
- A non-parallel autonomous run MUST change models only at a validated phase
  boundary through a new process and SHA-256-bound handoff.
- Explicit local runner profiles MUST fail closed. Missing profile, model,
  reasoning effort, or successful preflight MUST result in `Blocked` without automatic
  fallback.

### Atomic change discipline

A single pull request or commit that touches shared agent guidance MUST
include all maintained surfaces. Splitting parity changes across multiple
commits is allowed only if the splitting itself is part of an explicit
migration plan recorded in the change.

### Evidence

- Default location for parity-evidence artefacts: project root and the
  project's declared agent guidance surfaces.
- A `agent-parity-checklist` SHOULD be filed for changes that touch
  shared guidance — see `agent-parity-checklist-template`.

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
