"""
Main Orchestrator - B2B Lead Enrichment Pipeline
Coordinates search, scraping, parsing, and AI classification
"""

import logging
import time
import os
import pandas as pd

# Import custom modules
from search_module import find_linkedin_url
from llm_enrichment_module import enrich_profile_with_llm
from ai_classifier_module import classify_role

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main():
    """
    Main execution pipeline for lead enrichment automation.
    """
    # Check for required API keys
    tavily_key = os.getenv('TAVILY_API_KEY')
    gemini_key = os.getenv('GEMINI_API_KEY')
    openai_key = os.getenv('OPENAI_API_KEY')
    
    if not tavily_key:
        logger.error("TAVILY_API_KEY not set!")
        return
    
    if not (gemini_key or openai_key):
        logger.error("No LLM API key set! Need GEMINI_API_KEY or OPENAI_API_KEY")
        return
    
    logger.info("Using LLM-based enrichment (no scraping required)")
    
    if gemini_key:
        logger.info("Using Gemini for data extraction")
    elif openai_key:
        logger.info("Using OpenAI for data extraction")
    
    # Load input CSV
    try:
        df = pd.read_csv('targets.csv')
        logger.info(f"Loaded {len(df)} targets from targets.csv")
    except FileNotFoundError:
        logger.error("targets.csv not found! Please create it with 'Name' and 'Company' columns")
        return
    
    # Validate required columns
    if 'Name' not in df.columns or 'Company' not in df.columns:
        logger.error("targets.csv must contain 'Name' and 'Company' columns")
        return
    
    # Initialize results list
    results = []
    
    # Process each target
    for idx, row in df.iterrows():
        name = row['Name']
        company = row['Company']
        
        logger.info(f"\n{'='*60}")
        logger.info(f"Processing {idx+1}/{len(df)}: {name} at {company}")
        logger.info(f"{'='*60}")
        
        result = {
            'Name': name,
            'Company': company,
            'LinkedIn_URL': None,
            'Scraped_Title': None,
            'Scraped_Company': None,
            'About_Summary': None,
            'Currently_Employed': None,
            'Employment_Status': None,
            'Classification': 'UNKNOWN',
            'Status': 'Failed'
        }
        
        try:
            # Step 1: Search for LinkedIn URL
            linkedin_url = find_linkedin_url(name, company)
            if not linkedin_url:
                result['Status'] = 'URL Not Found'
                results.append(result)
                continue
            
            result['LinkedIn_URL'] = linkedin_url
            
            # Step 2: Use LLM to enrich profile data (no scraping needed!)
            profile_data = enrich_profile_with_llm(name, company, linkedin_url)
            result['Scraped_Title'] = profile_data.get('headline')
            result['Scraped_Company'] = profile_data.get('company')
            result['About_Summary'] = profile_data.get('about')
            result['Currently_Employed'] = profile_data.get('currently_employed', False)
            result['Employment_Status'] = profile_data.get('employment_status', 'Unknown')
            result['Classification'] = profile_data.get('classification', 'UNKNOWN')
            result['Status'] = 'Success'
            
            logger.info(f"✓ Successfully processed: {name} - {result['Employment_Status']} - Classification: {result['Classification']}")
            
        except Exception as e:
            logger.error(f"Error processing {name}: {str(e)}")
            result['Status'] = f'Error: {str(e)}'
        
        finally:
            results.append(result)
            
            # Rate limiting: sleep between requests
            if idx < len(df) - 1:  # Don't sleep after last item
                sleep_time = 3  # 3 seconds between requests
                logger.info(f"Sleeping {sleep_time}s before next request...")
                time.sleep(sleep_time)
    
    # Save results to CSV
    results_df = pd.DataFrame(results)
    output_file = 'enriched_leads.csv'
    results_df.to_csv(output_file, index=False)
    logger.info(f"\n{'='*60}")
    logger.info(f"Pipeline complete! Results saved to {output_file}")
    logger.info(f"Total processed: {len(results)}")
    logger.info(f"Successful: {len([r for r in results if r['Status'] == 'Success'])}")
    logger.info(f"{'='*60}")


if __name__ == "__main__":
    main()
