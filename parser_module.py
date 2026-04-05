"""
Parser Module - The Data Structuring Engine
Extracts structured profile data from LinkedIn HTML
"""

import logging
import json
import re
from typing import Optional, Dict
from bs4 import BeautifulSoup

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def extract_profile_data(html: str) -> Dict[str, Optional[str]]:
    """
    Parse LinkedIn profile HTML and extract key data fields.
    
    Args:
        html: Raw HTML string from LinkedIn profile page
        
    Returns:
        Dictionary containing: name, headline, company, about
    """
    profile_data = {
        'name': None,
        'headline': None,
        'company': None,
        'about': None
    }
    
    try:
        soup = BeautifulSoup(html, 'html.parser')
        
        # Method 1: Try to extract from JSON-LD structured data in <code> tags
        code_tags = soup.find_all('code')
        for code in code_tags:
            try:
                json_data = json.loads(code.string)
                
                # Extract name
                if not profile_data['name'] and 'name' in json_data:
                    profile_data['name'] = json_data['name']
                
                # Extract headline/job title
                if not profile_data['headline'] and 'headline' in json_data:
                    profile_data['headline'] = json_data['headline']
                    
                # Extract company from jobTitle or worksFor
                if not profile_data['company']:
                    if 'jobTitle' in json_data:
                        profile_data['company'] = json_data.get('jobTitle', '')
                    elif 'worksFor' in json_data:
                        works_for = json_data['worksFor']
                        if isinstance(works_for, dict):
                            profile_data['company'] = works_for.get('name', '')
                        
            except (json.JSONDecodeError, TypeError):
                continue
        
        # Method 2: Fallback to CSS selectors for public profile view
        if not profile_data['name']:
            name_elem = soup.find('h1', class_=re.compile('top-card-layout__title'))
            if name_elem:
                profile_data['name'] = name_elem.get_text(strip=True)
        
        if not profile_data['headline']:
            headline_elem = soup.find('h2', class_=re.compile('top-card-layout__headline'))
            if headline_elem:
                profile_data['headline'] = headline_elem.get_text(strip=True)
        
        # Extract about/summary section
        about_section = soup.find('section', class_=re.compile('summary'))
        if about_section:
            profile_data['about'] = about_section.get_text(strip=True)
        else:
            # Alternative: look for about section by ID or data attributes
            about_elem = soup.find('div', {'id': re.compile('about', re.I)})
            if about_elem:
                profile_data['about'] = about_elem.get_text(strip=True)
        
        logger.info(f"Extracted profile: {profile_data['name']}")
        return profile_data
        
    except Exception as e:
        logger.error(f"Parsing failed: {str(e)}")
        return profile_data
