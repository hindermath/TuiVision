# Agent Parity Checklist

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

## Scope

- Change description:
- Reviewer:
- Date:
- Pull request / commit reference:

## Maintained Agent Surfaces

List every maintained surface for this project. For each surface,
confirm whether the shared rule landed.

| Surface | Updated? | Location of the change | Notes |
|---------|----------|------------------------|-------|
| Primary agent guidance (name/path): | | | |
| Additional agent guidance (name/path): | | | |
| Additional agent guidance (name/path): | | | |
| Additional agent guidance (name/path): | | | |
| Project-specific guidance (name/path): | | | |
| Project-specific guidance (name/path): | | | |

## Companion Locations

| Location | Updated? | Notes |
|----------|----------|-------|
| `.specify/memory/constitution.md` (or local equivalent) | | |
| `.specify/templates/spec-template.md` | | |
| `.specify/templates/plan-template.md` | | |
| `.specify/templates/tasks-template.md` | | |
| Agent guidance addendum template (if maintained) | | |
| Other template (name): | | |

## Model Routing

| Check | Done? | Notes |
|-------|-------|-------|
| Model-routing guidance, if changed, is present in all maintained agent surfaces | | |
| Guidance is agent-neutral and does not require a specific provider or model | | |
| `spec.md`, `plan.md`, `tasks.md`, and feature specs contain no model-name requirements | | |
| Routing distinguishes planning/analyze, long-running implementation, focused fixes, and trivial mechanical edits | | |
| Every installed preset command is covered by exactly one effective role after strongest-role resolution | | |
| Non-parallel model changes occur only at a validated process boundary with SHA-256-bound handoff | | |
| Missing local model/profile/preflight evidence blocks without silent fallback | | |

## Intentional Deviations

| Surface | What deviates | Why | Expected lifetime |
|---------|---------------|-----|-------------------|
| | | | |

## Verification

- Diffs across all surfaces compared side-by-side:
- Bilingual delivery preserved (DE first, EN second) where applicable:
- Declared audience, prior knowledge, CEFR target, first-use terminology, and
  text-first accessibility are equivalent across all maintained surfaces:
- Wording consistent (no contradictory directives):
- Cross-references valid (paths, anchor links, file names):

## Follow-Up

- Open gaps:
- Required follow-up commits:
- Re-verification trigger:

## Befehlsgleichheit nach Installation / Generated command parity

DE: Prüfe nach Installation und Aktualisierung je aktiviertem Agenten den tatsächlich aufgelösten Befehl, Rollen, Vorlagen und Hilfe gegen die freigegebene Quelle. Erfasse fehlende Einträge und veraltete Inhalte getrennt vom Bedarf zur Neugenerierung. Sichere lokale Ergänzungen, prüfe die Vorschau und vergleiche nach genehmigter Neugenerierung erneut. Fehlende Beiträge, nicht ersetzte Platzhalter oder ein ungültiger Skriptpfad im erzeugten Befehl blockieren die Freigabe. Prüfe bei mehreren Quellen die vollständige Zusammensetzung. Erzeuge betroffene Ausgaben aus dieser geprüften Fassung neu.

EN: After installation and update, compare each enabled agent’s resolved command, roles, templates and help with the approved source. Record missing and stale content separately from required regeneration. Preserve local overrides, preview changes and compare again after authorized regeneration. Missing contributions, unresolved placeholders or an invalid script path in a generated command block acceptance. For multiple sources verify the full composition. Regenerate affected outputs from that verified composition.

- [ ] DE: Agent · Quelle und Version · aufgelöster Pfad · Soll/Ist · lokale Ergänzung · Maßnahme · Nachprüfung. Ist die Hilfe aktuell, die Vorlage aber veraltet, bleibt die Abweichung offen.
- [ ] EN: Agent · versioned source · resolved path · expected/actual · local override · action · recheck. Current help with a stale template still fails parity.

## Sollbestand / Expected inventory

DE: Leite die vollständige Liste der Hinweise, Generatorvorlagen und erzeugten Befehle
unabhängig aus Agentenregister und Generatorplan ab. Übergib jeden Pfad einmal mit
`--required` an `check-documentation-parity.py`. Vergleiche die erzeugten Dateien nach dem
Lauf erneut mit getrennten Sollkopien und erhalte lokale Ergänzungen.

EN: Derive all guidance files, generator templates and rendered commands independently from
the agent registry and generator plan. Pass each path to `check-documentation-parity.py`
with repeated `--required`. After generation compare against independent expected files
again and preserve local additions.

## Nutzungshilfe / Reader help

DE: Gemeinsame Regeln auf tatsächlich gepflegten Agentenflächen inhaltlich gleich halten. Diese Vorlage ist ein auszufüllender Starter, kein bestandener Nachweis. Vorhandene passende Evidence weiterverwenden.
Die bestehenden technischen Feldnamen und Statuswerte nicht übersetzen oder
nur zum Bestehen eines Tests verändern. Einführung, Begriffe, Beispiel,
Ergebnis und Fehlerhilfe stehen im [deutschen Leserpfad](https://github.com/hindermath/spec-kit-preset-agent-parity-governance/blob/main/docs/user-guide.md).

EN: Keep shared rules semantically equivalent across actually maintained agent surfaces. This template is a starter to complete, not passed evidence. Reuse suitable existing evidence.
Keep technical field names and states unchanged; never alter them just to pass.
See the [English reader path](https://github.com/hindermath/spec-kit-preset-agent-parity-governance/blob/main/docs/user-guide.EN.md)
for introduction, terms, example, result and troubleshooting.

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

- [ ] DE: Je Fläche Quelle, aufgelösten Pfad, Soll und Ist, lokale Ergänzungen und Nachprüfung belegen. Für bewusste Abweichungen Grund, Zuständigkeit und Anlass der erneuten Prüfung nennen. Die gemeinsame Prüfpflicht bleibt bestehen.
- [ ] EN: For each surface record source, resolved path, expected and actual output, local extensions and recheck. For intentional deviations give reason, owner and review trigger. The shared review remains mandatory.
- [ ] DE: Planung und endgültigen Diff mit demselben Eintrag verknüpfen. Nach jeder weiteren Änderung erneut prüfen.
- [ ] EN: Link planning and the final diff to the same entry. Recheck after any further change.
