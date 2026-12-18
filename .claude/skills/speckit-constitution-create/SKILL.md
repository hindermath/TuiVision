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
