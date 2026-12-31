#Requires -Version 7.0
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string] $CampaignId,
    [Parameter(Mandatory)][string] $WorkerId,
    [Parameter(Mandatory)][string] $RunId,
    [Parameter(Mandatory)][string] $AttemptId,
    [string] $ReportedAttemptId = '',
    [switch] $WriteAutonomousState,
    [switch] $WriteShared,
    [string] $SeriesInput,
    [Parameter(Mandatory)][string] $Worktree,
    [Parameter(Mandatory)][string] $ResultFile,
    [ValidateSet('Completed', 'ReadyForMerge', 'Failed')]
    [string] $Mode = 'Completed',
    [string] $HandoffsJson = '[]',
    [string] $HandoffSymlinkOutside = '',
    [int] $OutputBytes = 0,
    [int] $DelayMilliseconds = 100
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$base = (& git -C $Worktree rev-parse HEAD).Trim()
Start-Sleep -Milliseconds $DelayMilliseconds
if ($Mode -eq 'Failed') {
    Write-Error "Intentional fixture failure for $WorkerId"
}

if ($SeriesInput) {
    $WriteAutonomousState = $true
    $number = [int]([IO.File]::ReadAllText($SeriesInput).Trim())
    $previous = if ($number -eq 1) { 'seed' } else {
        [IO.File]::ReadAllText((Join-Path $Worktree "volume-$($number - 1).txt"))
    }
    $artifact = Join-Path $Worktree "volume-$number.txt"
    [IO.File]::WriteAllText($artifact, "$previous/$number")
    [IO.File]::WriteAllText((Join-Path $Worktree "extra-$number.txt"),$RunId)
    if (Test-Path -LiteralPath (Join-Path $Worktree "fail-$number")) { exit 19 }
} else {
    $artifact = Join-Path $Worktree "result-$WorkerId.txt"
    "# Result $WorkerId`n`nCampaign: $CampaignId`n" |
        Set-Content -LiteralPath $artifact -Encoding utf8NoBOM
    & git -C $Worktree add -- "result-$WorkerId.txt"
    if ($LASTEXITCODE -ne 0) {
        throw 'git add failed'
    }
    & git -C $Worktree commit -m "test: complete $WorkerId" | Out-Null
    if ($LASTEXITCODE -ne 0) {
        throw 'git commit failed'
    }
}
$head = (& git -C $Worktree rev-parse HEAD).Trim()
$handoffResults = @()
$handoffDeclarations = @($HandoffsJson | ConvertFrom-Json)
foreach ($handoff in $handoffDeclarations) {
    $handoffPath = Join-Path $Worktree ([string] $handoff.path)
    [void](New-Item -ItemType Directory -Path (Split-Path -Parent $handoffPath) -Force)
    [ordered]@{
        producer = $WorkerId
        consumer = [string] $handoff.consumerWorkerId
        campaignId = $CampaignId
    } | ConvertTo-Json | Set-Content -LiteralPath $handoffPath -Encoding utf8NoBOM
    if ($HandoffSymlinkOutside) {
        Remove-Item -LiteralPath $handoffPath -Force
        [void](New-Item -ItemType SymbolicLink -Path $handoffPath -Target $HandoffSymlinkOutside)
    }
    & git -C $Worktree add -- ([string] $handoff.path)
    if ($LASTEXITCODE -ne 0) {
        throw "git add failed for handoff '$($handoff.path)'"
    }
    & git -C $Worktree commit -m "test: handoff $WorkerId to $($handoff.consumerWorkerId)" | Out-Null
    if ($LASTEXITCODE -ne 0) {
        throw "git commit failed for handoff '$($handoff.path)'"
    }
    $head = (& git -C $Worktree rev-parse HEAD).Trim()
    $handoffResults += [ordered]@{
        consumerWorkerId = [string] $handoff.consumerWorkerId
        path = [string] $handoff.path
        sha256 = (Get-FileHash -LiteralPath $handoffPath -Algorithm SHA256).Hash.ToLowerInvariant()
    }
}

