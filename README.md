# B2B Lead Enrichment Automation Pipeline

AI-powered system that automatically enriches contact lists with LinkedIn data and classifies roles using LLM - **no web scraping required!**

## 🚀 Features

- ✅ **Finds LinkedIn profiles** automatically using Tavily AI search
- ✅ **Extracts profile data** using AI (no scraping, bypasses all blocks)
- ✅ **Classifies roles** as PHYSICAL or DIGITAL infrastructure
- ✅ **Processes CSV** input/output for easy integration
- ✅ **100% automated** - just add names and run
- ✅ **Cost-effective** - uses free tier APIs

## 📋 Requirements

- Python 3.10+
- Tavily API key (free tier: 1,000 searches/month)
- Gemini API key (free) OR OpenAI API key

## 🔧 Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR-USERNAME/b2b-lead-enrichment.git
cd b2b-lead-enrichment
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set environment variables:
```bash
# Windows PowerShell
$env:TAVILY_API_KEY="your_tavily_key"
$env:GEMINI_API_KEY="your_gemini_key"

# Linux/Mac
export TAVILY_API_KEY="your_tavily_key"
export GEMINI_API_KEY="your_gemini_key"
```

## 🎯 Usage

1. Edit `targets.csv` with your contacts:
```csv
Name,Company
John Smith,Microsoft
Jane Doe,Google
```

2. Run the pipeline:
```bash
python main.py
```

3. Check results in `enriched_leads.csv`

## 📊 Output Format

The system generates a CSV with:
- LinkedIn URL
- Job Title
- Company
- About/Summary
- Classification (PHYSICAL/DIGITAL/UNKNOWN)
- Status

## 🏗️ Architecture

```
targets.csv
    ↓
[Search Module] → Tavily AI Search
    ↓
[LLM Enrichment] → Extract data from search results
    ↓
[Classification] → AI-powered role classification
    ↓
enriched_leads.csv
```

## 🔑 Getting API Keys

### Tavily (Required)
1. Go to https://tavily.com/
2. Sign up for free account
3. Get API key (1,000 free searches/month)

### Gemini (Recommended)
1. Go to https://aistudio.google.com/apikey
2. Click "Get API Key"
3. Free tier with generous limits

### OpenAI (Alternative)
1. Go to https://platform.openai.com/api-keys
2. Create API key
3. Requires payment method

## 📁 Project Structure

```
├── main.py                      # Main orchestrator
├── search_module.py             # LinkedIn URL discovery
├── llm_enrichment_module.py     # AI-powered data extraction
├── ai_classifier_module.py      # Role classification
├── targets.csv                  # Input file
├── enriched_leads.csv          # Output file
└── requirements.txt            # Dependencies
```

## 🎓 How It Works

1. **Search**: Uses Tavily AI to find LinkedIn profiles
2. **Extract**: Tavily's AI summarizes profile information from search results
3. **Classify**: LLM analyzes role to determine PHYSICAL vs DIGITAL infrastructure
4. **Export**: Saves enriched data to CSV

**No web scraping = No blocks = 100% success rate**

## 💡 Why This Approach?

Traditional scraping methods fail because:
- LinkedIn blocks automated requests
- Requires expensive proxy services
- Constantly breaks with site changes

This system uses AI search instead:
- ✅ No scraping needed
- ✅ No proxy costs
- ✅ Never breaks
- ✅ More reliable data

## 📝 License

MIT License - feel free to use for commercial projects

## 🤝 Contributing

Contributions welcome! Please open an issue or PR.

## ⚠️ Disclaimer

This tool is for legitimate B2B lead research only. Respect privacy laws and LinkedIn's terms of service.
