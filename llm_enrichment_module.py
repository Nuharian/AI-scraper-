"""
LLM Enrichment Module - Uses AI to extract profile data from search results
Bypasses the need for web scraping by using search context + LLM
"""

import logging
import os
from typing import Optional, Dict
from tavily import TavilyClient

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def enrich_profile_with_llm(name: str, company: str, linkedin_url: str) -> Dict[str, Optional[str]]:
    """
    Use Tavily search + LLM to extract profile information without scraping.
    
    Args:
        name: Person's name
        company: Company name
        linkedin_url: LinkedIn profile URL
        
    Returns:
        Dictionary with profile data: headline, company, about, classification
    """
    try:
        tavily_api_key = os.getenv('TAVILY_API_KEY')
        if not tavily_api_key:
            logger.error("TAVILY_API_KEY not set")
            return _empty_profile()
        
        # Use Tavily to search for information about the person
        client = TavilyClient(api_key=tavily_api_key)
        
        # Multiple search queries to get comprehensive information
        queries = [
            f'{name} {company} job title role position',
            f'{name} {company} background experience',
            f'{name} {company} linkedin profile'
        ]
        
        all_content = []
        ai_answers = []
        
        for query in queries:
            logger.info(f"Searching: {query}")
            
            try:
                response = client.search(
                    query=query,
                    search_depth="advanced",
                    max_results=5,
                    include_answer=True,
                    include_raw_content=False
                )
                
                ai_answer = response.get('answer', '')
                if ai_answer:
                    ai_answers.append(ai_answer)
                    logger.info(f"AI Answer: {ai_answer[:150]}...")
                
                results = response.get('results', [])
                for result in results:
                    content = result.get('content', '')
                    if content:
                        all_content.append(content)
                
            except Exception as e:
                logger.warning(f"Search query failed: {str(e)}")
                continue
        
        # Combine all information
        combined_info = '\n\n'.join(ai_answers)
        combined_content = '\n'.join(all_content[:10])  # Top 10 content pieces
        
        logger.info(f"Collected {len(ai_answers)} AI answers and {len(all_content)} content pieces")
        
        # Extract comprehensive profile data
        profile_data = {
            'headline': _extract_title_from_text(combined_info, name),
            'company': _extract_company_from_text(combined_info, company),
            'about': _create_comprehensive_summary(combined_info, combined_content, name),
            'classification': _classify_from_text(combined_info + ' ' + combined_content),
            'currently_employed': _verify_current_employment(combined_info, name, company),
            'employment_status': _get_employment_status(combined_info, name, company)
        }
        
        logger.info(f"Extracted: {profile_data['headline']} at {profile_data['company']} - {profile_data['classification']} - Currently at {company}: {profile_data['currently_employed']}")
        
        return profile_data
        
    except Exception as e:
        logger.error(f"LLM enrichment failed: {str(e)}")
        return _empty_profile()


def _create_comprehensive_summary(ai_answers: str, content: str, name: str) -> str:
    """Create a comprehensive summary from all collected information"""
    # Start with AI answers (most relevant)
    summary_parts = []
    
    if ai_answers:
        summary_parts.append(ai_answers)
    
    # Extract key sentences from content that mention the person
    import re
    sentences = re.split(r'[.!?]+', content)
    relevant_sentences = []
    
    for sentence in sentences:
        if name in sentence and len(sentence) > 20 and len(sentence) < 300:
            relevant_sentences.append(sentence.strip())
            if len(relevant_sentences) >= 3:  # Limit to 3 additional sentences
                break
    
    if relevant_sentences:
        summary_parts.extend(relevant_sentences)
    
    # Combine and clean
    full_summary = '. '.join(summary_parts)
    
    # Clean up
    full_summary = re.sub(r'\s+', ' ', full_summary)  # Remove extra whitespace
    full_summary = full_summary.strip()
    
    # Limit length
    if len(full_summary) > 800:
        full_summary = full_summary[:800] + '...'
    
    return full_summary if full_summary else None


def _extract_company_from_text(text: str, default_company: str) -> Optional[str]:
    """Extract current company from text"""
    import re
    
    # Pattern: "at COMPANY"
    pattern = r'at ([A-Z][A-Za-z\s&]+?)(?:\.|,|\sand\s)'
    matches = re.findall(pattern, text)
    
    if matches:
        # Return the most common company mentioned
        from collections import Counter
        company_counts = Counter(matches)
        most_common = company_counts.most_common(1)[0][0].strip()
        return most_common
    
    return default_company


