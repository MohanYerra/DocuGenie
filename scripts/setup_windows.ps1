
param(
  [string]$Python = "python"
)
Write-Host "[DocuGenie] Creating venv and installing requirements..."
$ErrorActionPreference = "Stop"
& $Python -m venv .venv
& .\.venv\Scripts\pip install --upgrade pip
& .\.venv\Scripts\pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
Write-Host "[DocuGenie] Done. Edit .env with your keys."