$parent = Split-Path -Parent $ResultFile
[void](New-Item -ItemType Directory -Path $parent -Force)
$stateRelative = 'N/A'
$stateHash = 'N/A'
if ($WriteAutonomousState) {
    $stateRelative = if ($SeriesInput) { "specs/$RunId/autonomous-run-state.json" } else { 'specs/fixture/autonomous-run-state.json' }
    $statePath = Join-Path $Worktree $stateRelative
    [void](New-Item -ItemType Directory -Path (Split-Path -Parent $statePath) -Force)
    $branch = (& git -C $Worktree branch --show-current).Trim()
    $record = @'
{
  "schemaVersion": "1.2",
  "feature": "fixture",
  "entries": [
    {
      "changeId": "CHG001",
      "scope": "README",
      "decision": "NoUpdateRequired",
      "rationale": "The command and public behavior are unchanged.",
      "documents": [],
      "owner": "Maintainer",
      "audiences": [
        "Maintainers"
      ],
      "readerPaths": [
        "MaintainerAgent"
      ],
      "canonicalSource": "README.md",
      "navigationImpact": "No entry point changes.",
      "documentClass": "ActiveSemantic",
      "languageStrategy": "German first and English second in one file.",
      "languagePartners": [],
      "platformAndExampleProof": "No command or platform behavior changed.",
      "distributionClass": "sourceOnly",
      "homeSyncRequired": false,
      "evidence": "README.md",
      "risk": "N/A",
      "criticality": "Normal",
      "reevaluationTrigger": "A public command or reader path changes.",
      "planningReview": "Check README from setup",
      "finalReview": "Reviewed final diff, no user-facing change",
      "affectedDocuments": [],
      "reviewedDocuments": [
        "README.md"
      ],
      "validationResults": [
        "PASS manual README comparison"
      ],
      "exampleVerification": "No changed examples",
      "languageParity": "Shared bilingual file"
    }
  ],
  "changedPaths": [
    "src.txt"
  ],
  "changeSetSha256": "replace"
}
'@ | ConvertFrom-Json -AsHashtable
    $record.feature = Split-Path -Leaf (Split-Path -Parent $stateRelative)
    if ($WriteShared) {
        [IO.File]::WriteAllText((Join-Path $Worktree 'shared.md'),"Worker $WorkerId")
        $record.entries[0].decision = 'UpdateRequired'
        $record.entries[0].affectedDocuments = @('shared.md')
        $record.entries[0].documents = @('shared.md')
        $record.entries[0].reviewedDocuments += 'shared.md'
    }
    # This fixture only adds files. Earlier series steps remain in the cumulative diff.
    $names = @(& git -C $Worktree diff --name-only $base)
    $names += @(& git -C $Worktree ls-files --others --exclude-standard)
    [array]::Sort($names,[StringComparer]::Ordinal)
    $rows = @(foreach ($name in $names) {
        ,@($name,$null,(Get-FileHash -LiteralPath (Join-Path $Worktree $name)).Hash.ToLowerInvariant())
    })
    $wire = ConvertTo-Json -InputObject $rows -Compress
    $record.changedPaths = $names
    $record.changeSetSha256 = [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData(
        [Text.Encoding]::UTF8.GetBytes($wire))).ToLowerInvariant()
    $recordPath = Join-Path (Split-Path -Parent $statePath) 'documentation-impact.json'
    $record | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath $recordPath -Encoding utf8NoBOM
    $impactHash = (Get-FileHash -LiteralPath $recordPath).Hash.ToLowerInvariant()
    [ordered]@{
        documentationImpact = @{baseCommit=$base; status='Verified'; sha256=$impactHash}
        schemaVersion = '1.2'; runId = $RunId; featurePath = ($stateRelative -replace '/autonomous-run-state.json$', ''); branch = $branch
        deliveryMode = 'LocalImplementation'; authorityRevalidationRequired = $false
        stage = 'Validate'; status = 'Completed'; checkpointCommit = 'N/A'; acceptedArtifacts = @()
        tasks = [ordered]@{ path = 'N/A'; sha256 = 'N/A'; completed = 0; total = 0 }
        routing = [ordered]@{ policy = 'balanced-v1'; fallbackPolicy = 'fail-closed'; phases = @() }
        lastPassingGate = 'N/A'; nextExactAction = 'N/A'
        lastOperation = [ordered]@{ kind = 'N/A'; state = 'N/A'; summary = 'Fixture completed.' }
        stop = [ordered]@{ reason = 'N/A'; requestedAt = 'N/A'; safeBoundary = 'N/A' }
        closeout = [ordered]@{ mergeOrPublication = 'N/A'; defaultBranchSync = 'N/A'; postMergeActions = 'N/A'; finalValidation = 'Completed' }
        updatedAt = [DateTime]::UtcNow.ToString('yyyy-MM-ddTHH:mm:ssZ')
    } | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath $statePath -Encoding utf8NoBOM
    $stateHash = (Get-FileHash -LiteralPath $statePath -Algorithm SHA256).Hash.ToLowerInvariant()
}
[ordered]@{
    schemaVersion = '1.2'
    documentationImpactSha256 = if ($WriteAutonomousState) { $impactHash } else { 'N/A' }
    campaignId = $CampaignId
    workerId = $WorkerId
    runId = $RunId
    attemptId = if ($ReportedAttemptId) { $ReportedAttemptId } else { $AttemptId }
    status = $Mode
    headSha = $head
    autonomousStatePath = $stateRelative
    autonomousStateSha256 = $stateHash
    evidencePath = [IO.Path]::GetFileName($artifact)
    prUrl = if ($Mode -eq 'ReadyForMerge') { "https://example.invalid/pr/$WorkerId" } else { $null }
    handoffs = @($handoffResults)
    summary = 'Deterministic fixture completed.'
} | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath $ResultFile -Encoding utf8NoBOM
if ($OutputBytes -gt 0) {
    [Console]::Out.Write('X' * $OutputBytes)
}
