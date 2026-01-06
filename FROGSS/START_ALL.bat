@echo off
echo ========================================
echo   FROGSS - Starting Servers
echo ========================================
echo.

cd /d %~dp0

echo [1/2] Starting Backend Server in new window...
start "FROGSS Backend" cmd /k "cd /d %~dp0 && uvicorn backend.app:app --reload"

timeout /t 3 /nobreak >nul

echo [2/2] Starting Frontend Server in new window...
start "FROGSS Frontend" cmd /k "cd /d %~dp0\frontend && python -m http.server 8080"

echo.
echo ========================================
echo   Servers Started!
echo ========================================
echo.
echo Backend:  http://localhost:8000
echo Frontend: http://localhost:8080
echo Sales Dashboard: http://localhost:8080/sales-dashboard.html
echo.
echo Two new windows have opened for the servers.
echo Close this window when done.
echo.
timeout /t 5 >nul

echo ========================================
echo   FROGSS - Starting Servers
echo ========================================
echo.

cd /d %~dp0

echo [1/2] Starting Backend Server in new window...
start "FROGSS Backend" cmd /k "cd /d %~dp0 && uvicorn backend.app:app --reload"

timeout /t 3 /nobreak >nul

echo [2/2] Starting Frontend Server in new window...
start "FROGSS Frontend" cmd /k "cd /d %~dp0\frontend && python -m http.server 8080"

echo.
echo ========================================
echo   Servers Started!
echo ========================================
echo.
echo Backend:  http://localhost:8000
echo Frontend: http://localhost:8080
echo Sales Dashboard: http://localhost:8080/sales-dashboard.html
echo.
echo Two new windows have opened for the servers.
echo Close this window when done.
echo.
timeout /t 5 >nul
