# run.ps1 - Starts the FastAPI backend and Flet frontend

$venvPython = ".\.venv\Scripts\python.exe"
$venvUvicorn = ".\.venv\Scripts\uvicorn.exe"

Write-Host "Starting Pizza App..." -ForegroundColor Yellow

# Start the backend in a new window
Start-Process powershell -ArgumentList "-NoExit", "-Command", "& '$venvUvicorn' backend.main:app --reload"

# Give the backend a moment to start before launching the frontend
Start-Sleep -Seconds 2

# Start the frontend in a new window
Start-Process powershell -ArgumentList "-NoExit", "-Command", "& '$venvPython' frontend/app.py"

Write-Host "Backend running at http://127.0.0.1:8000" -ForegroundColor Green
Write-Host "Frontend launched." -ForegroundColor Green