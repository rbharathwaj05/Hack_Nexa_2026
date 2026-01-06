@echo off
cd /d %~dp0
echo Starting FROGSS Backend Server...
echo.
uvicorn backend.app:app --reload
pause

cd /d %~dp0
echo Starting FROGSS Backend Server...
echo.
uvicorn backend.app:app --reload
pause
