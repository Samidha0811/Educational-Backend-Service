import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Application configuration from environment variables."""
    
    # Flask settings
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")
    DEBUG = os.getenv("FLASK_ENV") == "development"
    PORT = int(os.getenv("PORT", 5000))

    # MongoDB settings
    MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
    DB_NAME = os.getenv("DB_NAME", "intucate_db")
    USE_MOCK_DB = os.getenv("USE_MOCK_DB", "false").lower() == "true"
    
    # Collection names
    PROMPTS_COLLECTION = "prompts"
    HISTORY_COLLECTION = "history"

    # OpenAI settings
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    @staticmethod
    def validate():
        """Ensure critical environment variables are set."""
        if not Config.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is not set in environment variables.")
        if not Config.MONGODB_URI:
            raise ValueError("MONGODB_URI is not set in environment variables.")
