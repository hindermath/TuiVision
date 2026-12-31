Before continuing, apply the Agent Parity Governance preset:

- plan an atomic update across all maintained agent surfaces
- plan synchronised updates to project templates and the local
  `.specify/memory/constitution.md`
- plan a parity-verification artefact for the change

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

DE: Plane für jede Datei die Prüfung der gemeinsamen Regel und lokaler Ergänzungen. Verknüpfe den Nachweis der Planung.

EN: Plan a check of the shared rule and local extensions for each file. Link the planning evidence.

## Sollbestand / Expected inventory

DE: Leite die vollständige Liste der Hinweise, Generatorvorlagen und erzeugten Befehle
unabhängig aus Agentenregister und Generatorplan ab. Übergib jeden Pfad einmal mit
`--required` an `check-documentation-parity.py`. Vergleiche die erzeugten Dateien nach dem
Lauf erneut mit getrennten Sollkopien und erhalte lokale Ergänzungen.

EN: Derive all guidance files, generator templates and rendered commands independently from
the agent registry and generator plan. Pass each path to `check-documentation-parity.py`
with repeated `--required`. After generation compare against independent expected files
again and preserve local additions.

{CORE_TEMPLATE}

Audit-ready evidence requirement:

- Ensure this plan wrapper requires concrete Markdown evidence/checklist updates for every applicable checkpoint.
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
