@echo off
echo ========================================
echo BrightData Setup for Lead Enrichment
echo ========================================
echo.

echo From your BrightData dashboard, copy your proxy credentials:
echo.

set /p BD_USERNAME="Enter BrightData Username (brd-customer-...): "
set /p BD_PASSWORD="Enter BrightData Password: "

REM Construct the full proxy URL
set BRIGHTDATA_PROXY_URL=http://%BD_USERNAME%:%BD_PASSWORD%@brd.superproxy.io:22225

echo.
echo Setting environment variables...
set BRIGHTDATA_PROXY_URL=%BRIGHTDATA_PROXY_URL%

echo.
echo ========================================
echo Now set your LLM API key:
echo ========================================
echo.
echo Choose your LLM provider:
echo 1. Google Gemini (Free tier available)
echo 2. OpenAI GPT
echo.
set /p LLM_CHOICE="Enter choice (1 or 2): "

if "%LLM_CHOICE%"=="1" (
    set /p GEMINI_KEY="Enter your Gemini API Key: "
    set GEMINI_API_KEY=%GEMINI_KEY%
    echo.
    echo ✓ Environment configured with Gemini
) else (
    set /p OPENAI_KEY="Enter your OpenAI API Key: "
    set OPENAI_API_KEY=%OPENAI_KEY%
    echo.
    echo ✓ Environment configured with OpenAI
)

echo.
echo ========================================
echo ✓ BrightData configured successfully!
echo ========================================
echo.
echo Now run: python main.py
echo.
pause
