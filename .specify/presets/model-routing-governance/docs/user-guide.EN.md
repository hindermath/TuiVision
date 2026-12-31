# Model Routing Governance – User guide

<!-- current-package: 0.3.2 -->

[Deutsch](user-guide.md) · [English overview](../README.EN.md) · [Technical reference](../README.md)

**v0.3.2** · [Release](https://github.com/hindermath/spec-kit-preset-model-routing-governance/releases) · [Version notes v0.3.2](release-0.3.2-validation.md) · [Earlier record v0.1.6](release-0.1.6-validation.md)

[Start](#start) · [Example](#example) · [Terms](#terms) · [Roles](#routing) · [Troubleshooting](#help) · [Sources](#references)

<a id="start"></a>

## First steps

Find out which task a model should handle and whether access has been checked.

For first-year apprentices and above in all four IHK IT occupations. No Spec Kit experience is needed. A preset adds templates or rules to your project.

For IT specialists (application development, systems integration, data and process analysis, digital networking), IT systems electronics technicians, IT systems management trainees and digitalisation management trainees.

Open the root of your initialized Spec Kit project, the folder containing `.specify`. Check the path with `Get-Location` in PowerShell 7 or `pwd` in Bash.

Check the installation with these two terminal commands first. If the preset is missing, see [installation](../README.EN.md).

~~~text
specify preset info model-routing-governance
specify preset resolve model-routing-policy-template
~~~

Expect `info` to show `model-routing-governance` at v0.3.2. `resolve` shows which source provides the template. Check that source before use. If it differs, check the project profile first.

<a id="example"></a>

## Worked example

The profile lists a model for review. `NotChecked` means access is still unknown. Record this and agree on a separate access check if needed. Signing in alone does not prove access to this model.

Name the existing harness and whether you want status only or a local refresh.

Example for your AI assistant chat. Replace sample paths and use only approved data.

~~~text
$speckit-model-routing-status — explain the existing binding and reported limits only; no model invocation, refresh or provider switch.
~~~

**Check the result**

Status or a specific blocker with a next action. The package also supports Claude, Copilot and OpenCode. See [automatic adapters](automatic-discovery.EN.md) for prerequisites and limits.

Discuss open questions. Get the required approval before making changes or delivering work.

<a id="terms"></a>

## Terms and evidence

- **Harness:** Local agent integration; sign-in and availability are not quality evidence.
- **Routing role:** Task class, not a particular model ID or authorization.
- **Preflight:** Check before execution; a model probe may consume quota even without editing project files.

A checksum (hash) helps you detect changes to a file. Keep the original evidence. Where used, `Applicable` means relevant, `N/A` needs a reason and `Open` means unresolved. Record who will follow up and what they should do.

<a id="routing"></a>

## Commands and roles

A role describes the type of task. The table shows the assignments in [model-routing.json](../model-routing.json).

| Command | Role |
|---|---|
| `speckit.model-routing-status` | `fast-mechanical` |
| `speckit.model-routing-refresh` | `frontier-reasoning` |

Installation leaves the model unchanged. Where roles overlap, the autonomous workflow uses the strongest required role. Priority orders templates. Even an access check can use quota and needs separate approval.

<a id="help"></a>

## Troubleshooting

For Claude and Copilot, supply an existing SDK entry point. For OpenCode, identify an already running loopback server and a connected provider. Missing metadata or multiple matching models block selection; see [new-adapter troubleshooting](automatic-discovery.EN.md).

If a command is missing, compare the installed version with the package details. Ask your mentor if unsure. Keep the checks enabled.

The goals are clear language at CEFR B2 and the applicable WCAG 2.2 AA criteria. Check keyboard navigation and screen reader output. List any tests you could not perform.

<a id="references"></a>

## Sources and templates

- [`model-routing-policy-template`](../templates/model-routing-policy-template.json)
- [`model-routing-profiles-template`](../templates/model-routing-profiles-template.json)

These names identify available starters; they are not an instruction to create every file. Reuse existing suitable evidence. JSON field names remain technical identifiers, not translated keys.

- [Manifest and prerequisites](../preset.yml)
- [Stable command-role contract](../model-routing.json)
- [Documentation scope, review and test limits](documentation-closeout.md)

## Configuration and access evidence

Read accessEvidence separately for profile, role binding, authentication and modelAccess. Status and refresh send no model request. NotChecked proves no access. If needed, use a separately authorized live preflight for the specific role, model and current context. Stop on changed binding, denied access or unavailable service and record the reason without credentials.

Successful sign-in cannot prove model access. Record scope and approval before any billable request. A binding change invalidates prior evidence.

DE: `profile` übernimmt den bisherigen Status. Nur bei `Aligned` gilt die lokale Rollenbindung als abgeglichen. In allen anderen Fällen bleibt `roleBinding` auf `Unverified`. `authentication` und `modelAccess` bleiben im lokalen Bericht `NotChecked`. Die bisherigen Exitcodes bleiben erhalten.

EN: `profile` mirrors the existing status. Only `Aligned` confirms local role mapping. Otherwise `roleBinding` is `Unverified`. Local `authentication` and `modelAccess` remain `NotChecked`. Exit codes are unchanged.
