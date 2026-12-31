# Intake Review Governance – User guide

<!-- current-package: 0.2.12 -->

[Deutsch](user-guide.md) · [English overview](../README.EN.md) · [Technical reference](../README.md)

**v0.2.12** · [Release](https://github.com/hindermath/spec-kit-preset-intake-review-governance/releases) · [Version notes v0.2.12](release-0.2.12-validation.md) · [Earlier record v0.2.6](release-0.2.6-validation.md)

[Start](#start) · [Example](#example) · [Terms](#terms) · [Roles](#routing) · [Troubleshooting](#help) · [Sources](#references)

<a id="start"></a>

## First steps

Find gaps and conflicts in a request before implementation.

For first-year apprentices and above in all four IHK IT occupations. No Spec Kit experience is needed. A preset adds templates or rules to your project.

For IT specialists (application development, systems integration, data and process analysis, digital networking), IT systems electronics technicians, IT systems management trainees and digitalisation management trainees.

Open the root of your initialized Spec Kit project, the folder containing `.specify`. Check the path with `Get-Location` in PowerShell 7 or `pwd` in Bash.

Check the installation with these two terminal commands first. If the preset is missing, see [installation](../README.EN.md).

~~~text
specify preset info intake-review-governance
specify preset resolve intake-review-policy-template
~~~

Expect `info` to show `intake-review-governance` at v0.2.12. `resolve` shows which source provides the template. Check that source before use. If it differs, check the project profile first.

<a id="example"></a>

## Worked example

The instructions say to stop the import on error. The example skips the row. Point to both passages and ask which rule to follow. Leave the request unchanged until this is clear.

Name the single, series or campaign target, policy and result locations outside the intake.

Example for your AI assistant chat. Replace sample paths and use only approved data.

~~~text
$speckit-intake-review Review intakes/order-import-validation.md in Single mode. Preserve the intake, place result/report outside it and identify open findings.
~~~

**Check the result**

Result and report explain findings and freshness. Repair needs separate change authority and full re-review; Ready starts nothing.

Discuss open questions. Get the required approval before making changes or delivering work.

<a id="terms"></a>

## Terms and evidence

- **Read-only Review:** The target intake stays unchanged; review results may be written at agreed separate locations.
- **Freshness:** The result still matches its bound sources.
- **Ready:** Review outcome, not automatic execution or delivery authority.

A checksum (hash) helps you detect changes to a file. Keep the original evidence. Where used, `Applicable` means relevant, `N/A` needs a reason and `Open` means unresolved. Record who will follow up and what they should do.

<a id="routing"></a>

## Commands and roles

A role describes the type of task. The table shows the assignments in [model-routing.json](../model-routing.json).

| Command | Role |
|---|---|
| `speckit.intake-review` | `frontier-reasoning` |
| `speckit.intake-repair` | `frontier-reasoning` |
| `speckit.intake-review-status` | `fast-mechanical` |

Installation leaves the model unchanged. Where roles overlap, the autonomous workflow uses the strongest required role. Priority orders templates. Even an access check can use quota and needs separate approval.

Example with Authoring 0.3.17, Review 0.2.12 and Sequencing 0.4.1. The earlier example with 0.3.10, 0.2.7 and 0.2.11 is historical. A version list provides no field test evidence.

<a id="help"></a>

## Troubleshooting

Resolve drift when a result is stale. Accepted residual risks need a human decision. Do not replace a missing report with an empty starter.

If a command is missing, compare the installed version with the package details. Ask your mentor if unsure. Keep the checks enabled.

The goals are clear language at CEFR B2 and the applicable WCAG 2.2 AA criteria. Check keyboard navigation and screen reader output. List any tests you could not perform.

<a id="references"></a>

## Sources and templates

- [`intake-review-policy-template`](../templates/intake-review-policy-template.json)
- [`intake-review-request-template`](../templates/intake-review-request-template.json)
- [`intake-review-result-template`](../templates/intake-review-result-template.json)
- [`intake-review-report-template`](../templates/intake-review-report-template.md)
- [`intake-review-checklist-template`](../templates/intake-review-checklist-template.md)
- [`intake-review-runbook-template`](../templates/intake-review-runbook-template.md)
- [`intake-review-field-validation-summary`](../templates/field-validation-summary.md)

These names identify available starters; they are not an instruction to create every file. Reuse existing suitable evidence. JSON field names remain technical identifiers, not translated keys.

- [Manifest and prerequisites](../preset.yml)
- [Stable command-role contract](../model-routing.json)
- [Documentation scope, review and test limits](documentation-closeout.md)

## Consistency across interfaces

Compare prerequisites, boundaries, expected outcomes and recovery steps for each affected interface. Cite both sources of a contradiction. Request a domain decision for an unexplained difference or a missing testable acceptance criterion. Never choose the business rule automatically.

Requirement · interface · input · expected result · error · retry · sources · decision. If one path includes the boundary and another excludes it, resolve the difference before approval.
