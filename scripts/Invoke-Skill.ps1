<#
.SYNOPSIS
PowerShell runner for standalone skill repository seo-product-hunt-hackernews-launch.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/seo-product-hunt-hackernews-launch'
)

$ErrorActionPreference = 'Stop'
$SkillId = '322'
$SkillSlug = 'seo-product-hunt-hackernews-launch'
$RepoUrl = 'https://github.com/vbc-official/seo-product-hunt-hackernews-launch.git'

$RequiredInputs = @(
    @{ Field = 'Product & Technical Stack'; Detail = 'What the product does, how it works under the hood, repo/demo URL, and key engineering trade-offs.' },
    @{ Field = 'Maker Story & Motivation'; Detail = 'What specific problem forced you to build this and what existing tools got wrong.' },
    @{ Field = 'Target Launch Platforms'; Detail = 'Product Hunt only, Show HN only, or staggered multi-platform launch.' },
    @{ Field = 'Offer & Access Model'; Detail = 'Free tier, open-source license, interactive playground, or launch promo code.' }
)
$Checklist = @(
    'Product Hunt launch kit (Title, Tagline, Description, 4-5 Gallery Slide specs, Maker Comment).',
    'Show HN launch kit (Factual Title, Technical First Comment, Demo-path check).',
    'Pre-written honest FAQ responses for common skeptical questions.',
    'Compliance & traffic-readiness checklist.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Crafting Authentic Launch Posts for Product Hunt and Hacker News'
            Category = 'SEO, Content & Copywriting'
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
