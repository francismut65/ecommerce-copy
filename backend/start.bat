@echo off
echo ================================
echo Starting LUXE Backend Server...
echo ================================
echo.

REM Check if database exists
if not exist "..\database\store.db" (
    echo Initializing database...
    cd ..\database
    python init_db.py
    cd ..\backend
)

echo Backend ready!
echo Server running at http://localhost:5000
echo API endpoint: http://localhost:5000/api
echo.
echo Press Ctrl+C to stop the server
echo.

python app.py