def _extract_title_from_text(text: str, name: str) -> Optional[str]:
    """Extract job title from text"""
    # Look for common patterns
    import re
    
    # Pattern: "Name is a/an TITLE at"
    pattern1 = rf'{name} is (?:a|an) ([^\.]+?) at'
    match = re.search(pattern1, text, re.IGNORECASE)
    if match:
        return match.group(1).strip()
    
    # Pattern: "Name, TITLE at"
    pattern2 = rf'{name},? ([^\.]+?) at'
    match = re.search(pattern2, text, re.IGNORECASE)
    if match:
        return match.group(1).strip()
    
    # Pattern: "TITLE at Company"
    pattern3 = r'(?:is|works as|serves as) (?:a|an)? ([^\.]+?) at'
    match = re.search(pattern3, text, re.IGNORECASE)
    if match:
        return match.group(1).strip()
    
    return None


def _classify_from_text(text: str) -> str:
    """Classify role based on keywords in text"""
    text_lower = text.lower()
    
    # Physical infrastructure keywords
    physical_keywords = ['building', 'facility', 'facilities', 'property', 'hvac', 'plumbing', 
                        'construction', 'maintenance', 'real estate', 'infrastructure']
    
    # Digital infrastructure keywords
    digital_keywords = ['software', 'computer', 'programming', 'developer', 'engineer', 'IT',
                       'technology', 'digital', 'data', 'cloud', 'system', 'network', 'research assistant',
                       'lecturer', 'teaching', 'academic', 'cse', 'computer science']
    
    physical_count = sum(1 for keyword in physical_keywords if keyword in text_lower)
    digital_count = sum(1 for keyword in digital_keywords if keyword in text_lower)
    
    if digital_count > physical_count and digital_count > 0:
        return 'DIGITAL'
    elif physical_count > digital_count and physical_count > 0:
        return 'PHYSICAL'
    else:
        return 'UNKNOWN'


def _extract_with_llm(name: str, company: str, linkedin_url: str, context: str) -> Dict[str, Optional[str]]:
    """Use LLM to extract structured profile data from search context"""
    try:
        # Try Gemini first
        gemini_key = os.getenv('GEMINI_API_KEY')
        if gemini_key:
            return _extract_with_gemini(name, company, linkedin_url, context)
        
        # Fallback to OpenAI
        openai_key = os.getenv('OPENAI_API_KEY')
        if openai_key:
            return _extract_with_openai(name, company, linkedin_url, context)
        
        logger.error("No LLM API key configured")
        return _empty_profile()
        
    except Exception as e:
        logger.error(f"LLM extraction failed: {str(e)}")
        return _empty_profile()


def _extract_with_gemini(name: str, company: str, linkedin_url: str, context: str) -> Dict[str, Optional[str]]:
    """Extract using Gemini"""
    try:
        import google.generativeai as genai
        
        genai.configure(api_key=os.getenv('GEMINI_API_KEY'))
        
        # Try multiple model names
        for model_name in ['gemini-1.5-flash', 'gemini-pro', 'models/gemini-1.5-flash']:
            try:
                model = genai.GenerativeModel(model_name)
                
                prompt = f"""Based on the search results below, extract information about {name} who works at {company}.

LinkedIn URL: {linkedin_url}

Search Context:
{context}

Please provide:
1. Their current job title/headline
2. Their current company
3. A brief summary of their role/background (2-3 sentences)
4. Classification: Does their role involve PHYSICAL infrastructure (buildings, facilities, HVAC, property management) or DIGITAL infrastructure (software, IT, computers, cloud)? Answer with exactly one word: PHYSICAL, DIGITAL, or UNKNOWN.

Format your response as:
TITLE: [job title]
COMPANY: [company name]
ABOUT: [brief summary]
CLASSIFICATION: [PHYSICAL/DIGITAL/UNKNOWN]"""

                response = model.generate_content(prompt)
                result_text = response.text
                
                # Parse the response
                profile_data = _parse_llm_response(result_text)
                logger.info(f"Successfully extracted profile data with {model_name}")
                return profile_data
                
            except Exception as model_error:
                logger.warning(f"Model {model_name} failed: {str(model_error)}")
                continue
        
        return _empty_profile()
        
    except Exception as e:
        logger.error(f"Gemini extraction failed: {str(e)}")
        return _empty_profile()


