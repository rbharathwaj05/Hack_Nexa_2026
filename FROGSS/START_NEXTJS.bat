@echo off
echo ========================================
echo  Starting FROGSS Next.js Frontend
echo ========================================
echo.

cd /d "%~dp0frontend-nextjs"

if not exist "node_modules" (
    echo Installing dependencies...
    call npm install
    if errorlevel 1 (
        echo ERROR: Failed to install dependencies
        pause
        exit /b 1
    )
)

echo.
echo Starting Next.js development server...
echo Frontend will be available at http://localhost:9002
echo.

call npm run dev

pause

