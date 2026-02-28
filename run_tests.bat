@echo off
REM Test runner script for Windows

echo ==========================================
echo Country Forecast ML - Test Suite
echo ==========================================
echo.

REM Check if pytest is installed
python -c "import pytest" 2>nul
if errorlevel 1 (
    echo Error: pytest is not installed
    echo Please run: pip install -r requirements.txt
    exit /b 1
)

echo Running unit tests with coverage...
echo.

REM Run pytest with coverage
python -m pytest tests/ ^
    -v ^
    --cov=src ^
    --cov-report=html ^
    --cov-report=term ^
    --cov-report=xml ^
    --cov-fail-under=80

set TEST_RESULT=%ERRORLEVEL%

echo.
echo ==========================================

if %TEST_RESULT% equ 0 (
    echo All tests passed!
    echo Coverage report generated in htmlcov/index.html
) else (
    echo Some tests failed
    exit /b 1
)

echo ==========================================

exit /b %TEST_RESULT%
