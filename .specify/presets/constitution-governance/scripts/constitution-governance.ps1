<#
.SYNOPSIS
Erstellt und prueft Verfassungen / Creates and checks constitutions.
.DESCRIPTION
Leitet Argumente unveraendert an den gemeinsamen Python-Validator weiter.
Passes arguments unchanged to the shared Python validator.
#>
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$PythonCommand = if ($IsWindows) { 'python' } else { 'python3' }
& $PythonCommand (Join-Path $PSScriptRoot 'constitution_governance.py') @args
exit $LASTEXITCODE
