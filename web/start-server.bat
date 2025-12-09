@echo off
echo ========================================
echo   Snake Game - Local Server
echo ========================================
echo.
cd /d "%~dp0"
echo Starting server on port 8080...
echo.
echo Open your browser and go to:
echo   http://localhost:8080
echo.
echo Press Ctrl+C to stop the server
echo.
python -m http.server 8080
pause

