# 🚀 START HERE - Super Simple Guide

## What You See on Your Screen Right Now:

You're in the BrightData dashboard looking at the LinkedIn scraper API. Perfect!

## Do These 3 Things:

### 1️⃣ Copy Your API Key (30 seconds)

In the popup on your screen, click the blue button that says:
```
Copy API Key
```

You'll get something like: `263c1315-6b84-4a31-8763-5cf7079c21e`

### 2️⃣ Get Gemini API Key (1 minute)

Open a new tab and go to:
```
https://aistudio.google.com/apikey
```

Click "Get API Key" and copy it.

### 3️⃣ Run This Command (1 minute)

In your terminal, run:
```cmd
setup_brightdata_simple.bat
```

When it asks:
1. **Paste your BrightData API key** (the one you just copied)
2. **Choose option 1** (Gemini)
3. **Paste your Gemini API key**

Done! ✅

---

## Now Test It:

```cmd
python test_setup.py
```

You should see all green checkmarks ✓

---

## Edit Your Contacts:

Open `targets.csv` and replace with your real contacts:
```csv
Name,Company
John Smith,Microsoft
Jane Doe,Google
```

---

## Run the Pipeline:

```cmd
python main.py
```

Watch it work! It will:
- 🔍 Find LinkedIn profiles
- 🌐 Scrape the data
- 🤖 Classify with AI
- 💾 Save to `enriched_leads.csv`

---

## That's It!

The whole setup takes 3 minutes. The code is ready to go!

### Need Help?

If something doesn't work:
1. Run `python test_setup.py` to see what's missing
2. Check `BRIGHTDATA_SETUP.md` for detailed troubleshooting
3. Make sure you copied the API keys correctly (no extra spaces!)

---

## What You Get:

For each contact in `targets.csv`, you'll get:
- ✅ LinkedIn profile URL
- ✅ Current job title
- ✅ Current company
- ✅ About/bio text
- ✅ AI classification (PHYSICAL vs DIGITAL infrastructure)

All saved in `enriched_leads.csv` - ready to use!
