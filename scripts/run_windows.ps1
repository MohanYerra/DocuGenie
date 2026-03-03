
Write-Host "[DocuGenie] Starting API and UI..."
Start-Process powershell -ArgumentList "-NoProfile","-Command",". .\.venv\Scripts\Activate.ps1; uvicorn api.main:app --host 0.0.0.0 --port 8000" -WindowStyle Minimized
Start-Process powershell -ArgumentList "-NoProfile","-Command",". .\.venv\Scripts\Activate.ps1; $env:API_URL='http://localhost:8000/chat'; streamlit run ui/app.py" -WindowStyle Normal
