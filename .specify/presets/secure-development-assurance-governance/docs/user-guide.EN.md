# Secure Development Assurance Governance – User guide

<!-- current-package: 0.1.13 -->

[Deutsch](user-guide.md) · [English overview](../README.EN.md) · [Technical reference](../README.md)

**v0.1.13** · [Release](https://github.com/hindermath/spec-kit-preset-secure-development-assurance-governance/releases) · [Version notes v0.1.13](release-0.1.13-validation.md) · [Earlier record v0.1.7](release-0.1.7-validation.md)

[Start](#start) · [Example](#example) · [Terms](#terms) · [Roles](#routing) · [Troubleshooting](#help) · [Sources](#references)

<a id="start"></a>

## First steps

Check whether evidence of secure development still matches the project.

For first-year apprentices and above in all four IHK IT occupations. No Spec Kit experience is needed. A preset adds templates or rules to your project.

For IT specialists (application development, systems integration, data and process analysis, digital networking), IT systems electronics technicians, IT systems management trainees and digitalisation management trainees.

Open the root of your initialized Spec Kit project, the folder containing `.specify`. Check the path with `Get-Location` in PowerShell 7 or `pwd` in Bash.

Check the installation with these two terminal commands first. If the preset is missing, see [installation](../README.EN.md).

~~~text
specify preset info secure-development-assurance-governance
specify preset resolve secure-development-evidence-contract
~~~

Expect `info` to show `secure-development-assurance-governance` at v0.1.13. `resolve` shows which source provides the template. Check that source before use. If it differs, check the project profile first.

<a id="example"></a>

## Worked example

The sign-in process changed after review. Compare the reviewed version with the change. Request a new check of the affected part. The rules require `security-governance` 0.6.1 or later.

Name an existing evidence directory; for review also name exactly one gate, context ID and mode.

Example for your AI assistant chat. Replace sample paths and use only approved data.

~~~text
$speckit-secure-development-status docs/security/secure-development/2026-10-23-example — inspect existing evidence only and explain the next action.
~~~

**Check the result**

Baseline, delta, closure and image impact, plus technicalValidation, pilotAuthorization, projectAcceptance and generalRelease stay separate. Status writes no evidence.

Discuss open questions. Get the required approval before making changes or delivering work.

Review `baseline` in the selected context before the first change.
After verifying the bound manifest, the inventory reports missing files,
version drift and binding errors by path. For example, a missing checklist
and a changed project document are reported in the same run with exit code 2.
An invalid manifest stops the check before it reads the referenced files.

The project integration maintains sources and bindings. The validator leaves
both intact. Extra related documents in the manifest need their own binding.
Files outside the inventory remain untouched. Recheck after an authorized
correction. A valid inventory still requires checking the gate outcome.
Evaluate `delta`, `image-impact`, `closure` and human decisions separately.

<a id="terms"></a>

## Terms and evidence

- **Gate:** Named checkpoint: baseline, change, closure or image impact.
- **Evidence matrix:** Map from evidence to checks, not an automatic seal of quality.
- **Checksum binding:** A checksum binds evidence to one exact source state.

A checksum (hash) helps you detect changes to a file. Keep the original evidence. Where used, `Applicable` means relevant, `N/A` needs a reason and `Open` means unresolved. Record who will follow up and what they should do.

<a id="routing"></a>

## Commands and roles

A role describes the type of task. The table shows the assignments in [model-routing.json](../model-routing.json).

| Command | Role |
|---|---|
| `speckit.secure-development-status` | `fast-mechanical` |
| `speckit.secure-development-review` | `frontier-reasoning` |

Installation leaves the model unchanged. Where roles overlap, the autonomous workflow uses the strongest required role. Priority orders templates. Even an access check can use quota and needs separate approval.

<a id="help"></a>

## Troubleshooting

Resolve missing contexts, expired reviews or hash drift. Do not rename evidence or invent approvals merely to pass.

If a command is missing, compare the installed version with the package details. Ask your mentor if unsure. Keep the checks enabled.

The goals are clear language at CEFR B2 and the applicable WCAG 2.2 AA criteria. Check keyboard navigation and screen reader output. List any tests you could not perform.

<a id="references"></a>

## Sources and templates

- [`secure-development-evidence-contract`](../templates/secure-development-evidence-contract.md)

These names identify available starters; they are not an instruction to create every file. Reuse existing suitable evidence. JSON field names remain technical identifiers, not translated keys.

- [Manifest and prerequisites](../preset.yml)
- [Stable command-role contract](../model-routing.json)
- [Documentation scope, review and test limits](documentation-closeout.md)
