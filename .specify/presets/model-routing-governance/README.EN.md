# Model Routing Governance

[Deutsch](README.md) · [User guide](docs/user-guide.EN.md) · [Technical reference](README.md#technische-referenz--technical-reference)

Find out which task a model should handle and whether access has been checked.

## Before you start

Use a project already set up with Spec Kit `>=0.8.3`. Open the folder containing `.specify`. Check the path with `Get-Location` in PowerShell 7 or `pwd` in Bash.

Run `specify preset list`. If the preset is present, check its version with `specify preset info model-routing-governance`. This guide covers **v0.3.2**. If your project uses a different version, check with your team before updating.

## Installation

If the preset is missing, check the [installation instructions and alternatives](README.md#preset-install), the [requirements](preset.yml), the project rules and the approved archive first. Use the following command once, with permission, in PowerShell 7 or Bash. Priority 61 controls how Spec Kit combines templates.

```text
specify preset add --from https://github.com/hindermath/spec-kit-preset-model-routing-governance/archive/refs/tags/v0.3.2.zip --priority 61
```

[Verify the installed version and template](docs/user-guide.EN.md#start). If the selected source differs from the one you expect, [check the installation](docs/user-guide.EN.md#help) before continuing.

## Example

The profile lists a model for review. `NotChecked` means access is still unknown. Record this and agree on a separate access check if needed. Signing in alone does not prove access to this model.

[Try the worked example](docs/user-guide.EN.md#example) · [Check commands and roles](docs/user-guide.EN.md#routing)

[Release](https://github.com/hindermath/spec-kit-preset-model-routing-governance/releases) · [Version notes v0.3.2](docs/release-0.3.2-validation.md) · [Earlier record v0.1.6](docs/release-0.1.6-validation.md)
