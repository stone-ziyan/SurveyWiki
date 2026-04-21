# ============================================================================
# SurveyWiki - One-Click Setup (Windows / PowerShell)
# ============================================================================

[CmdletBinding()]
param(
    [ValidateSet("en", "zh")]
    [string]$Lang = "en"
)

$ErrorActionPreference = "Stop"

function Write-Info($msg) { Write-Host "[INFO]  $msg" -ForegroundColor Blue }
function Write-Ok($msg)   { Write-Host "[OK]    $msg" -ForegroundColor Green }
function Write-Warn2($msg){ Write-Host "[WARN]  $msg" -ForegroundColor Yellow }
function Write-Fail($msg) { Write-Host "[FAIL]  $msg" -ForegroundColor Red }

$ProjectRoot = $PSScriptRoot
$I18nDir = Join-Path $ProjectRoot "i18n\$Lang"
if (-not (Test-Path $I18nDir)) {
    Write-Fail "i18n\$Lang not found - run from the project root"
    exit 1
}

Write-Host ""
Write-Host "============================================"
Write-Host "  SurveyWiki - Setup (Windows)"
Write-Host "============================================"
Write-Host ""

Write-Info "Checking prerequisites..."

$PythonCmd = $null
foreach ($candidate in @("python", "python3", "py")) {
    if (Get-Command $candidate -ErrorAction SilentlyContinue) {
        $PythonCmd = $candidate
        break
    }
}
if (-not $PythonCmd) {
    Write-Fail "Python not found. Install Python 3.9+ first."
    exit 1
}

$pyVersionRaw = & $PythonCmd --version 2>&1
if ($pyVersionRaw -notmatch "(\d+)\.(\d+)") {
    Write-Fail "Could not parse Python version: $pyVersionRaw"
    exit 1
}
if ([int]$Matches[1] -lt 3 -or ([int]$Matches[1] -eq 3 -and [int]$Matches[2] -lt 9)) {
    Write-Fail "Python >= 3.9 required, found $pyVersionRaw"
    exit 1
}
Write-Ok "Python $pyVersionRaw"

& $PythonCmd -m pip --version 2>&1 | Out-Null
if ($LASTEXITCODE -ne 0) {
    Write-Fail "pip not found. Run: $PythonCmd -m ensurepip"
    exit 1
}
Write-Ok "pip available"

if (Get-Command claude -ErrorAction SilentlyContinue) {
    Write-Ok "Claude Code installed"
} else {
    Write-Warn2 "Claude Code not found."
    Write-Host "  Install with: npm install -g @anthropic-ai/claude-code"
}

Push-Location $ProjectRoot
try {
    Write-Host ""
    Write-Info "Setting up Python environment..."

    if ($env:VIRTUAL_ENV -or ($env:CONDA_DEFAULT_ENV -and $env:CONDA_DEFAULT_ENV -ne "base")) {
        $VenvPython = $PythonCmd
        Write-Ok "Using active Python environment"
    } else {
        if (-not (Test-Path ".venv")) {
            & $PythonCmd -m venv .venv
            Write-Ok "Created .venv"
        }
        $VenvPython = Join-Path $ProjectRoot ".venv\Scripts\python.exe"
        Write-Ok "Using .venv\Scripts\python.exe"
    }

    & $VenvPython -m pip install -r requirements.txt -q
    if ($LASTEXITCODE -ne 0) { throw "pip install failed" }
    Write-Ok "Dependencies installed"

    Write-Host ""
    Write-Info "Setting up configuration..."

    if (-not (Test-Path ".env")) {
        Copy-Item ".env.example" ".env"
        Write-Ok "Created .env from template"
    }
    if (-not (Test-Path ".claude")) { New-Item -ItemType Directory -Path ".claude" | Out-Null }
    if (-not (Test-Path ".claude\settings.local.json")) {
        Copy-Item "config\settings.local.json.example" ".claude\settings.local.json"
        Write-Ok "Created .claude\settings.local.json"
    }

    Write-Host ""
    Write-Info "Activating language: $Lang"
    Copy-Item (Join-Path $I18nDir "CLAUDE.md") "CLAUDE.md" -Force

    $coreSkills = @("init", "ingest", "ask", "check", "edit", "setup", "reset")
    foreach ($name in $coreSkills) {
        $src = Join-Path $I18nDir "skills\$name"
        if (-not (Test-Path $src)) { continue }
        $dest = Join-Path ".claude\skills" $name
        if (-not (Test-Path $dest)) { New-Item -ItemType Directory -Path $dest -Force | Out-Null }
        Get-ChildItem -Path $src -File | ForEach-Object {
            Copy-Item $_.FullName (Join-Path $dest $_.Name) -Force
        }
    }

    $sharedSrc = Join-Path $I18nDir "shared-references"
    $sharedDest = ".claude\skills\shared-references"
    if (-not (Test-Path $sharedDest)) { New-Item -ItemType Directory -Path $sharedDest -Force | Out-Null }
    if (Test-Path $sharedSrc) {
        Get-ChildItem -Path $sharedSrc -Filter "*.md" -ErrorAction SilentlyContinue | ForEach-Object {
            Copy-Item $_.FullName (Join-Path $sharedDest $_.Name) -Force
        }
    }
    Set-Content -Path ".claude\.current-lang" -Value $Lang -NoNewline
    Write-Ok "Language files activated ($Lang)"

    Write-Host ""
    Write-Info "Verifying installation..."
    $checks = @(
        @{ name = "init_discovery"; import = "from init_discovery import prepare_inputs" },
        @{ name = "reset_wiki"; import = "from reset_wiki import plan" },
        @{ name = "research_wiki"; import = "from research_wiki import slugify" },
        @{ name = "lint"; import = "from lint import check_missing_fields" }
    )
    $errors = 0
    Push-Location "tools"
    try {
        foreach ($c in $checks) {
            & $VenvPython -c $c.import 2>$null
            if ($LASTEXITCODE -eq 0) {
                Write-Ok ("tools/{0}.py" -f $c.name)
            } else {
                Write-Fail ("tools/{0}.py import error" -f $c.name)
                $errors++
            }
        }
    } finally {
        Pop-Location
    }
} finally {
    Pop-Location
}

Write-Host ""
Write-Host "============================================"
Write-Host "  Setup complete" -ForegroundColor Green
Write-Host "============================================"
Write-Host ""
Write-Host "  Next steps:"
Write-Host "    1. claude"
Write-Host "    2. /init [topic]"
Write-Host "    3. /ingest <source>"
Write-Host "    4. /ask <question>"
Write-Host "    5. /check"
