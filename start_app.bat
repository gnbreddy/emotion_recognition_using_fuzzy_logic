@echo off
echo ========================================
echo Emotion Recognition Web Application
echo ========================================
echo.

REM Check if virtual environment exists
if not exist ".venv\Scripts\activate.bat" (
    echo Error: Virtual environment not found!
    echo Please create a virtual environment first:
    echo   python -m venv .venv
    echo   .venv\Scripts\activate
    echo   pip install -r requirements.txt
    pause
    exit /b 1
)

REM Activate virtual environment
echo Activating virtual environment...
call .venv\Scripts\activate.bat

REM Check if model exists
if not exist "best_model_fast.keras" (
    echo Warning: Model file 'best_model_fast.keras' not found!
    echo Please ensure the model file is in the project directory.
    pause
)

REM Start the application
echo.
echo Starting Flask application...
echo.
python app.py

pause
