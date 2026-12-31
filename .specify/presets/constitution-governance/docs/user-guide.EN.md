# Constitution Governance – User guide

<!-- current-package: 0.2.2 -->

[Deutsch](user-guide.md) · [English overview](../README.EN.md) · [Technical reference](../README.md)

**v0.2.2** · [Release](https://github.com/hindermath/spec-kit-preset-constitution-governance/releases)

[Start](#start) · [Example](#example) · [Terms](#terms) · [Roles](#routing) · [Troubleshooting](#help) · [Sources](#references)

<a id="start"></a>

## First steps

Create or check the rules that a project must follow.

For first-year apprentices and above in all four IHK IT occupations. No Spec Kit experience is needed. A preset adds templates or rules to your project.

For IT specialists (application development, systems integration, data and process analysis, digital networking), IT systems electronics technicians, IT systems management trainees and digitalisation management trainees.

Open the root of your initialized Spec Kit project, the folder containing `.specify`. Check the path with `Get-Location` in PowerShell 7 or `pwd` in Bash.

Check the installation with these two terminal commands first. If the preset is missing, see [installation](../README.EN.md).

~~~text
specify preset info constitution-governance
specify preset resolve constitution-governance-draft
~~~

Expect `info` to show `constitution-governance` at v0.2.2. `resolve` shows which source provides the template. Check that source before use. If it differs, check the project profile first.

<a id="example"></a>

## Worked example

A new warehouse app must follow the rule “Review every change”. Compare the draft with this rule. If the review is missing, clarify the difference before approval.

Choose the project level and the approved source of the parent rules.

Example for your AI assistant chat. Replace sample paths and use only approved data.

~~~text
Use speckit.constitution-status to explain whether the two constitution files match. List missing inputs. Make no changes.
~~~

**Check the result**

Compare `constitution.md` and `.specify/memory/constitution.md`. If both are missing, draft a proposal with `speckit.constitution-create`. Obtain approval before writing.

Discuss open questions. Get the required approval before making changes or delivering work.

<a id="terms"></a>

## Terms and evidence

- **Constitution** sets binding project rules.
- **Parent source** supplies rules for the next project level.

A checksum (hash) helps you detect changes to a file. Keep the original evidence. Where used, `Applicable` means relevant, `N/A` needs a reason and `Open` means unresolved. Record who will follow up and what they should do.

<a id="routing"></a>

## Commands and roles

A role describes the type of task. The table shows the assignments in [model-routing.json](../model-routing.json).

| Command | Role |
|---|---|
| `speckit.constitution-create` | `frontier-reasoning` |
| `speckit.constitution-review` | `frontier-reasoning` |
| `speckit.constitution-update` | `frontier-reasoning` |
| `speckit.constitution-status` | `script-only` |

`script-only` means a script handles the task without a model. Installation leaves the model unchanged. Where roles overlap, the autonomous workflow uses the strongest required role. Priority orders templates. Even an access check can use quota and needs separate approval.

<a id="help"></a>

## Troubleshooting

If only one file exists or the copies differ, find out why first. A missing `origin` never enables `LocalRegistered` automatically.

If a command is missing, compare the installed version with the package details. Ask your mentor if unsure. Keep the checks enabled.

The goals are clear language at CEFR B2 and the applicable WCAG 2.2 AA criteria. Check keyboard navigation and screen reader output. List any tests you could not perform.

<a id="references"></a>

## Sources and templates

[Package details](../preset.yml) · [Commands and roles](../model-routing.json)

[Registration and approval](../README.md)
