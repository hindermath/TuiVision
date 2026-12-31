# Intake Authoring Governance

[Deutsch](README.md) · [User guide](docs/user-guide.EN.md) · [Technical reference](README.md#technische-referenz--technical-reference)

Turn one source into a work request with a testable goal.

## Before you start

Use a project already set up with Spec Kit `>=0.8.3`. Open the folder containing `.specify`. Check the path with `Get-Location` in PowerShell 7 or `pwd` in Bash.

Run `specify preset list`. If the preset is present, check its version with `specify preset info intake-authoring-governance`. This guide covers **v0.3.17**. If your project uses a different version, check with your team before updating.

## Installation

If the preset is missing, check the [installation instructions and alternatives](README.md#preset-install), the [requirements](preset.yml), the project rules and the approved archive first. Use the following command once, with permission, in PowerShell 7 or Bash. Priority 64 controls how Spec Kit combines templates.

```text
specify preset add --from https://github.com/hindermath/spec-kit-preset-intake-authoring-governance/archive/refs/tags/v0.3.17.zip --priority 64
```

[Verify the installed version and template](docs/user-guide.EN.md#start). If the selected source differs from the one you expect, [check the installation](docs/user-guide.EN.md#help) before continuing.

## Example

A note requests an order import. Add an example with a missing item number and state the expected result. Ask for approval of the draft. Keep the receipt that links it to the source.

[Try the worked example](docs/user-guide.EN.md#example) · [Check commands and roles](docs/user-guide.EN.md#routing)

[Release](https://github.com/hindermath/spec-kit-preset-intake-authoring-governance/releases) · [Version notes v0.3.17](docs/release-0.3.17-validation.md) · [Earlier record v0.3.9](docs/release-0.3.9-validation.md)
