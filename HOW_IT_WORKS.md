# How The System Works

## The Pipeline Flow

```
targets.csv
    ↓
[1. Search Module]
    → Searches DuckDuckGo for "site:linkedin.com/in/ Name Company"
    → Returns LinkedIn URL
    ↓
[2. Scraper Module]
    → Sends URL to ScraperAPI (bypasses LinkedIn anti-bot)
    → Returns raw HTML
    ↓
[3. Parser Module]
    → Extracts: Name, Title, Company, About text
    → Returns structured data
    ↓
[4. AI Classifier Module]
    → Sends title + about to Gemini/GPT
    → Asks: "PHYSICAL or DIGITAL infrastructure?"
    → Returns classification
    ↓
enriched_leads.csv
```

## Example Run

**Input (targets.csv):**
```csv
Name,Company
Satya Nadella,Microsoft
```

**Step 1 - Search:**
- Query: `site:linkedin.com/in/ "Satya Nadella" "Microsoft"`
- Found: `https://linkedin.com/in/satyanadella`

**Step 2 - Scrape:**
- ScraperAPI fetches the page (bypasses bot detection)
- Returns HTML with profile data

**Step 3 - Parse:**
```json
{
  "name": "Satya Nadella",
  "headline": "Chairman and CEO at Microsoft",
  "company": "Microsoft",
  "about": "Satya Nadella is Chairman and CEO of Microsoft..."
}
```

**Step 4 - Classify:**
- AI analyzes: "Chairman and CEO" + about text
- Determines: This is a DIGITAL infrastructure role
- Returns: "DIGITAL"

**Output (enriched_leads.csv):**
```csv
Name,Company,LinkedIn_URL,Scraped_Title,Scraped_Company,Classification,Status
Satya Nadella,Microsoft,https://linkedin.com/in/satyanadella,Chairman and CEO at Microsoft,Microsoft,DIGITAL,Success
```

## Why Each Component?

1. **DuckDuckGo Search**: Free, no API key needed, finds public profiles
2. **ScraperAPI**: Bypasses LinkedIn's anti-bot protection (no Selenium needed!)
3. **BeautifulSoup**: Parses HTML to extract structured data
4. **Gemini/GPT**: Understands context to classify roles accurately

## Rate Limiting

The system includes automatic delays:
- 3 seconds between each profile
- Prevents rate limiting
- Respects API quotas

## Error Handling

If something fails, the system:
- Logs the error
- Marks the status as "Failed" or "URL Not Found"
- Continues with the next contact
- You don't lose progress!
