# BrightData Setup Guide

## Step 1: Get Your BrightData Proxy Credentials

### In Your BrightData Dashboard:

1. **Navigate to Proxies Section**
   - Click on "Proxies & Scraping Infrastructure" or "Zones"
   
2. **Create or Select a Zone**
   - Click "Add Zone" if you don't have one
   - Choose proxy type:
     - **Residential Proxies** (recommended for LinkedIn)
     - **Datacenter Proxies** (faster but easier to detect)
   
3. **Get Your Credentials**
   You'll see something like this:
   ```
   Host: brd.superproxy.io
   Port: 22225
   Username: brd-customer-hl_abc123xyz-zone-residential
   Password: your_password_here
   ```

4. **Copy These Values**
   - You'll need the username and password for the next step

## Step 2: Set Up Environment Variables

### Option A: Use the Helper Script (Easiest)

Run this command and paste your credentials when prompted:
```cmd
setup_brightdata.bat
```

It will ask for:
1. Your BrightData username (the full `brd-customer-...` string)
2. Your BrightData password
3. Your LLM API key (Gemini or OpenAI)

### Option B: Set Manually

**Windows CMD:**
```cmd
set BRIGHTDATA_PROXY_URL=http://brd-customer-hl_abc123xyz-zone-residential:your_password@brd.superproxy.io:22225
set GEMINI_API_KEY=your_gemini_key_here
```

**Windows PowerShell:**
```powershell
$env:BRIGHTDATA_PROXY_URL="http://brd-customer-hl_abc123xyz-zone-residential:your_password@brd.superproxy.io:22225"
$env:GEMINI_API_KEY="your_gemini_key_here"
```

**Format:**
```
http://[USERNAME]:[PASSWORD]@brd.superproxy.io:22225
```

## Step 3: Get Gemini API Key

1. Go to: https://aistudio.google.com/apikey
2. Click "Get API Key"
3. Copy the key
4. Set it as shown above

## Step 4: Test Your Setup

```cmd
python test_setup.py
```

This will verify:
- ✓ BrightData proxy URL is set correctly
- ✓ LLM API key is configured
- ✓ All packages are installed
- ✓ targets.csv exists

## Step 5: Run the Pipeline

```cmd
python main.py
```

## Troubleshooting

### "Connection failed" or "Proxy error"
- Double-check your username and password
- Make sure there are no extra spaces in the proxy URL
- Verify your BrightData account has active credits

### "Authentication failed"
- Your password might have special characters
- Try resetting your zone password in BrightData dashboard

### "Rate limited"
- BrightData has usage limits based on your plan
- Add longer delays in main.py (increase `sleep_time`)

## BrightData Proxy URL Format Examples

**Correct:**
```
http://brd-customer-hl_abc123-zone-residential:mypass123@brd.superproxy.io:22225
```

**Wrong (missing parts):**
```
brd-customer-hl_abc123-zone-residential  ❌
http://brd.superproxy.io:22225  ❌
```

## Cost Considerations

BrightData charges based on:
- **Bandwidth used** (per GB)
- **Number of requests**

Typical costs:
- Residential proxies: ~$10-15 per GB
- Each LinkedIn profile: ~500KB-1MB
- Estimate: ~$0.01-0.02 per profile

Monitor your usage in the BrightData dashboard!
