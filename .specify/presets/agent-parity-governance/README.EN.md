# Agent Parity Governance

[Deutsch](README.md) · [User guide](docs/user-guide.EN.md) · [Technical reference](README.md#technische-referenz--technical-reference)

Check that all active AI assistants receive the same shared rules.

## Before you start

Use a project already set up with Spec Kit `>=0.8.0`. Open the folder containing `.specify`. Check the path with `Get-Location` in PowerShell 7 or `pwd` in Bash.

Run `specify preset list`. If the preset is present, check its version with `specify preset info agent-parity-governance`. This guide covers **v0.6.1**. If your project uses a different version, check with your team before updating.

## Installation

If the preset is missing, check the [installation instructions and alternatives](README.md#preset-install), the [requirements](preset.yml), the project rules and the approved archive first. Use the following command once, with permission, in PowerShell 7 or Bash. Priority 60 controls how Spec Kit combines templates.

```text
specify preset add --from https://github.com/hindermath/spec-kit-preset-agent-parity-governance/archive/refs/tags/v0.6.1.zip --priority 60
```

[Verify the installed version and template](docs/user-guide.EN.md#start). If the selected source differs from the one you expect, [check the installation](docs/user-guide.EN.md#help) before continuing.

## Example

Logs must omit customer names. Find this rule in the template and in the generated commands. If one assistant lacks it, check the source and compare again after correction.

[Try the worked example](docs/user-guide.EN.md#example) · [Check commands and roles](docs/user-guide.EN.md#routing)

[Release](https://github.com/hindermath/spec-kit-preset-agent-parity-governance/releases) · [Version notes v0.6.1](docs/release-0.6.1-validation.md) · [Earlier record v0.4.4](docs/release-0.4.4-validation.md)
