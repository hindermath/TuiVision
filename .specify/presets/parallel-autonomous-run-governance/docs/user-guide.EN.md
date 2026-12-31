# Parallel Autonomous Run Governance – User guide

<!-- current-package: 0.5.1 -->

[Deutsch](user-guide.md) · [English overview](../README.EN.md) · [Technical reference](../README.md)

**v0.5.1** · [Release](https://github.com/hindermath/spec-kit-preset-parallel-autonomous-run-governance/releases) · [Version notes v0.5.1](release-0.5.1-validation.md) · [Earlier record v0.2.8](release-0.2.8-validation.md)

[Start](#start) · [Example](#example) · [Terms](#terms) · [Roles](#routing) · [Troubleshooting](#help) · [Sources](#references)

<a id="start"></a>

## First steps

Coordinate independent tasks and check that their results fit together before combining them.

For first-year apprentices and above in all four IHK IT occupations. No Spec Kit experience is needed. A preset adds templates or rules to your project.

For IT specialists (application development, systems integration, data and process analysis, digital networking), IT systems electronics technicians, IT systems management trainees and digitalisation management trainees.

Open the root of your initialized Spec Kit project, the folder containing `.specify`. Check the path with `Get-Location` in PowerShell 7 or `pwd` in Bash.

Check the installation with these two terminal commands first. If the preset is missing, see [installation](../README.EN.md).

~~~text
specify preset info parallel-autonomous-run-governance
specify preset resolve parallel-campaign-template
~~~

Expect `info` to show `parallel-autonomous-run-governance` at v0.5.1. `resolve` shows which source provides the template. Check that source before use. If it differs, check the project profile first.

<a id="example"></a>

## Worked example

Two teams work separately on import and export. Both need to edit the same guide. Assign someone to apply the contributions one at a time. Then check both examples together.

Name the campaign, workers, shared write targets, delivery mode and local runners.

Example for your AI assistant chat. Replace sample paths and use only approved data.

~~~text
$speckit-parallel-autonomous-status — read the campaign, report worker blockers and the next action only. Do not start workers or consolidate.
~~~

**Check the result**

Campaign state, isolated workers, dependencies and consolidation boundary are visible. Parallel workers do not authorize concurrent writes to the same file.

Discuss open questions. Get the required approval before making changes or delivering work.

EN: From 0.4.0 declare `documentationWrites` per worker or series step and [verify documentation evidence](documentation-impact.md).

From 0.3.0 a worker can process ordered requests in the same worktree. [Configure and resume a series](worker-series.md).

Parallel **0.5.1** requires Autonomous **>=0.7.0**. Current examples do not claim a new live campaign test.

<a id="terms"></a>

## Terms and evidence

- **Worker:** Controlled single feature run, not an agent with unlimited authority.
- **Worktree:** Separate Git working copy for a defined task.
- **Consolidation:** Ordered integration of verified worker results under its own authority.

A checksum (hash) helps you detect changes to a file. Keep the original evidence. Where used, `Applicable` means relevant, `N/A` needs a reason and `Open` means unresolved. Record who will follow up and what they should do.

<a id="routing"></a>

## Commands and roles

A role describes the type of task. The table shows the assignments in [model-routing.json](../model-routing.json).

| Command | Role |
|---|---|
| `speckit.parallel-autonomous` | `frontier-reasoning` |
| `speckit.parallel-autonomous-status` | `fast-mechanical` |
| `speckit.parallel-autonomous-stop` | `script-only` |
| `speckit.parallel-autonomous-resume` | `frontier-reasoning` |
| `speckit.parallel-autonomous-consolidate` | `coding-review` |

`script-only` means a script handles the task without a model. Installation leaves the model unchanged. Where roles overlap, the autonomous workflow uses the strongest required role. Priority orders templates. Even an access check can use quota and needs separate approval.

Parallel **0.5.1** requires Autonomous **>=0.7.0**. Current examples do not claim a new live campaign test.

<a id="help"></a>

## Troubleshooting

If a worker lacks Autonomous or its result is stale, do not treat it as complete. Explicitly serialize shared write targets.

If a command is missing, compare the installed version with the package details. Ask your mentor if unsure. Keep the checks enabled.

The goals are clear language at CEFR B2 and the applicable WCAG 2.2 AA criteria. Check keyboard navigation and screen reader output. List any tests you could not perform.

<a id="references"></a>

## Sources and templates

- [`parallel-campaign-template`](../templates/parallel-campaign-template.json)
- [`parallel-runner-profiles-template`](../templates/parallel-runner-profiles-template.json)
- [`parallel-runner-profiles-examples`](../templates/parallel-runner-profiles-examples.json)
- [`parallel-campaign-state-template`](../templates/parallel-campaign-state-template.json)
- [`parallel-worker-result-template`](../templates/parallel-worker-result-template.json)
- [`parallel-autonomous-runbook-template`](../templates/parallel-autonomous-runbook-template.md)
- [`parallel-autonomous-evidence-template`](../templates/parallel-autonomous-evidence-template.md)
- [`parallel-autonomous-retrospective-template`](../templates/parallel-autonomous-retrospective-template.md)

These names identify available starters; they are not an instruction to create every file. Reuse existing suitable evidence. JSON field names remain technical identifiers, not translated keys.

- [Manifest and prerequisites](../preset.yml)
- [Stable command-role contract](../model-routing.json)
- [Documentation scope, review and test limits](documentation-closeout.md)

## Optional feature gate

When the trusted project profile enables `security-scan-governance`, run
`speckit.security-scan-status` before implementation. Stop if the preset is
missing. After functional tests for every feature, including
`LocalImplementation`, request the current subject via `speckit.security-scan`.
Declare `speckit.security-scan-review` as a required gate with command tokens
`Test-FeatureEvidence` and `review`. Only a current `Pass` permits completion
and dependent handoff. Store the immutable review outside the subject and
reference it through `handoffPath` and `handoffSha256`. On resume check
predecessor, digest, expiry and starting state. Reassess the combined PR
head after changes and before merge. No admin bypass for technical findings.
Existing rules remain unchanged without this profile.
Pause descendants for pending receipts. Independent series may continue.
Campaign-wide integrity and security stops still apply. Carry the digest
in worker evidence and check the combined result at consolidation.
