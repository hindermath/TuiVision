# Intake Authoring Governance – User guide

<!-- current-package: 0.3.17 -->

[Deutsch](user-guide.md) · [English overview](../README.EN.md) · [Technical reference](../README.md)

**v0.3.17** · [Release](https://github.com/hindermath/spec-kit-preset-intake-authoring-governance/releases) · [Version notes v0.3.17](release-0.3.17-validation.md) · [Earlier record v0.3.9](release-0.3.9-validation.md)

[Start](#start) · [Example](#example) · [Terms](#terms) · [Roles](#routing) · [Troubleshooting](#help) · [Sources](#references)

<a id="start"></a>

## First steps

Turn one source into a work request with a testable goal.

For first-year apprentices and above in all four IHK IT occupations. No Spec Kit experience is needed. A preset adds templates or rules to your project.

For IT specialists (application development, systems integration, data and process analysis, digital networking), IT systems electronics technicians, IT systems management trainees and digitalisation management trainees.

Open the root of your initialized Spec Kit project, the folder containing `.specify`. Check the path with `Get-Location` in PowerShell 7 or `pwd` in Bash.

Check the installation with these two terminal commands first. If the preset is missing, see [installation](../README.EN.md).

~~~text
specify preset info intake-authoring-governance
specify preset resolve intake-governance-config-template
~~~

Expect `info` to show `intake-authoring-governance` at v0.3.17. `resolve` shows which source provides the template. Check that source before use. If it differs, check the project profile first.

<a id="example"></a>

## Worked example

A note requests an order import. Add an example with a missing item number and state the expected result. Ask for approval of the draft. Keep the receipt that links it to the source.

Name one exact source, operation, target and project policy.

Example for your AI assistant chat. Replace sample paths and use only approved data.

~~~text
$speckit-intake-create Propose exactly one intake from planning/order-import-notes.md. Name target and receipt paths; obtain my approval before writing.
~~~

**Check the result**

After separately authorized execution: intake, provenance receipt and matching status output. A finished intake is not permission for a feature run.

Discuss open questions. Get the required approval before making changes or delivering work.

<a id="terms"></a>

## Terms and evidence

- **Intake:** Bounded work request before feature planning.
- **Receipt:** Record of source, target, operation and bindings, not approval for later work.
- **Tombstone:** Record of logical deletion rather than silently removing history.

A checksum (hash) helps you detect changes to a file. Keep the original evidence. Where used, `Applicable` means relevant, `N/A` needs a reason and `Open` means unresolved. Record who will follow up and what they should do.

<a id="routing"></a>

## Commands and roles

A role describes the type of task. The table shows the assignments in [model-routing.json](../model-routing.json).

| Command | Role |
|---|---|
| `speckit.intake-create` | `frontier-reasoning` |
| `speckit.intake-read` | `fast-mechanical` |
| `speckit.intake-update` | `frontier-reasoning` |
| `speckit.intake-delete` | `frontier-reasoning` |
| `speckit.intake-create-status` | `fast-mechanical` |

Installation leaves the model unchanged. Where roles overlap, the autonomous workflow uses the strongest required role. Priority orders templates. Even an access check can use quota and needs separate approval.

Example with Authoring 0.3.17, Review 0.2.12 and Sequencing 0.4.1. The earlier example with 0.3.10, 0.2.7 and 0.2.11 is historical. A version list provides no field test evidence.

<a id="help"></a>

## Troubleshooting

Do not rewrite a receipt just to hide source/hash drift. Relevant PowerShell checks also need Python; a missing suitable Python is not a passing test.

If a command is missing, compare the installed version with the package details. Ask your mentor if unsure. Keep the checks enabled.

The goals are clear language at CEFR B2 and the applicable WCAG 2.2 AA criteria. Check keyboard navigation and screen reader output. List any tests you could not perform.

<a id="references"></a>

## Sources and templates

- [`intake-governance-config-template`](../templates/intake-governance-config-template.json)
- [`intake-governance-migration-journal-template`](../templates/intake-governance-migration-journal-template.json)
- [`intake-authoring-policy-template`](../templates/intake-authoring-policy-template.json)
- [`intake-authoring-receipt-template`](../templates/intake-authoring-receipt-template.json)
- [`intake-authoring-series-template`](../templates/intake-authoring-series-template.json)
- [`intake-authoring-operation-template`](../templates/intake-authoring-operation-template.json)
- [`intake-authoring-tombstone-template`](../templates/intake-authoring-tombstone-template.json)
- [`intake-authoring-intake-template`](../templates/intake-template.md)
- [`intake-authoring-profile-template`](../templates/project-profile-template.md)
- [`intake-authoring-runbook-template`](../templates/intake-authoring-runbook-template.md)
- [`intake-authoring-field-validation-summary`](../templates/field-validation-summary.md)

These names identify available starters; they are not an instruction to create every file. Reuse existing suitable evidence. JSON field names remain technical identifiers, not translated keys.

- [Manifest and prerequisites](../preset.yml)
- [Stable command-role contract](../model-routing.json)
- [Documentation scope, review and test limits](documentation-closeout.md)

## Observable acceptance criteria

For each interface specify runtime, inputs, boundaries, observable outcomes, errors and recovery steps. Name deliverables and testable acceptance criteria with examples. Ask about units, precision and rounding only when relevant. Clarify missing criteria before approval. Preparing multiple intakes does not authorize implementation.

Precondition · action · expected outcome · negative case · recovery · evidence. For an import requiring an identifier, an empty identifier yields a row error. After correction the record is imported exactly once.
