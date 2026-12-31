# Cross-Platform Governance – User guide

<!-- current-package: 0.2.9 -->

[Deutsch](user-guide.md) · [English overview](../README.EN.md) · [Technical reference](../README.md)

**v0.2.9** · [Release](https://github.com/hindermath/spec-kit-preset-cross-platform-governance/releases) · [Version notes v0.2.9](release-0.2.9-validation.md) · [Earlier record v0.2.4](release-0.2.4-validation.md)

[Start](#start) · [Example](#example) · [Terms](#terms) · [Roles](#routing) · [Troubleshooting](#help) · [Sources](#references)

<a id="start"></a>

## First steps

Compare how the same task works on different operating systems.

For first-year apprentices and above in all four IHK IT occupations. No Spec Kit experience is needed. A preset adds templates or rules to your project.

For IT specialists (application development, systems integration, data and process analysis, digital networking), IT systems electronics technicians, IT systems management trainees and digitalisation management trainees.

Open the root of your initialized Spec Kit project, the folder containing `.specify`. Check the path with `Get-Location` in PowerShell 7 or `pwd` in Bash.

Check the installation with these two terminal commands first. If the preset is missing, see [installation](../README.EN.md).

~~~text
specify preset info cross-platform-governance
specify preset resolve script-parity-checklist-template
~~~

Expect `info` to show `cross-platform-governance` at v0.2.9. `resolve` shows which source provides the template. Check that source before use. If it differs, check the project profile first.

<a id="example"></a>

## Worked example

Use a test file called `Mai 01.csv`. Check that the PowerShell and Bash versions both read that exact file. Compare the output and exit code. List only the systems you actually tested.

Name the script, target platforms and existing Bash/PowerShell variants.

Example for your AI assistant chat. Replace sample paths and use only approved data.

~~~text
Use script-parity-checklist-template for check-example.sh and check-example.ps1. Plan docs/cross-platform/check-example.md, a man page and bilingual PowerShell help with native tests.
~~~

**Check the result**

Equivalent behaviour, preview, exit codes and help are documented comparably. Justified native exceptions and untested platforms stay visible.

Discuss open questions. Get the required approval before making changes or delivering work.

<a id="terms"></a>

## Terms and evidence

- **Parity:** Equivalent functional behaviour, not identical source code.
- **Manpage:** Locally readable Unix manual page, usually opened with man.
- **WhatIf / Dry-Run:** Preview of planned changes; inspect the tool's actual side-effect contract.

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

Syntax checking is not native Windows/Linux/macOS evidence. Give rationale and scope for a single-platform exception; do not remove required checks.

If a command is missing, compare the installed version with the package details. Ask your mentor if unsure. Keep the checks enabled.

The goals are clear language at CEFR B2 and the applicable WCAG 2.2 AA criteria. Check keyboard navigation and screen reader output. List any tests you could not perform.

<a id="references"></a>

## Sources and templates

- [`script-parity-checklist-template`](../templates/script-parity-checklist-template.md)
- [`man-page-template`](../templates/man-page-template.md)
- [`powershell-help-template`](../templates/powershell-help-template.md)

These names identify available starters; they are not an instruction to create every file. Reuse existing suitable evidence. JSON field names remain technical identifiers, not translated keys.

- [Manifest and prerequisites](../preset.yml)
- [Stable command-role contract](../model-routing.json)
- [Documentation scope, review and test limits](documentation-closeout.md)

## Packaged startup

Copy examples from the final manual. In each supported environment launch the delivered package under a fresh user profile from an unrelated working directory, including a path with spaces. Record the resolved runtime, loaded components, expected and actual output, recovery and exit. Failure to start is a failure.

Package digest · platform · shell · directory change · command · launch · output · exit code. Removing a required library in a test copy must fail startup even with an unchanged launcher. Repeat with the complete package.
