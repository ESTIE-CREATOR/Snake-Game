@echo off
echo Starting Snake Game Local Server...
echo.
echo Game will open at: http://localhost:8000
echo.
echo Press Ctrl+C to stop the server
echo.
python -m http.server 8000
pause

