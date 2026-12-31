# Agent Parity Governance – User guide

<!-- current-package: 0.6.1 -->

[Deutsch](user-guide.md) · [English overview](../README.EN.md) · [Technical reference](../README.md)

**v0.6.1** · [Release](https://github.com/hindermath/spec-kit-preset-agent-parity-governance/releases) · [Version notes v0.6.1](release-0.6.1-validation.md) · [Earlier record v0.4.4](release-0.4.4-validation.md)

[Start](#start) · [Example](#example) · [Terms](#terms) · [Roles](#routing) · [Troubleshooting](#help) · [Sources](#references)

<a id="start"></a>

## First steps

Check that all active AI assistants receive the same shared rules.

For first-year apprentices and above in all four IHK IT occupations. No Spec Kit experience is needed. A preset adds templates or rules to your project.

For IT specialists (application development, systems integration, data and process analysis, digital networking), IT systems electronics technicians, IT systems management trainees and digitalisation management trainees.

Open the root of your initialized Spec Kit project, the folder containing `.specify`. Check the path with `Get-Location` in PowerShell 7 or `pwd` in Bash.

Check the installation with these two terminal commands first. If the preset is missing, see [installation](../README.EN.md).

~~~text
specify preset info agent-parity-governance
specify preset resolve agent-parity-checklist-template
~~~

Expect `info` to show `agent-parity-governance` at v0.6.1. `resolve` shows which source provides the template. Check that source before use. If it differs, check the project profile first.

<a id="example"></a>

## Worked example

Logs must omit customer names. Find this rule in the template and in the generated commands. If one assistant lacks it, check the source and compare again after correction.

Name maintained agent files and one changed shared rule.

Example for your AI assistant chat. Replace sample paths and use only approved data.

~~~text
Use agent-parity-checklist-template for our new logging rule. Plan docs/agent-governance/logging-parity.md and updates only for declared agent surfaces. Explain intentional differences.
~~~

**Check the result**

Affected files, shared meaning and intentional differences are recorded. Installation does not automatically synchronize existing files.

Discuss open questions. Get the required approval before making changes or delivering work.

Review documentation for every change at planning and again against the
final diff. A diff shows what changed. Follow all affected links from the
entry point to guides, examples, templates and language partners. Update
and check them in the same change. Link both reviews to exactly one decision
per `changeId`. The [file check and example](documentation-parity.md)
compare instructions across all declared agents and generated commands.
Then check the content for accuracy.

<a id="terms"></a>

## Terms and evidence

- **Agent instructions:** Instruction file for an agent integration actually used by the project.
- **Atomic change:** Review and deliver related rule changes together.
- **Override:** Intentional local override; inspect its effects and differences.

A checksum (hash) helps you detect changes to a file. Keep the original evidence. Where used, `Applicable` means relevant, `N/A` needs a reason and `Open` means unresolved. Record who will follow up and what they should do.

<a id="routing"></a>

## Commands and roles

A role describes the type of task. The table shows the assignments in [model-routing.json](../model-routing.json).

| Command | Role |
|---|---|
| `speckit.specify` | `frontier-reasoning` |
| `speckit.plan` | `frontier-reasoning` |
| `speckit.tasks` | `frontier-reasoning` |

Installation leaves the model unchanged. Where roles overlap, the autonomous workflow uses the strongest required role. Priority orders templates. Even an access check can use quota and needs separate approval.

<a id="help"></a>

## Troubleshooting

Byte equality does not prove semantic equivalence. Do not create unused agent files just for a checklist. Concrete model names do not belong in feature requirements.

If a command is missing, compare the installed version with the package details. Ask your mentor if unsure. Keep the checks enabled.

The goals are clear language at CEFR B2 and the applicable WCAG 2.2 AA criteria. Check keyboard navigation and screen reader output. List any tests you could not perform.

<a id="references"></a>

## Sources and templates

- [`agent-parity-checklist-template`](../templates/agent-parity-checklist-template.md)

These names identify available starters; they are not an instruction to create every file. Reuse existing suitable evidence. JSON field names remain technical identifiers, not translated keys.

- [Manifest and prerequisites](../preset.yml)
- [Stable command-role contract](../model-routing.json)
- [Documentation scope, review and test limits](documentation-closeout.md)

## Generated command parity

After installation and update, compare each enabled agent’s resolved command, roles, templates and help with the approved source. Record missing and stale content separately from required regeneration. Preserve local overrides, preview changes and compare again after authorized regeneration. Missing contributions, unresolved placeholders or an invalid script path in a generated command block acceptance. For multiple sources verify the full composition. Regenerate affected outputs from that verified composition.

Agent · versioned source · resolved path · expected/actual · local override · action · recheck. Current help with a stale template still fails parity.
