@echo off
cd /d %~dp0\frontend
echo Starting FROGSS Frontend Server...
echo.
python -m http.server 8080
pause

cd /d %~dp0\frontend
echo Starting FROGSS Frontend Server...
echo.
python -m http.server 8080
pause
