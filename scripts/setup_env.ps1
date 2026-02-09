$ErrorActionPreference = "Stop"

if (-not (Test-Path ".venv")) {
    python -m venv .venv
}

.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt

Write-Host "Environment setup complete."
Write-Host "Use .\\scripts\\run_spelling_app.ps1 or .\\scripts\\run_sentiment_web.ps1"
