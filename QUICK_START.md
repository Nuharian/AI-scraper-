# Quick Start Guide (No Work Email Needed!)

## The Easy Way - Using ScraperAPI

### Step 1: Get ScraperAPI Key (2 minutes)
1. Go to: https://www.scraperapi.com/
2. Click "Start Free Trial"
3. Sign up with ANY email (Gmail, Yahoo, etc. - personal email is fine!)
4. Verify your email
5. Go to dashboard and copy your API key
6. You get 5,000 FREE API calls!

### Step 2: Get Gemini API Key (1 minute)
1. Go to: https://aistudio.google.com/apikey
2. Click "Get API Key"
3. Copy the key

### Step 3: Set Your Keys
Run this command and paste your keys when prompted:
```cmd
setup_env.bat
```

Choose option 1 (ScraperAPI) when asked.

### Step 4: Edit Your Contacts
Open `targets.csv` and add your contacts:
```csv
Name,Company
John Smith,Microsoft
Jane Doe,Google
```

### Step 5: Run It!
```cmd
python main.py
```

### Step 6: Get Results
Open `enriched_leads.csv` to see the enriched data!

---

## What You Get

For each contact, the system will find:
- ✅ LinkedIn profile URL
- ✅ Current job title
- ✅ Current company
- ✅ About/summary text
- ✅ AI classification (PHYSICAL vs DIGITAL infrastructure role)

## Cost Breakdown

- **ScraperAPI**: 5,000 free requests (enough for ~1,000 profiles)
- **Gemini API**: Free tier with generous limits
- **Total cost to start**: $0

## Need Help?

Run this to test your setup:
```cmd
python test_setup.py
```

It will tell you exactly what's missing!
