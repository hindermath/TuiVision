[CmdletBinding()]
param(
    [string]$RepositoryRoot = (Split-Path -Parent $PSScriptRoot)
)

$ErrorActionPreference = 'Stop'
Push-Location $RepositoryRoot
try {
    & node scripts/reconcile-requirements-intakes.mjs
    if ($LASTEXITCODE -ne 0) { throw 'Requirements reconciliation failed.' }
    & node scripts/render-requirements-intake-governance.mjs
    if ($LASTEXITCODE -ne 0) { throw 'Generated intake-governance validation failed.' }

    & node scripts/validate-requirements-intake-alignment.mjs
    if ($LASTEXITCODE -ne 0) { throw 'Requirements alignment validation failed.' }
    $Config = 'requirements/intake-governance-config.json'
    & pwsh -NoProfile -File .specify/presets/intake-authoring-governance/scripts/validate-intake-governance-config.ps1 -Config $Config -Repo $RepositoryRoot
    if ($LASTEXITCODE -ne 0) { throw 'Portable intake config validation failed.' }
    $Current = (Get-Content -Raw -LiteralPath $Config | ConvertFrom-Json).collections.seriesManifest
    if ($Current -ne 'requirements/intakes/series/tui-vision-delivery/manifest.json') {
        $SeriesRoot = Split-Path -Parent $Current
        foreach ($Kind in 'manifest','receipt') {
            & pwsh -NoProfile -File ".specify/presets/intake-sequencing-governance/scripts/validate-intake-series-$Kind.ps1" -File "$SeriesRoot/$Kind.json" -Repo $RepositoryRoot
            if ($LASTEXITCODE -ne 0) { throw "Current series $Kind validation failed." }
        }
        if (Test-Path -LiteralPath "$SeriesRoot/intake-review-result.json") {
            & pwsh -NoProfile -File .specify/presets/intake-review-governance/scripts/validate-intake-review-result.ps1 -Result "$SeriesRoot/intake-review-result.json" -Repo $RepositoryRoot
            if ($LASTEXITCODE -ne 0) { throw 'Current series review validation failed.' }
        }
    }

    Get-ChildItem specs/intake-authoring-receipts/*.json | ForEach-Object {
        $Receipt = Get-Content -Raw -LiteralPath $_.FullName | ConvertFrom-Json -Depth 100
        $TargetPath = Join-Path $RepositoryRoot $Receipt.target.path
        if (Test-Path -LiteralPath $TargetPath -PathType Leaf) {
            & pwsh -NoProfile -File .specify/presets/intake-authoring-governance/scripts/validate-intake-authoring-receipt.ps1 `
                -Receipt $_.FullName -Repo $RepositoryRoot
            if ($LASTEXITCODE -ne 0) { throw "Intake receipt validation failed: $($_.Name)" }
        }
        else {
            Write-Output "historical completed intake receipt PASS: $($_.FullName)"
        }
    }

    & pwsh -NoProfile -File .specify/presets/intake-sequencing-governance/scripts/validate-intake-series-manifest.ps1 `
        -File requirements/intakes/series/tui-vision-delivery/manifest.json -Repo $RepositoryRoot
    if ($LASTEXITCODE -ne 0) { throw 'Series manifest validation failed.' }

    & pwsh -NoProfile -File .specify/presets/intake-sequencing-governance/scripts/validate-intake-series-receipt.ps1 `
        -File requirements/intakes/series/tui-vision-delivery/receipt.json -Repo $RepositoryRoot
    if ($LASTEXITCODE -ne 0) { throw 'Series receipt validation failed.' }

    & pwsh -NoProfile -File .specify/presets/intake-review-governance/scripts/validate-intake-review-result.ps1 `
        -Result requirements/intakes/series/tui-vision-delivery/intake-review-result.json -Repo $RepositoryRoot
    if ($LASTEXITCODE -ne 0) { throw 'Intake review validation failed.' }

    $StandaloneReviewPath = Join-Path $RepositoryRoot 'specs/intake-review-result.json'
    if (Test-Path -LiteralPath $StandaloneReviewPath -PathType Leaf) {
        $StandaloneReview = Get-Content -Raw -LiteralPath $StandaloneReviewPath | ConvertFrom-Json -Depth 100
        $TargetsExist = @($StandaloneReview.targets | Where-Object {
            -not (Test-Path -LiteralPath (Join-Path $RepositoryRoot $_.path) -PathType Leaf)
        }).Count -eq 0
        if ($TargetsExist) {
            & pwsh -NoProfile -File .specify/presets/intake-review-governance/scripts/validate-intake-review-result.ps1 `
                -Result $StandaloneReviewPath -Repo $RepositoryRoot
            if ($LASTEXITCODE -ne 0) { throw 'Standalone intake review validation failed.' }
        }
        else {
            Write-Output "historical completed standalone intake review PASS: $StandaloneReviewPath"
        }
    }
}
finally {
    Pop-Location
}
