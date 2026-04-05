"""
Search Module - The Discovery Engine  
Finds LinkedIn profile URLs using Tavily Search API (AI-powered search)
"""

import logging
import re
import os
from typing import Optional
from tavily import TavilyClient

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def find_linkedin_url(name: str, company: str = None) -> Optional[str]:
    """
    Search for a LinkedIn profile URL using Tavily Search API.
    
    Args:
        name: Full name of the target person
        company: Company name where they work (optional)
        
    Returns:
        First valid LinkedIn profile URL found, or None if not found
    """
    
    # Check for Tavily API key
    tavily_api_key = os.getenv('TAVILY_API_KEY')
    
    if not tavily_api_key:
        logger.error("TAVILY_API_KEY not set!")
        return None
    
    try:
        # Initialize Tavily client
        client = TavilyClient(api_key=tavily_api_key)
        
        # Try multiple search strategies
        search_queries = [
            f'{name} linkedin profile',
            f'{name} site:linkedin.com/in',
        ]
        
        if company:
            search_queries.insert(0, f'{name} {company} linkedin')
        
        for query in search_queries:
            logger.info(f"Searching Tavily for: {query}")
            
            try:
                # Perform search with Tavily
                response = client.search(
                    query=query,
                    search_depth="basic",
                    max_results=10
                )
                
                results = response.get('results', [])
                logger.info(f"Found {len(results)} search results")
                
                # Check each result for LinkedIn URLs
                for result in results:
                    url = result.get('url', '')
                    
                    if 'linkedin.com/in/' in url:
                        # Extract clean LinkedIn URL - handle country-specific domains (bd.linkedin.com, etc.)
                        match = re.search(r'(https?://(?:[a-z]{2}\.)?linkedin\.com/in/[a-zA-Z0-9\-]+)', url)
                        if match:
                            clean_url = match.group(1)
                            
                            # Validate it's a profile URL (not a directory or other page)
                            if '/posts' not in clean_url and '/pulse' not in clean_url and '/company' not in clean_url and '/pub/dir' not in clean_url:
                                logger.info(f"✓ Found LinkedIn URL: {clean_url}")
                                return clean_url
                
            except Exception as search_error:
                logger.warning(f"Search attempt failed: {str(search_error)}")
                continue
        
        logger.warning(f"No LinkedIn profile found for {name}")
        return None
        
    except Exception as e:
        logger.error(f"Search failed for {name}: {str(e)}")
        return None