def _extract_with_openai(name: str, company: str, linkedin_url: str, context: str) -> Dict[str, Optional[str]]:
    """Extract using OpenAI"""
    try:
        from openai import OpenAI
        
        client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        
        prompt = f"""Based on the search results below, extract information about {name} who works at {company}.

LinkedIn URL: {linkedin_url}

Search Context:
{context}

Please provide:
1. Their current job title/headline
2. Their current company
3. A brief summary of their role/background (2-3 sentences)
4. Classification: Does their role involve PHYSICAL infrastructure (buildings, facilities, HVAC, property management) or DIGITAL infrastructure (software, IT, computers, cloud)? Answer with exactly one word: PHYSICAL, DIGITAL, or UNKNOWN.

Format your response as:
TITLE: [job title]
COMPANY: [company name]
ABOUT: [brief summary]
CLASSIFICATION: [PHYSICAL/DIGITAL/UNKNOWN]"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a B2B lead research assistant. Extract structured information from search results."},
                {"role": "user", "content": prompt}
            ],
            temperature=0
        )
        
        result_text = response.choices[0].message.content
        profile_data = _parse_llm_response(result_text)
        logger.info("Successfully extracted profile data with OpenAI")
        return profile_data
        
    except Exception as e:
        logger.error(f"OpenAI extraction failed: {str(e)}")
        return _empty_profile()


def _parse_llm_response(text: str) -> Dict[str, Optional[str]]:
    """Parse LLM response into structured data"""
    profile_data = {
        'headline': None,
        'company': None,
        'about': None,
        'classification': 'UNKNOWN'
    }
    
    lines = text.split('\n')
    for line in lines:
        line = line.strip()
        if line.startswith('TITLE:'):
            profile_data['headline'] = line.replace('TITLE:', '').strip()
        elif line.startswith('COMPANY:'):
            profile_data['company'] = line.replace('COMPANY:', '').strip()
        elif line.startswith('ABOUT:'):
            profile_data['about'] = line.replace('ABOUT:', '').strip()
        elif line.startswith('CLASSIFICATION:'):
            classification = line.replace('CLASSIFICATION:', '').strip().upper()
            if classification in ['PHYSICAL', 'DIGITAL', 'UNKNOWN']:
                profile_data['classification'] = classification
    
    return profile_data


def _verify_current_employment(text: str, name: str, company: str) -> bool:
    """Verify if the person is currently employed at the specified company"""
    text_lower = text.lower()
    company_lower = company.lower()
    
    # Positive indicators of current employment
    current_indicators = [
        f'is a',
        f'is an',
        f'works at {company_lower}',
        f'at {company_lower}',
        f'currently',
        f'present',
        f'adjunct lecturer at {company_lower}',
        f'lecturer at {company_lower}',
        f'professor at {company_lower}',
        f'researcher at {company_lower}',
        f'assistant at {company_lower}'
    ]
    
    # Negative indicators (past employment)
    past_indicators = [
        'former',
        'previously',
        'was a',
        'worked at',
        'ex-',
        'retired',
        'left'
    ]
    
    # Check for current employment indicators
    current_score = sum(1 for indicator in current_indicators if indicator in text_lower)
    past_score = sum(1 for indicator in past_indicators if indicator in text_lower)
    
    # If company is mentioned with current indicators and no past indicators
    if company_lower in text_lower and current_score > past_score:
        return True
    
    return False


def _get_employment_status(text: str, name: str, company: str) -> str:
    """Get detailed employment status"""
    text_lower = text.lower()
    company_lower = company.lower()
    
    if _verify_current_employment(text, name, company):
        # Try to extract specific role
        import re
        
        # Pattern: "is a/an ROLE at COMPANY"
        pattern = rf'is (?:a|an) ([^\.]+?) at {re.escape(company_lower)}'
        match = re.search(pattern, text_lower)
        if match:
            role = match.group(1).strip()
            return f"Currently employed as {role}"
        
        return "Currently employed (role confirmed)"
    else:
        # Check if they were previously employed
        if company_lower in text_lower:
            if any(word in text_lower for word in ['former', 'previously', 'was']):
                return "Previously employed (no longer at company)"
        
        return "Employment status unclear"


def _empty_profile() -> Dict[str, Optional[str]]:
    """Return empty profile structure"""
    return {
        'headline': None,
        'company': None,
        'about': None,
        'classification': 'UNKNOWN',
        'currently_employed': False,
        'employment_status': 'Unknown'
    }
