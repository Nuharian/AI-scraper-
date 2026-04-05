"""
AI Classifier Module - The Disambiguation Engine
Uses LLM to classify roles as PHYSICAL or DIGITAL infrastructure
"""

import logging
import os
from typing import Optional

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Try to import available LLM providers
try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False

try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False


def classify_role(title: str, about_text: str) -> str:
    """
    Classify a professional role as PHYSICAL or DIGITAL infrastructure.
    
    Args:
        title: Job title/headline from LinkedIn
        about_text: About/summary text from profile
        
    Returns:
        Classification: 'PHYSICAL', 'DIGITAL', or 'UNKNOWN'
    """
    try:
        # Construct the prompt
        system_prompt = """You are a B2B Lead Generation Analyst. Look at the provided job title and profile description. 

Does this person's role handle **PHYSICAL INFRASTRUCTURE** (e.g., property, facilities, HVAC, plumbing, building maintenance, physical engineering) OR **DIGITAL INFRASTRUCTURE** (e.g., software engineering, IT, computers, coding, ERP)?

Return exactly one word: 'PHYSICAL', 'DIGITAL', or 'UNKNOWN'."""

        user_prompt = f"""Job Title: {title or 'Not provided'}

About: {about_text or 'Not provided'}"""

        # Try Gemini first
        if GEMINI_AVAILABLE and os.getenv('GEMINI_API_KEY'):
            return _classify_with_gemini(system_prompt, user_prompt)
        
        # Fallback to OpenAI
        elif OPENAI_AVAILABLE and os.getenv('OPENAI_API_KEY'):
            return _classify_with_openai(system_prompt, user_prompt)
        
        else:
            logger.error("No LLM API key configured. Set GEMINI_API_KEY or OPENAI_API_KEY")
            return 'UNKNOWN'
            
    except Exception as e:
        logger.error(f"Classification failed: {str(e)}")
        return 'UNKNOWN'


def _classify_with_gemini(system_prompt: str, user_prompt: str) -> str:
    """Classify using Google Gemini API"""
    try:
        genai.configure(api_key=os.getenv('GEMINI_API_KEY'))
        # Try multiple model names for compatibility
        model_names = ['gemini-1.5-flash', 'gemini-pro', 'models/gemini-1.5-flash', 'models/gemini-pro']
        
        for model_name in model_names:
            try:
                model = genai.GenerativeModel(model_name)
                full_prompt = f"{system_prompt}\n\n{user_prompt}"
                response = model.generate_content(full_prompt)
                
                result = response.text.strip().upper()
                
                # Validate response
                if 'PHYSICAL' in result:
                    return 'PHYSICAL'
                elif 'DIGITAL' in result:
                    return 'DIGITAL'
                else:
                    return 'UNKNOWN'
            except Exception as model_error:
                logger.warning(f"Model {model_name} failed: {str(model_error)}")
                continue
        
        logger.error("All Gemini models failed")
        return 'UNKNOWN'
            
    except Exception as e:
        logger.error(f"Gemini classification failed: {str(e)}")
        return 'UNKNOWN'


def _classify_with_openai(system_prompt: str, user_prompt: str) -> str:
    """Classify using OpenAI GPT API"""
    try:
        client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0,
            max_tokens=10
        )
        
        result = response.choices[0].message.content.strip().upper()
        
        # Validate response
        if 'PHYSICAL' in result:
            return 'PHYSICAL'
        elif 'DIGITAL' in result:
            return 'DIGITAL'
        else:
            return 'UNKNOWN'
            
    except Exception as e:
        logger.error(f"OpenAI classification failed: {str(e)}")
        return 'UNKNOWN'
