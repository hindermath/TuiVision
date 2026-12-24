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
