# Intake Review Governance

[Deutsch](README.md) · [User guide](docs/user-guide.EN.md) · [Technical reference](README.md#technische-referenz--technical-reference)

Find gaps and conflicts in a request before implementation.

## Before you start

Use a project already set up with Spec Kit `>=0.8.3`. Open the folder containing `.specify`. Check the path with `Get-Location` in PowerShell 7 or `pwd` in Bash.

Run `specify preset list`. If the preset is present, check its version with `specify preset info intake-review-governance`. This guide covers **v0.2.12**. If your project uses a different version, check with your team before updating.

## Installation

If the preset is missing, check the [installation instructions and alternatives](README.md#preset-install), the [requirements](preset.yml), the project rules and the approved archive first. Use the following command once, with permission, in PowerShell 7 or Bash. Priority 65 controls how Spec Kit combines templates.

```text
specify preset add --from https://github.com/hindermath/spec-kit-preset-intake-review-governance/archive/refs/tags/v0.2.12.zip --priority 65
```

[Verify the installed version and template](docs/user-guide.EN.md#start). If the selected source differs from the one you expect, [check the installation](docs/user-guide.EN.md#help) before continuing.

## Example

The instructions say to stop the import on error. The example skips the row. Point to both passages and ask which rule to follow. Leave the request unchanged until this is clear.

[Try the worked example](docs/user-guide.EN.md#example) · [Check commands and roles](docs/user-guide.EN.md#routing)

[Release](https://github.com/hindermath/spec-kit-preset-intake-review-governance/releases) · [Version notes v0.2.12](docs/release-0.2.12-validation.md) · [Earlier record v0.2.6](docs/release-0.2.6-validation.md)
