<#
.SYNOPSIS
PowerShell runner for standalone skill repository dat-pandas-polars-data-wrangling.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/dat-pandas-polars-data-wrangling'
)

$ErrorActionPreference = 'Stop'
$SkillId = '203'
$SkillSlug = 'dat-pandas-polars-data-wrangling'
$RepoUrl = 'https://github.com/vbc-official/dat-pandas-polars-data-wrangling.git'

$RequiredInputs = @(
    @{ Field = 'Input Sources'; Detail = 'File paths (CSV, Parquet, JSON) or DataFrame schemas and approximate row counts.' },
    @{ Field = 'Target Engine'; Detail = 'Polars (preferred for speed/memory) or Pandas (if downstream library requires it).' },
    @{ Field = 'Transformation Spec'; Detail = 'Required filters, joins, window functions, pivots, and derived columns.' },
    @{ Field = 'Output Contract'; Detail = 'Expected column names, dtypes, nullability, and output format (Parquet/CSV).' }
)
$Checklist = @(
    'Clean, modular Polars or Pandas script with explicit input schema definitions.',
    'Pre-join uniqueness and post-join row-count assertions.',
    'Vectorized transformation pipeline free of Python row loops.',
    'Typed Parquet or validated CSV output with summary row/null check logs.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'High-Speed Data Cleaning and Transformation with Polars and Pandas'
            Category = 'Data Analytics & Spreadsheets'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
