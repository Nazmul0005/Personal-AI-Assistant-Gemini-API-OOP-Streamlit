"""
Settings - Configuration and Environment Management
Handles secure loading of API keys and configuration
"""

import os
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()

class Settings:
    """
    Manages application configuration and environment variables.
    Implements secure credential handling.
    """
    
    def __init__(self, env_file: str = ".env"):
        """
        Initialize settings and load environment variables.
        
        Args:
            env_file (str): Path to .env file
        """
        self.env_file = env_file
        self._load_environment()
    
    def _load_environment(self):
        """Load environment variables from .env file."""
        # Get project root directory
        project_root = Path(__file__).parent.parent
        env_path = project_root / self.env_file
        
        # Load .env file
        if env_path.exists():
            load_dotenv(env_path)
        else:
            # Try loading from current directory as fallback
            load_dotenv(self.env_file)
    
    def load_api_key(self) -> str:
        """
        Securely load Gemini API key from environment.
        
        Returns:
            str: API key
            
        Raises:
            ValueError: If API key is not found
        """
        api_key = os.getenv("GEMINI_API_KEY")
        
        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY not found in environment variables. "
                "Please create a .env file with your API key:\n"
                "GEMINI_API_KEY=your_api_key_here"
            )
        
        return api_key
    
    def get_config(self) -> dict:
        """
        Get all configuration settings.
        
        Returns:
            dict: Configuration dictionary
        """
        return {
            "api_key_set": bool(os.getenv("GEMINI_API_KEY")),
            "model_name": os.getenv("MODEL_NAME", "gemini-pro"),
            "max_tokens": int(os.getenv("MAX_TOKENS", 1000)),
            "temperature": float(os.getenv("TEMPERATURE", 0.7)),
            "memory_limit": int(os.getenv("MEMORY_LIMIT", 50))
        }
    
    @staticmethod
    def validate_api_key(api_key: str) -> bool:
        """
        Validate API key format.
        
        Args:
            api_key (str): API key to validate
            
        Returns:
            bool: True if valid format
        """
        # Basic validation - check if key exists and has reasonable length
        return bool(api_key and len(api_key) > 20)
    
    def get_model_name(self) -> str:
        """Get configured model name."""
        return os.getenv("MODEL_NAME", "gemini-pro")
    
    def get_max_tokens(self) -> int:
        """Get maximum tokens configuration."""
        return int(os.getenv("MAX_TOKENS", 1000))
    
    def get_temperature(self) -> float:
        """Get temperature configuration."""
        return float(os.getenv("TEMPERATURE", 0.7))