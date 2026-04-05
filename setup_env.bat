@echo off
echo ========================================
echo B2B Lead Enrichment - Environment Setup
echo ========================================
echo.

echo Choose your scraping service:
echo 1. ScraperAPI (Easiest - No work email needed)
echo 2. Scrapfly (Requires work email)
echo.
set /p SCRAPER_CHOICE="Enter choice (1 or 2): "

if "%SCRAPER_CHOICE%"=="1" (
    set /p SCRAPER_KEY="Enter your ScraperAPI Key: "
    set SCRAPERAPI_KEY=%SCRAPER_KEY%
    echo ✓ ScraperAPI configured
) else (
    set /p SCRAPER_KEY="Enter your Scrapfly API Key: "
    set SCRAPFLY_API_KEY=%SCRAPER_KEY%
    echo ✓ Scrapfly configured
)

echo.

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
echo Environment variables set for this session!
echo ========================================
echo.
echo Now run: python main.py
echo.
pause
