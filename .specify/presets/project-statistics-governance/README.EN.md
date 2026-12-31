# Project Statistics Governance

[Deutsch](README.md) · [User guide](docs/user-guide.EN.md) · [Technical reference](README.md#technische-referenz--technical-reference)

Explain project figures using the files and the Git revision checked.

## Before you start

Use a project already set up with Spec Kit `>=0.12.8`. Open the folder containing `.specify`. Check the path with `Get-Location` in PowerShell 7 or `pwd` in Bash.

Run `specify preset list`. If the preset is present, check its version with `specify preset info project-statistics-governance`. This guide covers **v0.1.8**. If your project uses a different version, check with your team before updating.

Read the [archive checksum instructions](README.md#verify-archive) before installing.

## Installation

If the preset is missing, check the [installation instructions and alternatives](README.md#preset-install), the [requirements](preset.yml), the project rules and the approved archive first. Use the following command once, with permission, in PowerShell 7 or Bash. Priority 90 controls how Spec Kit combines templates.

```text
specify preset add --from https://github.com/hindermath/spec-kit-preset-project-statistics-governance/archive/refs/tags/v0.1.8.zip --priority 90
```

[Verify the installed version and template](docs/user-guide.EN.md#start). If the selected source differs from the one you expect, [check the installation](docs/user-guide.EN.md#help) before continuing.

## Example

A generated manual doubles the line count. Check which files were counted. Report generated content separately. Never use these figures to rate learners.

[Try the worked example](docs/user-guide.EN.md#example) · [Check commands and roles](docs/user-guide.EN.md#routing)

[Release](https://github.com/hindermath/spec-kit-preset-project-statistics-governance/releases) · [Version notes v0.1.8](docs/release-0.1.8-validation.md) · [Earlier record v0.1.2](docs/release-0.1.2-validation.md)
