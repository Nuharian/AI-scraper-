"""
Run enrichment with direct LinkedIn URL (bypasses search)
"""
import os
import pandas as pd
from scraper_module import scrape_public_profile
from parser_module import extract_profile_data
from ai_classifier_module import classify_role

# Set environment variables
os.environ['BRIGHTDATA_API_KEY'] = '263c1315-6b84-4a31-8763-5cf7f079c21e'
os.environ['GEMINI_API_KEY'] = 'AIzaSyD25cyRKRb87yB_EfhjM42LSTVGXxu4yg8'

# Your LinkedIn URL - REPLACE THIS with your actual URL
linkedin_url = "https://www.linkedin.com/in/YOUR-PROFILE-URL-HERE"

print("="*60)
print("B2B Lead Enrichment - Direct URL Mode")
print("="*60)
print(f"\nProcessing: {linkedin_url}\n")

# Step 1: Scrape
print("Step 1: Scraping profile...")
html = scrape_public_profile(linkedin_url)

if html:
    print(f"✓ Successfully scraped {len(html)} bytes\n")
    
    # Step 2: Parse
    print("Step 2: Parsing profile data...")
    profile_data = extract_profile_data(html)
    print(f"✓ Name: {profile_data.get('name')}")
    print(f"✓ Headline: {profile_data.get('headline')}")
    print(f"✓ Company: {profile_data.get('company')}")
    print(f"✓ About: {profile_data.get('about', '')[:150]}...\n")
    
    # Step 3: Classify
    print("Step 3: AI Classification...")
    classification = classify_role(
        profile_data.get('headline', ''),
        profile_data.get('about', '')
    )
    print(f"✓ Classification: {classification}\n")
    
    # Save to CSV
    result = {
        'Name': profile_data.get('name'),
        'Company': profile_data.get('company'),
        'LinkedIn_URL': linkedin_url,
        'Scraped_Title': profile_data.get('headline'),
        'Scraped_Company': profile_data.get('company'),
        'About_Summary': profile_data.get('about'),
        'Classification': classification,
        'Status': 'Success'
    }
    
    df = pd.DataFrame([result])
    df.to_csv('enriched_leads.csv', index=False)
    
    print("="*60)
    print("✓ COMPLETE! Results saved to enriched_leads.csv")
    print("="*60)
else:
    print("✗ Scraping failed")
