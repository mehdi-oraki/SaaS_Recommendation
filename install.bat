@echo off
REM Installation script for SaaS Advisor (Windows)

echo ==========================================
echo  SaaS Advisor - Installation Script
echo ==========================================
echo.

REM Check Python version
echo Checking Python version...
python --version || (
    echo ERROR: Python not found. Please install Python 3.9 or higher.
    exit /b 1
)

REM Create virtual environment
echo.
echo Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo.
echo Upgrading pip...
python -m pip install --upgrade pip

REM Install dependencies
echo.
echo Installing dependencies...
pip install -r requirements.txt

REM Download TextBlob corpora
echo.
echo Downloading TextBlob corpora...
python setup_corpora.py

echo.
echo ==========================================
echo  Installation complete!
echo ==========================================
echo.
echo To run the application:
echo   1. Activate the virtual environment: venv\Scripts\activate
echo   2. Run: streamlit run app.py
echo   3. Open: http://localhost:8501
echo.

pause

