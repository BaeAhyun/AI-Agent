$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
$pythonCommand = (Resolve-Path "$Root/.venv/Scripts/python.exe").Path

function Test-PortInUse([int]$Port) {
    return [bool](Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue)
}

if (Test-PortInUse 5173) {
    throw "Frontend port 5173 is already in use. Close the existing Vite server first."
}

$backendPort = 8000
while (Test-PortInUse $backendPort) {
    $backendPort++
}

Write-Host "Checking Ollama..."
& $pythonCommand "$PSScriptRoot/check_ollama.py"
if ($LASTEXITCODE -ne 0) {
    Write-Warning "Ollama is not ready. The app can start, but AI calls will fail."
}

& $pythonCommand "$PSScriptRoot/seed_database.py"

$backend = Start-Process $pythonCommand `
    -ArgumentList "-m", "uvicorn", "app.main:app", "--reload", "--host", "127.0.0.1", "--port", "$backendPort" `
    -WorkingDirectory "$Root/backend" -PassThru -WindowStyle Hidden
$npmCommand = (Get-Command npm.cmd -ErrorAction Stop).Source
$env:VITE_BACKEND_URL = "http://127.0.0.1:$backendPort"
$frontend = Start-Process $npmCommand `
    -ArgumentList "run", "dev" `
    -WorkingDirectory "$Root/frontend" -PassThru -WindowStyle Hidden

Write-Host "Backend: http://127.0.0.1:$backendPort"
Write-Host "Frontend: http://127.0.0.1:5173"
Write-Host "Press Enter to stop both processes."
[void](Read-Host)
Stop-Process -Id $backend.Id, $frontend.Id -ErrorAction SilentlyContinue
