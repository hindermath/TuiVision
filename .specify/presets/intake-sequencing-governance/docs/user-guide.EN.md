# Intake Sequencing Governance – User guide

<!-- current-package: 0.4.1 -->

[Deutsch](user-guide.md) · [English overview](../README.EN.md) · [Technical reference](../README.md)

**v0.4.1** · [Release](https://github.com/hindermath/spec-kit-preset-intake-sequencing-governance/releases) · [Version notes v0.4.1](release-0.4.1-validation.md) · [Earlier record v0.2.10](release-0.2.10-validation.md)

[Start](#start) · [Example](#example) · [Terms](#terms) · [Roles](#routing) · [Troubleshooting](#help) · [Sources](#references)

<a id="start"></a>

## First steps

Order requests by the results they need from one another.

For first-year apprentices and above in all four IHK IT occupations. No Spec Kit experience is needed. A preset adds templates or rules to your project.

For IT specialists (application development, systems integration, data and process analysis, digital networking), IT systems electronics technicians, IT systems management trainees and digitalisation management trainees.

Open the root of your initialized Spec Kit project, the folder containing `.specify`. Check the path with `Get-Location` in PowerShell 7 or `pwd` in Bash.

Check the installation with these two terminal commands first. If the preset is missing, see [installation](../README.EN.md).

~~~text
specify preset info intake-sequencing-governance
specify preset resolve intake-series-policy-template
~~~

Expect `info` to show `intake-sequencing-governance` at v0.4.1. `resolve` shows which source provides the template. Check that source before use. If it differs, check the project profile first.

<a id="example"></a>

## Worked example

Request A checks item numbers. Request B imports only checked rows. Explain why A comes first. If the confirmed result of A is missing, wait before starting B.

Name existing intakes A and B and explain why B needs A.

Example for your AI assistant chat. Replace sample paths and use only approved data.

~~~text
$speckit-intake-series-create Propose exactly one series with A before B. Explain the dependency and obtain approval before creation; then report status and next only.
~~~

**Check the result**

Manifest, readable order and receipt explain targets, edges and status. Next reports candidates or blockers but starts no run.

Discuss open questions. Get the required approval before making changes or delivering work.

<a id="terms"></a>

## Terms and evidence

- **DAG:** Directed dependency graph without cycles: a target cannot become its own predecessor.
- **Eligible:** Eligible under series rules, not execution approval.
- **Idle:** Valid empty state without active targets, not a reason to invent placeholders.

A checksum (hash) helps you detect changes to a file. Keep the original evidence. Where used, `Applicable` means relevant, `N/A` needs a reason and `Open` means unresolved. Record who will follow up and what they should do.

<a id="routing"></a>

## Commands and roles

A role describes the type of task. The table shows the assignments in [model-routing.json](../model-routing.json).

| Command | Role |
|---|---|
| `speckit.intake-series-create` | `frontier-reasoning` |
| `speckit.intake-series-read` | `fast-mechanical` |
| `speckit.intake-series-update` | `frontier-reasoning` |
| `speckit.intake-series-delete` | `frontier-reasoning` |
| `speckit.intake-series-status` | `fast-mechanical` |
| `speckit.intake-series-next` | `fast-mechanical` |

Installation leaves the model unchanged. Where roles overlap, the autonomous workflow uses the strongest required role. Priority orders templates. Even an access check can use quota and needs separate approval.

Example with Authoring 0.3.17, Review 0.2.12 and Sequencing 0.4.1. The earlier example with 0.3.10, 0.2.7 and 0.2.11 is historical. A version list provides no field test evidence.

<a id="help"></a>

## Troubleshooting

Resolve RIG017 state/storage mismatches under authorized update authority. Do not confuse binding prerequisites with a preferred delivery order.

If a command is missing, compare the installed version with the package details. Ask your mentor if unsure. Keep the checks enabled.

The goals are clear language at CEFR B2 and the applicable WCAG 2.2 AA criteria. Check keyboard navigation and screen reader output. List any tests you could not perform.

<a id="references"></a>

## Sources and templates

- [`intake-series-policy-template`](../templates/intake-series-policy-template.json)
- [`intake-series-manifest-template`](../templates/intake-series-manifest-template.json)
- [`intake-series-idle-manifest-template`](../templates/intake-series-idle-manifest-template.json)
- [`intake-series-receipt-template`](../templates/intake-series-receipt-template.json)
- [`intake-series-operation-template`](../templates/intake-series-operation-template.json)
- [`intake-series-tombstone-template`](../templates/intake-series-tombstone-template.json)
- [`intake-series-order-template`](../templates/intake-series-order-template.md)
- [`intake-series-checklist-template`](../templates/intake-series-checklist-template.md)
- [`intake-series-runbook-template`](../templates/intake-series-runbook-template.md)
- [`intake-series-field-validation-summary`](../templates/field-validation-summary.md)

These names identify available starters; they are not an instruction to create every file. Reuse existing suitable evidence. JSON field names remain technical identifiers, not translated keys.

- [Manifest and prerequisites](../preset.yml)
- [Stable command-role contract](../model-routing.json)
- [Documentation scope, review and test limits](documentation-closeout.md)

## Verified predecessor outputs

Before every transition and after interruptions revalidate approved order, binding predecessors and outputs. Set requireHandoffs to true in the manifest for verified handoffs. Bind a distinct output per completed target using repository-relative handoffPath and handoffSha256 over raw bytes. Stop on ISG010. Showing the next eligible target never authorizes starting it.

Task · repository · feature · attempt · input revision · tools used · output · digest. Legacy manifests default to false. Supplied pairs are always validated. Seek renewed approval after changes and preserve earlier attempts separately. Archived validation checks handoff structure only.

DE: Für bestehende Serien erst alle abgeschlossenen Ergebnisse prüfen und binden, dann den Pflichtmodus und die geänderte Fassung freigeben. Ein Hashvergleich belegt die Dateigleichheit. Die fachliche Freigabe und die Bindung der Manifestfassung sind getrennt zu prüfen.

EN: For existing series verify and bind every completed output before approving the new revision with required handoffs. Hashes establish file equality. Verify domain approval and the approved manifest revision separately.

```json
{
  "handoffPath": "outputs/import.csv",
  "handoffSha256": "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
}
```

DE: Beispiel für die drei Bytes `abc` ohne Zeilenende. Die beiden Felder stehen am abgeschlossenen Ziel, `requireHandoffs` am Manifest.

EN: Example for the three bytes `abc` without a newline. Both fields belong to the completed target, `requireHandoffs` to the manifest.
