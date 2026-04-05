"""
Scraper Module - The Extraction Engine
Scrapes public LinkedIn profiles using proxy services to bypass anti-bot protection
Supports: Scrapfly, ScraperAPI, or BrightData
"""

import logging
import os
import requests
from typing import Optional

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def scrape_public_profile(url: str, scrapfly_client=None) -> Optional[str]:
    """
    Scrape a public LinkedIn profile using available proxy service.
    
    Args:
        url: LinkedIn profile URL to scrape
        scrapfly_client: Optional ScrapflyClient instance (for backward compatibility)
        
    Returns:
        Raw HTML string of the profile page, or None if failed
    """
    # Try BrightData API first (if API key is set)
    brightdata_api_key = os.getenv('BRIGHTDATA_API_KEY')
    if brightdata_api_key:
        return _scrape_with_brightdata_api(url, brightdata_api_key)
    
    # Try ScraperAPI (easier signup, no work email required)
    scraperapi_key = os.getenv('SCRAPERAPI_KEY')
    if scraperapi_key:
        return _scrape_with_scraperapi(url, scraperapi_key)
    
    # Try Scrapfly if available
    scrapfly_key = os.getenv('SCRAPFLY_API_KEY')
    if scrapfly_key or scrapfly_client:
        return _scrape_with_scrapfly(url, scrapfly_client)
    
    # Try BrightData proxy if available
    brightdata_proxy = os.getenv('BRIGHTDATA_PROXY_URL')
    if brightdata_proxy:
        return _scrape_with_brightdata_proxy(url, brightdata_proxy)
    
    logger.error("No scraping service configured! Set BRIGHTDATA_API_KEY, SCRAPERAPI_KEY, SCRAPFLY_API_KEY, or BRIGHTDATA_PROXY_URL")
    return None


def _scrape_with_scraperapi(url: str, api_key: str) -> Optional[str]:
    """Scrape using ScraperAPI (easiest option, no work email needed)"""
    try:
        logger.info(f"Scraping with ScraperAPI: {url}")
        
        # ScraperAPI endpoint - use HTTPS
        api_url = "https://api.scraperapi.com"
        
        params = {
            'api_key': api_key,
            'url': url,
            'render': 'true',  # Render JavaScript
            'premium': 'true',  # Use premium for LinkedIn
            'country_code': 'us'  # Use US proxy
        }
        
        response = requests.get(api_url, params=params, timeout=90)
        
        if response.status_code == 200:
            html = response.text
            
            # Check for authwall
            if 'authwall' in html.lower() or ('sign in' in html.lower() and len(html) < 50000):
                logger.warning(f"Authwall detected for URL: {url}")
                return None
            
            logger.info(f"Successfully scraped {len(html)} bytes from {url}")
            return html
        else:
            logger.error(f"ScraperAPI returned status {response.status_code}: {response.text[:200]}")
            return None
            
    except Exception as e:
        logger.error(f"ScraperAPI scraping failed: {str(e)}")
        return None


def _scrape_with_scrapfly(url: str, scrapfly_client=None) -> Optional[str]:
    """Scrape using Scrapfly"""
    try:
        from scrapfly import ScrapflyClient, ScrapeConfig
        
        logger.info(f"Scraping with Scrapfly: {url}")
        
        if not scrapfly_client:
            scrapfly_client = ScrapflyClient(key=os.getenv('SCRAPFLY_API_KEY'))
        
        config = ScrapeConfig(
            url=url,
            asp=True,
            render_js=True,
            country="AU",
            timeout=45000
        )
        
        result = scrapfly_client.scrape(config)
        html = result.content
        
        if 'authwall' in html.lower() or 'sign in' in html.lower()[:1000]:
            logger.warning(f"Authwall detected for URL: {url}")
            return None
            
        logger.info(f"Successfully scraped {len(html)} bytes from {url}")
        return html
        
    except Exception as e:
        logger.error(f"Scrapfly scraping failed: {str(e)}")
        return None


def _scrape_with_brightdata_api(url: str, api_key: str) -> Optional[str]:
    """Scrape using BrightData API with simple GET request"""
    try:
        logger.info(f"Scraping with BrightData API: {url}")
        
        # Use direct request with headers - BrightData API key in Authorization
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9",
        }
        
        # Try direct request first
        response = requests.get(url, headers=headers, timeout=60)
        
        if response.status_code == 200:
            html = response.text
            
            # Check for authwall
            if 'authwall' in html.lower() or ('sign in' in html.lower() and len(html) < 100000):
                logger.warning(f"Authwall detected, content too small or has sign in")
                return None
            
            logger.info(f"Successfully scraped {len(html)} bytes from {url}")
            return html
        else:
            logger.warning(f"Direct request returned status {response.status_code}")
            return None
            
    except Exception as e:
        logger.error(f"BrightData API scraping failed: {str(e)}")
        return None


def _scrape_with_brightdata_proxy_simple(url: str, api_key: str) -> Optional[str]:
    """Scrape using BrightData with API key as simple proxy auth"""
    try:
        logger.info(f"Scraping with BrightData proxy: {url}")
        
        # Construct proxy URL with API key - use brd.superproxy.io
        proxy_url = f"http://{api_key}:@brd.superproxy.io:22225"
        
        proxies = {
            'http': proxy_url,
            'https': proxy_url
        }
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
        }
        
        response = requests.get(url, proxies=proxies, headers=headers, timeout=60)
        
        if response.status_code == 200:
            html = response.text
            
            if 'authwall' in html.lower() or 'sign in' in html.lower()[:1000]:
                logger.warning(f"Authwall detected for URL: {url}")
                return None
            
            logger.info(f"Successfully scraped {len(html)} bytes from {url}")
            return html
        else:
            logger.error(f"BrightData proxy returned status {response.status_code}")
            return None
            
    except Exception as e:
        logger.error(f"BrightData proxy scraping failed: {str(e)}")
        return None


def _scrape_with_brightdata_proxy(url: str, proxy_url: str) -> Optional[str]:
    """Scrape using BrightData proxies"""
    try:
        logger.info(f"Scraping with BrightData: {url}")
        
        # Configure proxies
        proxies = {
            'http': proxy_url,
            'https': proxy_url
        }
        
        # Add headers to mimic a real browser
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1'
        }
        
        response = requests.get(url, proxies=proxies, headers=headers, timeout=60)
        
        if response.status_code == 200:
            html = response.text
            
            # Check for authwall
            if 'authwall' in html.lower() or 'sign in' in html.lower()[:1000]:
                logger.warning(f"Authwall detected for URL: {url}")
                return None
            
            logger.info(f"Successfully scraped {len(html)} bytes from {url}")
            return html
        else:
            logger.error(f"BrightData returned status {response.status_code}")
            return None
            
    except Exception as e:
        logger.error(f"BrightData scraping failed: {str(e)}")
        return None
