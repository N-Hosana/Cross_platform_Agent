@echo off
REM Cross-Platform UI Agent - Windows Launcher

echo.
echo ========================================
echo   Cross-Platform UI Agent
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\Scripts\activate.bat" (
    echo Virtual environment not found!
    echo Please run: python install.py
    echo.
    pause
    exit /b 1
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Check if config file exists
if not exist "config.json" (
    echo Configuration file not found!
    echo Please run: python install.py
    echo.
    pause
    exit /b 1
)

REM Run the agent in interactive mode
echo Starting Cross-Platform UI Agent...
echo.
python scripts\run_agent.py --interactive

REM Keep window open if there was an error
if errorlevel 1 (
    echo.
    echo Agent exited with an error.
    pause
)

