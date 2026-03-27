$ErrorActionPreference = "Stop"

Write-Host "== Hackiethon AI RPG setup (Windows) =="

# 1) Ensure Python is available
$pythonCmd = Get-Command python -ErrorAction SilentlyContinue
if (-not $pythonCmd) {
    Write-Host "Python was not found in PATH."
    Write-Host "Install Python 3.10+ from python.org, then re-run this script."
    exit 1
}

# 2) Create venv if it doesn't exist
if (-not (Test-Path ".venv")) {
    Write-Host "Creating virtual environment in .venv..."
    python -m venv .venv
}

# 3) Install requirements
Write-Host "Installing dependencies..."
& .\.venv\Scripts\python -m pip install --upgrade pip
& .\.venv\Scripts\pip install -r requirements.txt

Write-Host ""
Write-Host "Setup complete."
Write-Host "Next steps:"
Write-Host "1) Create a .env.local file and put your GROQ API key inside (GROQ_API_KEY=...)"
Write-Host "2) Run the game:"
Write-Host "   .\.venv\Scripts\python interface.py"
