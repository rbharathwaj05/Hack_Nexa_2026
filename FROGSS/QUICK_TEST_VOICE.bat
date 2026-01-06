@echo off
echo ========================================
echo   Testing Voice Feature
echo ========================================
echo.

echo Opening voice test page in browser...
start "" "test_voice_feature.html"

echo.
echo Voice test page opened!
echo.
echo The test page will:
echo   1. Check if your browser supports voice
echo   2. Show available voices
echo   3. Let you test female voice
echo   4. Test customer service responses
echo.
echo To test with backend:
echo   1. Make sure backend is running (port 8000)
echo   2. Use "Test with Actual Backend" button
echo.
pause


