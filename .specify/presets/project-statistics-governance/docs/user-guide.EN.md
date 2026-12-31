# Project Statistics Governance – User guide

<!-- current-package: 0.1.8 -->

[Deutsch](user-guide.md) · [English overview](../README.EN.md) · [Technical reference](../README.md)

**v0.1.8** · [Release](https://github.com/hindermath/spec-kit-preset-project-statistics-governance/releases) · [Version notes v0.1.8](release-0.1.8-validation.md) · [Earlier record v0.1.2](release-0.1.2-validation.md)

[Start](#start) · [Example](#example) · [Terms](#terms) · [Roles](#routing) · [Troubleshooting](#help) · [Sources](#references)

<a id="start"></a>

## First steps

Explain project figures using the files and the Git revision checked.

For first-year apprentices and above in all four IHK IT occupations. No Spec Kit experience is needed. A preset adds templates or rules to your project.

For IT specialists (application development, systems integration, data and process analysis, digital networking), IT systems electronics technicians, IT systems management trainees and digitalisation management trainees.

Open the root of your initialized Spec Kit project, the folder containing `.specify`. Check the path with `Get-Location` in PowerShell 7 or `pwd` in Bash.

Check the installation with these two terminal commands first. If the preset is missing, see [installation](../README.EN.md).

~~~text
specify preset info project-statistics-governance
specify preset resolve project-statistics-contract
~~~

Expect `info` to show `project-statistics-governance` at v0.1.8. `resolve` shows which source provides the template. Check that source before use. If it differs, check the project profile first.

<a id="example"></a>

## Worked example

A generated manual doubles the line count. Check which files were counted. Report generated content separately. Never use these figures to rate learners.

Name repository, configuration and separate report path; preserve existing statistics.

Example for your AI assistant chat. Replace sample paths and use only approved data.

~~~text
$speckit-statistics-status — inspect the existing measurement, source binding and next action. Do not initialize, measure or write a report.
~~~

**Check the result**

Freshness and Git/configuration binding are visible. A measurement is neither a quality judgement nor measured time savings or learning success.

Discuss open questions. Get the required approval before making changes or delivering work.

### Optional run statistics

If needed, maintain a separate list following the
[statistics contract](../templates/project-statistics-contract.md).
Two features start in a series. A campaign worker resumes and completes
the first. The second stops before execution. Count two starts, one
execution and one completion. Only the execution contributes to the mode
totals, here one `parallel`. Keep the second feature at `started` and
`unknown`. Git reporting continues independently.

<a id="terms"></a>

## Terms and evidence

- **Provenance:** Traceable provenance of Git state, configuration and tool version.
- **Snapshot:** Bound measurement snapshot, not an automatically current live measurement.
- **Reference scenario:** Optional estimate, off by default; not measured work time.

A checksum (hash) helps you detect changes to a file. Keep the original evidence. Where used, `Applicable` means relevant, `N/A` needs a reason and `Open` means unresolved. Record who will follow up and what they should do.

<a id="routing"></a>

## Commands and roles

A role describes the type of task. The table shows the assignments in [model-routing.json](../model-routing.json).

| Command | Role |
|---|---|
| `speckit.statistics-init` | `frontier-reasoning` |
| `speckit.statistics-status` | `fast-mechanical` |
| `speckit.statistics-update` | `frontier-reasoning` |

Installation leaves the model unchanged. Where roles overlap, the autonomous workflow uses the strongest required role. Priority orders templates. Even an access check can use quota and needs separate approval.

<a id="help"></a>

## Troubleshooting

Resolve missing checksums or shallow history rather than bypassing them. Internal measurement-format version, package version and the historical v0.1.0 field test have different purposes.

If a command is missing, compare the installed version with the package details. Ask your mentor if unsure. Keep the checks enabled.

The goals are clear language at CEFR B2 and the applicable WCAG 2.2 AA criteria. Check keyboard navigation and screen reader output. List any tests you could not perform.

<a id="references"></a>

## Sources and templates

- [`project-statistics-contract`](../templates/project-statistics-contract.md)

These names identify available starters; they are not an instruction to create every file. Reuse existing suitable evidence. JSON field names remain technical identifiers, not translated keys.

- [Manifest and prerequisites](../preset.yml)
- [Stable command-role contract](../model-routing.json)
- [Documentation scope, review and test limits](documentation-closeout.md)
