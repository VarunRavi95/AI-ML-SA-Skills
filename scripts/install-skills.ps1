param(
    [ValidateSet('User','Project')][string]$Scope = 'User',
    [string]$ProjectPath = (Get-Location).Path,
    [ValidateSet('P0','P1','P2','All')][string]$Priority = 'All',
    [switch]$Replace
)
$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $PSScriptRoot
$Source = Join-Path $Root '.agents/skills'
if ($Scope -eq 'User') { $Destination = Join-Path $HOME '.agents/skills' }
else { $Destination = Join-Path (Resolve-Path $ProjectPath).Path '.agents/skills' }
$Index = Get-Content (Join-Path $Root 'skill-index.json') -Raw | ConvertFrom-Json
New-Item -ItemType Directory -Path $Destination -Force | Out-Null
foreach ($Skill in $Index) {
    if ($Priority -ne 'All' -and $Skill.priority -ne $Priority) { continue }
    $From = Join-Path $Source $Skill.name
    $To = Join-Path $Destination $Skill.name
    if ((Test-Path $To) -and ((Resolve-Path $To).Path -eq (Resolve-Path $From).Path)) { Write-Host "Already in place: $($Skill.name)"; continue }
    if (Test-Path $To) {
        if (-not $Replace) { Write-Host "Skipped existing: $($Skill.name)"; continue }
        $BackupRoot = Join-Path (Split-Path -Parent $Destination) ("skill-backups-" + (Get-Date -Format 'yyyyMMdd-HHmmssfff'))
        New-Item -ItemType Directory -Path $BackupRoot -Force | Out-Null
        $Backup = Join-Path $BackupRoot $Skill.name
        Move-Item -LiteralPath $To -Destination $Backup
        Write-Host "Backed up: $Backup"
    }
    Copy-Item -LiteralPath $From -Destination $To -Recurse
    Write-Host "Installed: $($Skill.name)"
}
Write-Host "Skills directory: $Destination. Start a new Codex session."
