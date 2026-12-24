@echo off
cd /d "%~dp0"
call ".venv\Scripts\activate.bat"
if errorlevel 1 (
    echo Could not activate .venv. Make sure the .venv folder is in this folder.
    pause
    exit /b 1
)
echo Starting EduRisk Analytics frontend...
echo Streamlit will open in your browser. Press Ctrl+C to stop it.
streamlit run app.py
pause
