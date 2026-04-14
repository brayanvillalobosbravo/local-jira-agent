"""
Configuration management for JIRA Agent.
Loads environment variables and provides configuration access.
"""
import os
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables from .env file
load_dotenv()


class Settings:
    """Application settings loaded from environment variables."""
    
    # JIRA Configuration
    JIRA_SERVER: str = os.getenv('JIRA_SERVER', '')
    JIRA_EMAIL: str = os.getenv('JIRA_EMAIL', '')
    JIRA_API_TOKEN: str = os.getenv('JIRA_API_TOKEN', '')
    
    # Ollama Configuration
    OLLAMA_BASE_URL: str = os.getenv('OLLAMA_BASE_URL', 'http://localhost:11434')
    OLLAMA_MODEL: str = os.getenv('OLLAMA_MODEL', 'llama2')
    
    # Context File Path
    CONTEXT_FILE_PATH: str = os.getenv('CONTEXT_FILE_PATH', './context.txt')
    
    @classmethod
    def validate(cls) -> bool:
        """Validate that all required settings are present."""
        if not cls.JIRA_SERVER:
            print("Error: JIRA_SERVER not set in .env file")
            return False
        if not cls.JIRA_EMAIL:
            print("Error: JIRA_EMAIL not set in .env file")
            return False
        if not cls.JIRA_API_TOKEN:
            print("Error: JIRA_API_TOKEN not set in .env file")
            return False
        return True
    
    @classmethod
    def get_context_content(cls) -> str:
        """Read and return the content of the context file."""
        context_path = Path(cls.CONTEXT_FILE_PATH)
        if context_path.exists():
            return context_path.read_text(encoding='utf-8')
        return "No context file found."


# Create a singleton instance
print("[DEBUG] Creating Settings singleton instance...")
settings = Settings()
print("[DEBUG] Settings instance created")

