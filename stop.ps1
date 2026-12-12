$ErrorActionPreference = "Stop"
$python = (Resolve-Path (Join-Path $PSScriptRoot ".venv\Scripts\python.exe")).Path
$servers = Get-CimInstance Win32_Process | Where-Object {
    $_.ExecutablePath -and
    $_.ExecutablePath.Equals($python, [StringComparison]::OrdinalIgnoreCase) -and
    $_.CommandLine -match '(?:^|\s)-m\s+vision_ai\s+run(?:\s|$)'
}
if (-not $servers) {
    Write-Output "No VISION AI server from this project is running."
    exit 0
}
foreach ($server in $servers) {
    Stop-Process -Id $server.ProcessId
    Write-Output "Stopped VISION AI process $($server.ProcessId)."
}
