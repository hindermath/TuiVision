---
name: speckit-constitution-review
description: 'Spec-kit workflow command: speckit-constitution-review'
compatibility: Requires spec-kit project structure with .specify/ directory
metadata:
  author: github-spec-kit
  source: constitution-governance:commands/speckit.constitution-review.md
---

# Constitution Review / Verfassung prüfen

Read the current constitution and parent source. Use the read-only validator
`.specify/presets/constitution-governance/scripts/constitution-governance.sh review --repo <repo> --context <json>`
(PowerShell equivalent on Windows). Inspect whether each principle is specific,
testable, justified, and consistent with inherited MUST rules and installed
preset addenda. Record precise source references, conflicts, open facts,
applicable security standards, and a proposed amendment where needed.
For levels 1 and 2, pass the separately selected trusted `--level0-root`
and `--workspace-root`.
Review writes nothing and grants no amendment authority.

## Lokale Registrierung / Local registration (v0.2.0)

DE: Nur für ausdrücklich isolierte Level-1/2-Projekte ohne Git-Remote.
Wähle die vertrauenswürdigen Wurzeln selbst mit `--level0-root` und
`--workspace-root`. Setze im Kontext `repositoryMode` auf `LocalRegistered`,
`repositoryId` auf die eindeutige aktive ID und `registryCommit` auf den
vollständigen geprüften Level-0-Commit. Übergib bei jedem Aufruf zusätzlich
`--local-registered`. Die eingecheckten Zeilen für Ziel und gegebenenfalls
Level-1-Eltern brauchen `registrationMode: LocalRegistered`, eindeutige
relative Pfade und IDs und keine Remote- oder Fork-Angaben. Elternpfad,
Commit und SHA-256 bleiben Pflicht. Bei Drift erneut prüfen und freigeben.
Vorbereitete und nachträglich registrierte Projekte folgen denselben Regeln.
Nie aus einem fehlenden Remote auf diesen Modus schließen. Für Forks
`ExternalRegistered` mit geprüftem `origin` und `upstream` verwenden.

EN: Only for explicitly isolated Level 1/2 projects without Git remotes.
Choose trusted roots independently with `--level0-root` and `--workspace-root`.
Set context `repositoryMode` to `LocalRegistered`, `repositoryId` to the unique
active ID and `registryCommit` to the full reviewed Level 0 commit. Also pass
`--local-registered` on every invocation. Committed target and applicable
Level 1 parent rows need `registrationMode: LocalRegistered`, unique relative
paths and IDs and no remote or fork metadata. Parent path, commit and SHA-256
remain mandatory. Repeat review and approval on drift. Prepared and manually
registered projects follow the same checks. Never infer this mode from a
missing remote. Forks use `ExternalRegistered` with verified `origin` and
`upstream`.
