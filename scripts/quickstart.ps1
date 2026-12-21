# Quickstart wrapper for Windows PowerShell 5.1+
# Usage: powershell -ExecutionPolicy Bypass -File scripts/quickstart.ps1 [antigravity|claude-code|cursor|windsurf|chatgpt|claude-web|all]

param(
    [ValidateSet("antigravity", "claude-code", "cursor", "windsurf", "chatgpt", "claude-web", "all")]
    [string]$Ade = "all"
)

$ErrorActionPreference = "Stop"
$env:PYTHONUTF8 = "1"
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$OnboardPy = Join-Path $ScriptDir "onboard.py"

$PythonCmd = $null
$PythonPrefix = @()
if (Get-Command python -ErrorAction SilentlyContinue) {
    $PythonCmd = "python"
} elseif (Get-Command py -ErrorAction SilentlyContinue) {
    $PythonCmd = "py"
    $PythonPrefix = @("-3")
} else {
    Write-Host "[ERROR] Python 3 is required to run AI Onboarding Kit." -ForegroundColor Red
    exit 1
}

Write-Host "==> Initializing AI Onboarding Kit for ADE: $Ade"
& $PythonCmd @PythonPrefix $OnboardPy --init --ade $Ade
if ($LASTEXITCODE -ne 0) {
    exit $LASTEXITCODE
}

Write-Host ""
& $PythonCmd @PythonPrefix $OnboardPy --doctor
Write-Host ""
Write-Host "Setup complete! Open your AI App in this folder and type: 'Bat dau onboard cho toi.'"
