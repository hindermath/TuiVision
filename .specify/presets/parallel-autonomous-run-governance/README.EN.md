# Parallel Autonomous Run Governance

[Deutsch](README.md) · [User guide](docs/user-guide.EN.md) · [Technical reference](README.md#technische-referenz--technical-reference)

Coordinate independent tasks and check that their results fit together before combining them.

## Before you start

Use a project already set up with Spec Kit `>=0.8.3`. Open the folder containing `.specify`. Check the path with `Get-Location` in PowerShell 7 or `pwd` in Bash.

Run `specify preset list`. If the preset is present, check its version with `specify preset info parallel-autonomous-run-governance`. This guide covers **v0.5.1**. If your project uses a different version, check with your team before updating.

Each worker project needs Autonomous Run 0.7.1 or later. Check the [prerequisites](docs/getting-started.md).

## Installation

If the preset is missing, check the [installation instructions and alternatives](README.md#preset-install), the [requirements](preset.yml), the project rules and the approved archive first. Use the following command once, with permission, in PowerShell 7 or Bash. Priority 80 controls how Spec Kit combines templates.

```text
specify preset add --from https://github.com/hindermath/spec-kit-preset-parallel-autonomous-run-governance/archive/refs/tags/v0.5.1.zip --priority 80
```

[Verify the installed version and template](docs/user-guide.EN.md#start). If the selected source differs from the one you expect, [check the installation](docs/user-guide.EN.md#help) before continuing.

## Example

Two teams work separately on import and export. Both need to edit the same guide. Assign someone to apply the contributions one at a time. Then check both examples together.

[Try the worked example](docs/user-guide.EN.md#example) · [Check commands and roles](docs/user-guide.EN.md#routing)

[Release](https://github.com/hindermath/spec-kit-preset-parallel-autonomous-run-governance/releases) · [Version notes v0.5.1](docs/release-0.5.1-validation.md) · [Earlier record v0.2.8](docs/release-0.2.8-validation.md)
