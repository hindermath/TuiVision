# Constitution Governance

[Deutsch](README.md) · [User guide](docs/user-guide.EN.md) · [Technical reference](README.md#technische-referenz--technical-reference)

Create or check the rules that a project must follow.

## Before you start

Use a project already set up with Spec Kit `>=0.8.3`. Open the folder containing `.specify`. Check the path with `Get-Location` in PowerShell 7 or `pwd` in Bash.

Run `specify preset list`. If the preset is present, check its version with `specify preset info constitution-governance`. This guide covers **v0.2.2**. If your project uses a different version, check with your team before updating.

Confirm the project level, registration and parent rules before writing.

## Installation

If the preset is missing, check the [installation instructions and alternatives](README.md#preset-install), the [requirements](preset.yml), the project rules and the approved archive first. Use the following command once, with permission, in PowerShell 7 or Bash. Priority 5 controls how Spec Kit combines templates.

```text
specify preset add --from https://github.com/hindermath/spec-kit-preset-constitution-governance/archive/refs/tags/v0.2.2.zip --priority 5
```

[Verify the installed version and template](docs/user-guide.EN.md#start). If the selected source differs from the one you expect, [check the installation](docs/user-guide.EN.md#help) before continuing.

## Example

A new warehouse app must follow the rule “Review every change”. Compare the draft with this rule. If the review is missing, clarify the difference before approval.

[Try the worked example](docs/user-guide.EN.md#example) · [Check commands and roles](docs/user-guide.EN.md#routing)

[Release](https://github.com/hindermath/spec-kit-preset-constitution-governance/releases)
