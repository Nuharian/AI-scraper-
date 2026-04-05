@echo off
echo ========================================
echo BrightData Quick Setup
echo ========================================
echo.

echo Step 1: In your BrightData dashboard, click "Copy API Key"
echo Step 2: Paste it here:
echo.

set /p BD_API_KEY="Enter your BrightData API Key: "
set BRIGHTDATA_API_KEY=%BD_API_KEY%

echo.
echo ✓ BrightData API key set!
echo.

echo ========================================
echo Now set your LLM API key:
echo ========================================
echo.
echo Choose your LLM provider:
echo 1. Google Gemini (Free tier - RECOMMENDED)
echo 2. OpenAI GPT
echo.
set /p LLM_CHOICE="Enter choice (1 or 2): "

if "%LLM_CHOICE%"=="1" (
    echo.
    echo Go to: https://aistudio.google.com/apikey
    echo Click "Get API Key" and paste it here:
    echo.
    set /p GEMINI_KEY="Enter your Gemini API Key: "
    set GEMINI_API_KEY=%GEMINI_KEY%
    echo.
    echo ✓ Gemini configured
) else (
    echo.
    echo Go to: https://platform.openai.com/api-keys
    echo Create an API key and paste it here:
    echo.
    set /p OPENAI_KEY="Enter your OpenAI API Key: "
    set OPENAI_API_KEY=%OPENAI_KEY%
    echo.
    echo ✓ OpenAI configured
)

echo.
echo ========================================
echo ✓ Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Edit targets.csv with your contacts
echo 2. Run: python test_setup.py (to verify)
echo 3. Run: python main.py (to start enrichment)
echo.
pause
