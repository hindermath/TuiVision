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
