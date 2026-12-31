## Spec-Kit Run Evidence

- Feature / Spec ID:
- Spec-Kit phase: [specify / plan / tasks / implement / review / release]
- Branch / commit / PR:
- Run date:
- Evidence owner:
- Reviewer:
- Standards / criteria checked: Agent guidance parity, shared instruction synchronization, intentional-deviation evidence, agent-neutral Spec-Kit model routing
- Decision: [Applicable / N/A / Open]
- Evidence path:
- N/A rationale, if not applicable:
- Open follow-up owner and trigger:
- Re-evaluation trigger:
- Certification-readiness note: Use this record to prove that every maintained agent surface was reviewed or that deviations were intentionally documented.

## Audit Evidence Matrix

| Checkpoint / control reference | Applicability | Evidence produced or linked | Result | Residual risk / rationale |
| --- | --- | --- | --- | --- |
| Spec-Kit run scope is identified | [Applicable / N/A / Open] | | [OK / Open / N/A] | |
| Standard-specific criteria are mapped | [Applicable / N/A / Open] | | [OK / Open / N/A] | |
| Evidence artefact path is recorded | [Applicable / N/A / Open] | | [OK / Open / N/A] | |
| N/A decisions are justified | [Applicable / N/A / Open] | | [OK / Open / N/A] | |
| Open findings have owner and trigger | [Applicable / N/A / Open] | | [OK / Open / N/A] | |

## Agent Parity Governance Agent Guidance

- Treat shared agent guidance as a single logical document with multiple
  physical surfaces. Use the project's declared parity set as the source
  of truth.
- Common surfaces include `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`,
  `.github/copilot-instructions.md`, `.cursorrules`, `.windsurfrules`,
  `JUNIE.md`, or project-specific instruction files. Do not assume this
  list is complete.
- Never update one of these files in isolation when the change affects
  shared rules. If you find yourself editing only one, stop and update
  the others in the same change.
- When propagating a shared rule, also update the relevant project
  templates under `.specify/templates/` and `.specify/memory/constitution.md`.
- Document every intentional deviation: which surface deviates, what it
  deviates from, why, and the expected lifetime of the deviation.
- Document every `N/A` decision with rationale; never silently omit.
- Use `agent-parity-checklist-template` as the standard verification
  artefact for shared-guidance changes.
- For repository-fleet changes, enumerate every level and remote explicitly.
  Do not infer complete coverage from a level-2-only registry.
- A propagated rule is complete only after every target records installation,
  validation, commit, push, and remote synchronization or a named blocker.
- Separate generated files from unrelated working-tree changes with an
  explicit path inventory before staging.
- Treat current normative guidance separately from historical statistics,
  changelogs, archived feature evidence, and compatibility aliases.
- Validate equivalent command meaning across generated skills, prompts,
  commands, and instruction files; matching filenames alone are insufficient.
- When project policy declares learner audiences, language order, readability,
  first-use terminology, prior-knowledge limits, or text-first accessibility,
  propagate that complete policy across every maintained agent surface and
  repository-owned Spec Kit template. Do not reduce it to an agent-specific
  summary.

## Runner and Status Metadata

- Runner profiles may identify an agent family and may record an explicitly
  selected model or reasoning effort.
- Never infer an undeclared model or effort from another agent's local
  configuration. Report `agent default / not declared` instead.
- Do not persist credentials, tokens, secret environment variables, or personal
  identifiers in runner or status metadata.
- Per-worker runner metadata may override a campaign fallback, but permission
  and remote authority remain separate and explicit.

## Spec-Kit Model Routing

- Treat model choice as operational agent-routing guidance, not as a
  feature requirement.
- Do not pin model names in `spec.md`, `plan.md`, `tasks.md`, or
  individual feature specs. Those artifacts must remain reproducible even
  when model names change or a different AI agent is used.
- Each agent maps these recommendations to its currently available
  models. Do not derive a fixed vendor or model requirement from this
  preset.
- For Spec-Kit specification, clarification, planning, task generation,
  and analysis, prefer the strongest available frontier reasoning/coding
  model.
- For complete long-running `speckit.implement` or `/speckit-implement`
  runs, prefer the strongest available long-running agent model; use a
  frontier model when maximum judgment quality is more important than
  runtime stability.
- For focused review or CI fixes, prefer a coding-optimized model.
- For trivial cleanup, formatting, or low-risk mechanical edits, a fast
  small coding model is acceptable.
- Use the stable roles `frontier-reasoning`,
  `long-running-implementation`, `coding-review`, `fast-mechanical`, and
  `script-only`. Resolve command roles from installed `model-routing.json`
  files; the strongest applicable wrapper role wins.
- Change models in non-parallel autonomous runs only at a validated phase
  boundary through a new process and SHA-256-bound handoff.
- Local runner profiles must fail closed. Missing profile, model, reasoning
  effort, or successful preflight results in `Blocked`, never a silent
  fallback.

## Audit-Ready Spec-Kit Evidence

- When this preset applies, generated or updated Markdown evidence must include the Spec-Kit run, owner/reviewer, evidence path, applicability decision, N/A rationale where relevant, and open follow-up tracking.
- Do not treat an unfilled starter template as evidence. Evidence exists only after the current run has recorded concrete decisions, paths, and rationale.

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
