import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Settings:
    # API Configuration
    API_TITLE: str = "HackMIT 2025 Backend API"
    API_VERSION: str = "1.0.0"
    API_DESCRIPTION: str = "Backend API for HackMIT 2025 project"
    
    # Server Configuration
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", "8000"))
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"
    
    # CORS Configuration
    ALLOWED_ORIGINS: list = [
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:5173"
    ]
    
    # API Keys
    GOOGLE_AI_API_KEY: str = os.getenv("GOOGLE_AI_API_KEY", "")
    NESSIE_API_KEY: str = os.getenv("NESSIE_API_KEY", "")
    
    # Mock Configuration
    USE_MOCK: bool = os.getenv("USE_MOCK", "false").lower() == "true"
    MOCK_USER_TYPE: str = os.getenv("MOCK_USER_TYPE", "good")

# Create settings instance
settings = Settings()
