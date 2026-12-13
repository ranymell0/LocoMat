# Um comando para subir o LocoMat (Windows).
Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

if (Get-Command docker -ErrorAction SilentlyContinue) {
    docker compose up --build
    exit $LASTEXITCODE
}

if (-not (Test-Path .venv\Scripts\Activate.ps1)) {
    python -m venv .venv
}
& .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
flask --app locomat run
