---
name: speckit-constitution-update
description: 'Spec-kit workflow command: speckit-constitution-update'
compatibility: Requires spec-kit project structure with .specify/ directory
metadata:
  author: github-spec-kit
  source: constitution-governance:commands/speckit.constitution-update.md
---

# Constitution Update / Verfassung aktualisieren

Für ein registriertes Level-2-Paar ohne bisherigen Herkunftsvermerk nur
auf ausdrücklichen Auftrag `update --adopt-legacy --expected-sha256 HASH`
mit dem Ist-Prüfwert verwenden. Beide Kopien müssen zum Commit passen.
Die vollständige Historie beider Pfade, lokale Pflichtzeilen, Elternregeln
und Ergänzungen prüfen. Den neuen Text und seine an `legacyCommit` gebundene
`AdoptLegacy`-Vorschau separat freigeben lassen. Bei Drift abbrechen.

Only on explicit request for a registered, previously unmarked Level 2 pair,
use `update --adopt-legacy --expected-sha256 HASH` with the current digest.
Check full history, committed copies, local MUST lines, parent and addenda.
Require specific approval of the replacement and its `AdoptLegacy` preview
bound to `legacyCommit`. Stop on drift. Never retry a failed update by
automatically switching modes.

Read both existing copies, their parent and the user's exact requested changes.
Draft a full replacement with a justified MAJOR, MINOR or PATCH version and
show it before writing. Run the validator in preview mode with `update --repo
<repo> --context <json> --candidate <draft>`. Apply only an explicitly approved
candidate with `--apply --approved-sha256 <candidate sha256>
--approved-preview-sha256 <approvalSha256 from the approved preview> --expected-sha256
<current constitution sha256>`. The script rechecks the exact bytes before
writing. Never choose rule strength or exceptions without human input. Check
Status afterward; do not infer commit, push or merge authority. Invoke the
validator from `.specify/presets/constitution-governance/scripts/`.
For levels 1 and 2, pass the separately selected trusted `--level0-root`
and `--workspace-root` in both preview and apply.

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
