import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Base configuration"""
    # OpenAI API Keys (Primary system)
    OPENAI_API_KEY_1 = os.getenv('OPENAI_API_KEY_1')
    OPENAI_API_KEY_2 = os.getenv('OPENAI_API_KEY_2')
    OPENAI_API_KEY_PRIMARY = int(os.getenv('OPENAI_API_KEY_PRIMARY', 1))
    
    # Get active API key
    if OPENAI_API_KEY_PRIMARY == 1:
        OPENAI_API_KEY = OPENAI_API_KEY_1
    else:
        OPENAI_API_KEY = OPENAI_API_KEY_2
    
    # Flask configuration
    FLASK_ENV = os.getenv('FLASK_ENV', 'development')
    DEBUG = os.getenv('FLASK_DEBUG', False)
    
    # Web scraping configuration
    TIMEOUT = int(os.getenv('REQUEST_TIMEOUT', 15))
    MAX_CONTENT_LENGTH = int(os.getenv('MAX_CONTENT_LENGTH', 50000))
    
    # Scraper mode: 'openai-agents' for AI-powered scraping
    SCRAPER_MODE = os.getenv('SCRAPER_MODE', 'openai-agents')
    
    # Headers for requests
    HEADERS = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }

# Validate API keys
if not Config.OPENAI_API_KEY_1 or not Config.OPENAI_API_KEY_2:
    raise ValueError("""
    ❌ OpenAI API KEYS not set in .env file!
    
    Make sure both keys are in .env:
    OPENAI_API_KEY_1=sk-proj-...
    OPENAI_API_KEY_2=sk-proj-...
    """)
