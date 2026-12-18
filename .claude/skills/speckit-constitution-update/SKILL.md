---
name: speckit-constitution-update
description: 'Spec-kit workflow command: speckit-constitution-update'
compatibility: Requires spec-kit project structure with .specify/ directory
metadata:
  author: github-spec-kit
  source: constitution-governance:commands/speckit.constitution-update.md
---

# Constitution Update / Verfassung aktualisieren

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
