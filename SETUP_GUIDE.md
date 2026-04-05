# Complete Setup Guide

## Step 2: Get Your API Keys

You need 2 API keys to run this system:

### A. Scraping Service API Key (REQUIRED - Choose ONE)

**Option 1: ScraperAPI (EASIEST - No work email required)**
1. Go to https://www.scraperapi.com/
2. Sign up with any email (personal email is fine!)
3. Get 5,000 free API calls
4. Copy your API key from the dashboard
5. ⭐ RECOMMENDED for beginners

**Option 2: Scrapfly (Requires work email)**
1. Go to https://scrapfly.io/
2. Sign up (requires work email)
3. Copy your API key

**Option 3: BrightData**
1. Go to https://brightdata.com/
2. Sign up and get your proxy credentials

### B. LLM API Key (Choose ONE)

**Option 1: Google Gemini (Recommended - Free tier available)**
1. Go to https://aistudio.google.com/apikey
2. Click "Get API Key"
3. Create a new API key
4. Copy the key

**Option 2: OpenAI GPT**
1. Go to https://platform.openai.com/api-keys
2. Sign up and add payment method
3. Create a new API key
4. Copy the key

## Step 3: Set Environment Variables

### On Windows (CMD):
```cmd
REM For ScraperAPI (recommended):
set SCRAPERAPI_KEY=your_scraperapi_key_here
set GEMINI_API_KEY=your_gemini_key_here

REM OR for Scrapfly:
set SCRAPFLY_API_KEY=your_scrapfly_key_here
set GEMINI_API_KEY=your_gemini_key_here
```

### On Windows (PowerShell):
```powershell
# For ScraperAPI (recommended):
$env:SCRAPERAPI_KEY="your_scraperapi_key_here"
$env:GEMINI_API_KEY="your_gemini_key_here"

# OR for Scrapfly:
$env:SCRAPFLY_API_KEY="your_scrapfly_key_here"
$env:GEMINI_API_KEY="your_gemini_key_here"
```

**If using OpenAI instead of Gemini:**
```powershell
$env:OPENAI_API_KEY="your_openai_key_here"
```

## Step 4: Prepare Your Input File

Edit `targets.csv` with your actual contacts:
```csv
Name,Company
John Smith,Microsoft
Sarah Johnson,Google
```

## Step 5: Run the Pipeline

```bash
python main.py
```

## Step 6: Check Results

Open `enriched_leads.csv` to see the enriched data with LinkedIn profiles and AI classifications.

## Troubleshooting

**"No scraping service API key found"**
- Set either SCRAPERAPI_KEY (easiest) or SCRAPFLY_API_KEY
- Make sure you set the environment variable in the same terminal window where you run the script

**"No LLM API key configured"**
- Set either GEMINI_API_KEY or OPENAI_API_KEY

**"URL Not Found"**
- The person might not have a public LinkedIn profile
- Try adjusting the name/company spelling

**"Scraping Failed"**
- Check your Scrapfly credits
- LinkedIn might have rate-limited the IP (wait a few minutes)
