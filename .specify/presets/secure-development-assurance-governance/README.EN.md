# Secure Development Assurance Governance

[Deutsch](README.md) · [User guide](docs/user-guide.EN.md) · [Technical reference](README.md#technische-referenz--technical-reference)

Check whether evidence of secure development still matches the project.

## Before you start

Use a project already set up with Spec Kit `>=0.8.3`. Open the folder containing `.specify`. Check the path with `Get-Location` in PowerShell 7 or `pwd` in Bash.

Run `specify preset list`. If the preset is present, check its version with `specify preset info secure-development-assurance-governance`. This guide covers **v0.1.13**. If your project uses a different version, check with your team before updating.

Check for `security-governance` 0.6.1 or later first.

## Installation

If the preset is missing, check the [installation instructions and alternatives](README.md#preset-install), the [requirements](preset.yml), the project rules and the approved archive first. Use the following command once, with permission, in PowerShell 7 or Bash. Priority 15 controls how Spec Kit combines templates.

```text
specify preset add --from https://github.com/hindermath/spec-kit-preset-secure-development-assurance-governance/archive/refs/tags/v0.1.13.zip --priority 15
```

[Verify the installed version and template](docs/user-guide.EN.md#start). If the selected source differs from the one you expect, [check the installation](docs/user-guide.EN.md#help) before continuing.

## Example

The sign-in process changed after review. Compare the reviewed version with the change. Request a new check of the affected part. The rules require `security-governance` 0.6.1 or later.

[Try the worked example](docs/user-guide.EN.md#example) · [Check commands and roles](docs/user-guide.EN.md#routing)

[Release](https://github.com/hindermath/spec-kit-preset-secure-development-assurance-governance/releases) · [Version notes v0.1.13](docs/release-0.1.13-validation.md) · [Earlier record v0.1.7](docs/release-0.1.7-validation.md)
