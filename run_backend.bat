@echo off
cd backend
call venv\Scripts\activate.bat
echo Starting backend server...
echo This may take 1-2 minutes on first run (downloading AI model)
echo.
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
pause
