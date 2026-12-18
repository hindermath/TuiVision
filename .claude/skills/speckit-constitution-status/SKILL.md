---
name: speckit-constitution-status
description: 'Spec-kit workflow command: speckit-constitution-status'
compatibility: Requires spec-kit project structure with .specify/ directory
metadata:
  author: github-spec-kit
  source: constitution-governance:commands/speckit.constitution-status.md
---

# Constitution Status / Verfassungsstatus

Run `.specify/presets/constitution-governance/scripts/constitution-governance.sh status --repo <repo> --context <json>`
(PowerShell equivalent on Windows). Report mirror equality, version, parent
binding, installed addendum inventory, conflicts and open information. This
operation is read-only and does not authorize Create or Update.
For levels 1 and 2, pass the separately selected trusted `--level0-root`
and `--workspace-root`.
