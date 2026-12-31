---
name: speckit-constitution-create
description: 'Spec-kit workflow command: speckit-constitution-create'
compatibility: Requires spec-kit project structure with .specify/ directory
metadata:
  author: github-spec-kit
  source: constitution-governance:commands/speckit.constitution-create.md
---

# Constitution Create / Verfassung erstellen

Use the user's explicit request and repository facts to draft a complete,
German-first/English-second constitution. Do not call `speckit.constitution`.
Read `constitution.md`, `.specify/memory/constitution.md`, `.specify/charter/`,
the installed preset manifests, and `specify preset resolve constitution-template`.
If either constitution file already exists, stop and refer to Review or Update.
Never infer the level, parent, rule strength, exception, or ratification date.
Require an explicit context JSON with level, repository mode, project facts and
the bound parent for levels 1 and 2. Integrate the resolved preset addenda into
the draft, preserving their provenance and avoiding contradictory rules.
For levels 1 and 2, require the operator to identify the trusted Level-0 source
checkout separately with `--level0-root` and the trusted workspace root with
`--workspace-root`; never take those paths from the project
context or an untrusted repository file. For a registered fork, verify `origin`
and `upstream` against the approved context and committed Level-0 registry.
Show the full draft and decision points to the user. After explicit approval,
run `.specify/presets/constitution-governance/scripts/constitution-governance.sh create --repo <repo> --context <json>
--candidate <draft> [--level0-root <level0> --workspace-root <workspace>]
--apply --approved-sha256 <candidate sha256>
--approved-preview-sha256 <approvalSha256 from the approved preview>` (or the
PowerShell equivalent in the same installed directory on Windows). Run Status afterwards and report its result.
No commit, push, merge, Home sync or fleet installation follows automatically.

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

## Frühe Bestandsaufnahme / Early inventory

DE: Vor der Planung beide Verfassungsdateien, Herkunft, Elternbindung und konkurrierende
Schreibwege lesend prüfen. Ohne Dateien Erstellung vorschlagen. Bei nur einer Datei,
unterschiedlichen Bytes oder ungeklärter Vererbung mit `NeedsClarification` anhalten. Zwei
gleiche geerbte Kopien ohne gültige lokale Bindung sind Übernahmekandidaten. Für
`AdoptLegacy` Entwurf und Hash separat bestätigen lassen. Gültig gebundene Paare regulär
prüfen. Keine automatische Übernahme oder Versionierung.

EN: Before planning inspect both constitution files, provenance, parent binding and
competing writers read-only. If both are absent propose creation. Stop with
`NeedsClarification` for a single copy, differing bytes or unclear inheritance. Two
identical inherited copies without valid local binding are adoption candidates. Require
separate confirmation of preview and digest for `AdoptLegacy`. Review valid bound pairs
normally. Never infer adoption or versioning rights.
