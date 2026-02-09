$ErrorActionPreference = "Stop"

if (-not (Test-Path ".venv")) {
    Write-Error "Missing .venv. Run .\\scripts\\setup_env.ps1 first."
}

.\.venv\Scripts\Activate.ps1
python text_classification/src/train.py
python text_classification/src/tune.py
