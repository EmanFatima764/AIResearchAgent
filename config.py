"""
Configuration for AI Research Agent
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Groq Configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
MODEL_NAME = os.getenv("MODEL_NAME", "mixtral-8x7b-32768")

# Available Groq Models (as of September 2024)
AVAILABLE_MODELS = {
    "mixtral": "mixtral-8x7b-32768",
    "llama2": "llama2-70b-4096",
    "gemma": "gemma-7b-it",
}

# Search Configuration
SEARCH_CONFIG = {
    "max_results": 10,
    "timeout": 10,
    "region": "en-us",
    "safe_search": True
}

# Report Generation Settings
REPORT_CONFIG = {
    "temperature": 0.7,
    "max_tokens": 2000,
    "report_styles": ["comprehensive", "brief", "academic"],
    "default_style": "comprehensive"
}

# Application Settings
APP_CONFIG = {
    "app_name": "AI Research Agent",
    "version": "1.0.0",
    "author": "AI Developer",
    "github_repo": "https://github.com/yourusername/ai-research-agent",
    "debug": os.getenv("DEBUG", "False").lower() == "true"
}

# Logging Configuration
LOG_CONFIG = {
    "level": "INFO",
    "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
}

# Streamlit Configuration
STREAMLIT_CONFIG = {
    "max_message_length": 4000,
    "cache_expiry": 3600,  # 1 hour
}

# Validation
def validate_config():
    """Validate that all required configuration is present"""
    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY environment variable is not set")
    return True

# Export functions
def get_model_name(alias: str = None) -> str:
    """Get model name from alias or use default"""
    if alias and alias in AVAILABLE_MODELS:
        return AVAILABLE_MODELS[alias]
    return MODEL_NAME

def get_search_config() -> dict:
    """Get search configuration"""
    return SEARCH_CONFIG.copy()

def get_report_config() -> dict:
    """Get report generation configuration"""
    return REPORT_CONFIG.copy()

if __name__ == "__main__":
    # Test configuration
    print("Configuration Test")
    print(f"Groq API Key set: {bool(GROQ_API_KEY)}")
    print(f"Model: {MODEL_NAME}")
    print(f"Available Models: {list(AVAILABLE_MODELS.keys())}")
    try:
        validate_config()
        print("✅ Configuration is valid")
    except ValueError as e:
        print(f"❌ Configuration error: {e}")
