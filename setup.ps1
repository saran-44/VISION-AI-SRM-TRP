$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

$python = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"
if (-not (Test-Path $python)) {
    & py "-3.12" "-m" "venv" ".venv"
    if ($LASTEXITCODE -ne 0) {
        throw "Python 3.12 is required. Install it, then run setup.ps1 again."
    }
}

& $python "-m" "pip" "install" "--upgrade" "pip"
if ($LASTEXITCODE -ne 0) { throw "Could not upgrade pip." }
& $python "-m" "pip" "install" "-e" ".[onnx,dashboard]"
if ($LASTEXITCODE -ne 0) { throw "Could not install VISION AI dependencies." }
& $python "-m" "vision_ai" "models" "download"
if ($LASTEXITCODE -ne 0) { throw "Could not download the local AI models." }
& $python "-m" "vision_ai" "models" "verify"
if ($LASTEXITCODE -ne 0) { throw "Model verification failed." }

Write-Output "Setup complete. Create an admin, then run .\start.ps1:"
Write-Output '  .\.venv\Scripts\python.exe -m vision_ai user add admin --role admin'
