#Requires -Version 7.0
<#
.SYNOPSIS
    Bindet vier lokale Rollen an eine externe Nachpruefung.
    Binds four local roles to an external postflight.
.DESCRIPTION
    DE: Prueft einen vertrauenswuerdigen Profilstand und den Routing-Katalog.
    Gibt nur JSON aus. Startet weder das Pruefprogramm noch ein Modell.
    EN: Checks trusted local profiles and the routing catalog. Emits JSON
    only. Does not launch the validator or a model.
.PARAMETER ConfigPath
    Lokale Ausgabe von Refresh. Local Refresh output.
.PARAMETER RoutingRoot
    Gepruefter Katalogordner. Reviewed catalog directory.
.PARAMETER Worktree
    Arbeitsverzeichnis des Workers. Worker repository root.
.PARAMETER PostflightPath
    Externe Pruefdatei (.py oder .ps1). External gate file (.py or .ps1).
.PARAMETER PostflightSha256
    Unabhaengig gepruefter SHA-256. Independently reviewed SHA-256.
.EXAMPLE
    ./scripts/resolve-model-routing-runner.ps1 -ConfigPath $profilePath -RoutingRoot $catalog -Worktree $repo -PostflightPath $gate -PostflightSha256 $digest
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$ConfigPath,
    [Parameter(Mandatory)][string]$RoutingRoot,
    [Parameter(Mandatory)][string]$Worktree,
    [Parameter(Mandatory)][string]$PostflightPath,
    [Parameter(Mandatory)][ValidatePattern('^[0-9a-fA-F]{64}$')][string]$PostflightSha256
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Get-HBRunnerPath {
    param([string]$Path)
    # Reject redirected ancestors as well as a redirected leaf.
    $full = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Path)
    $item = Get-Item -LiteralPath $full -Force
    while ($null -ne $item) {
        if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) {
            throw "Verknuepfung / redirected path: $Path"
        }
        $item = if ($item -is [IO.DirectoryInfo]) { $item.Parent } else { $item.Directory }
    }
    return $full
}

$repo = Get-HBRunnerPath $Worktree
$gate = Get-HBRunnerPath $PostflightPath
$config = Get-HBRunnerPath $ConfigPath
$catalog = Get-HBRunnerPath $RoutingRoot
if (-not [IO.Directory]::Exists($repo) -or -not [IO.Directory]::Exists($catalog)) {
    throw 'Verzeichnis fehlt / missing directory'
}
$prefix = $repo.TrimEnd([IO.Path]::DirectorySeparatorChar) + [IO.Path]::DirectorySeparatorChar
foreach ($file in @($gate, $config)) {
    if (-not [IO.File]::Exists($file) -or $file.StartsWith($prefix, [StringComparison]::OrdinalIgnoreCase) -or
        $file -match '[{}\r\n]') { throw 'Externe Datei erforderlich / external file required' }
}
if ((Get-FileHash -LiteralPath $gate -Algorithm SHA256).Hash -ine $PostflightSha256) {
    throw 'Pruefsumme falsch / postflight hash mismatch'
}
switch ([IO.Path]::GetExtension($gate)) {
    '.ps1' { $program = 'pwsh'; $vector = @('-NoProfile','-NonInteractive','-File',$gate) }
    '.py'  { $program = 'python3'; $vector = @($gate) }
    default { throw 'Pruefdatei muss .ps1 oder .py sein / unsupported gate' }
}
$exe = (Get-Command $program -CommandType Application | Select-Object -First 1).Source
if ($exe.StartsWith($prefix, [StringComparison]::OrdinalIgnoreCase)) {
    throw 'Interpreter im Worker / interpreter inside worker'
}
$vector += @('{phaseId}','{attemptId}','{outputFile}','{payloadPath}','{statePath}')

# Match the resolver's LF-normalized material, including its traversal order.
$material = [Text.StringBuilder]::new()
$files = @(Get-ChildItem -LiteralPath $catalog -Filter model-routing.json -Recurse -File | Sort-Object FullName)
$matrix = Join-Path $PSScriptRoot 'config/spec-kit-constitution-governance-presets.json'
$expected = (Get-Content -LiteralPath $matrix -Raw | ConvertFrom-Json).presets.id
$actual = @($files | ForEach-Object { $_.Directory.Name })
if ($files.Count -ne 15 -or (Compare-Object -ReferenceObject $expected -DifferenceObject $actual -CaseSensitive)) { throw 'Katalog fehlt / expected 15 catalogs' }
$allowedRoles = @('frontier-reasoning','long-running-implementation','coding-review','fast-mechanical','script-only')
foreach ($file in $files) {
    $source = Get-HBRunnerPath $file.FullName
    $text = [IO.File]::ReadAllText($source).Replace("`r`n","`n").Replace("`r","`n")
    $entry = $text | ConvertFrom-Json -AsHashtable
    if ($entry.schemaVersion -cne '1.0' -or $entry.presetId -cne $file.Directory.Name -or
        $entry.fallbackPolicy -cne 'fail-closed' -or $entry.commands -isnot [hashtable] -or
        !$entry.commands.Count -or $entry.defaultRole -cnotin $allowedRoles -or
        @($entry.commands.Values | Where-Object { $_ -cnotin $allowedRoles }).Count) {
        throw "Katalog ungueltig / invalid catalog: $source"
    }
    $null = $material.Append($file.Name).Append("`n").Append($text).Append("`n")
}
$hash = [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData([Text.Encoding]::UTF8.GetBytes($material.ToString())))
$options = @{ AsHashtable = $true }
if ($PSVersionTable.PSVersion -ge [version]'7.5') { $options.DateKind = 'String' }
$data = [IO.File]::ReadAllText($config) | ConvertFrom-Json @options
if ($data.schemaVersion -cne '2.0' -or $data.catalogSha256 -ine $hash -or
    $data.profiles -isnot [hashtable] -or $data.profiles.Count -ne 4) {
    throw 'Profil oder Katalog veraltet / refresh the profile against this catalog'
}
foreach ($role in @('frontier-reasoning','long-running-implementation','coding-review','fast-mechanical')) {
    $matchesForRole = @($data.profiles.Values | Where-Object { $_.routingRole -ceq $role })
    if ($matchesForRole.Count -ne 1 -or $matchesForRole[0].ContainsKey('postflight')) {
        throw "Rolle fehlt, doppelt oder bereits gebunden / missing, duplicate or bound role: $role"
    }
    $matchesForRole[0].postflight = [ordered]@{ executable = $exe; arguments = $vector }
}
$data | ConvertTo-Json -Depth 40
