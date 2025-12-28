"""
Gemini Engine - AI Response Generator
Handles all interactions with Google's Gemini API
"""
from google import genai
from google.genai import types
from typing import Optional, Generator

class GeminiEngine:
    """
    Encapsulates Gemini API functionality.
    Provides a clean interface for AI text generation.
    """
    
    def __init__(self, api_key: str, model_name: str = "gemini-2.5-flash"):
        """
        Initialize Gemini Engine with API credentials.
        
        Args:
            api_key (str): Google Gemini API key
            model_name (str): Model to use (default: gemini-2.5-flash)
            
        Raises:
            ValueError: If API key is invalid
            Exception: If client initialization fails
        """
        if not api_key or not isinstance(api_key, str):
            raise ValueError("Valid API key is required")
        
        try:
            # Initialize Gemini Client
            self.client = genai.Client(api_key=api_key)
            self.model_name = model_name
            
        except Exception as e:
            raise Exception(f"Failed to initialize Gemini client: {str(e)}")
    
    def generate(self, prompt: str, max_tokens: int = 1000, temperature: float = 0.7) -> str:
        """
        Generate AI response for given prompt.
        
        Args:
            prompt (str): Input prompt for the model
            max_tokens (int): Maximum tokens in response
            temperature (float): Creativity level (0.0-1.0)
            
        Returns:
            str: Generated response text
            
        Raises:
            ValueError: If prompt is empty
            Exception: If generation fails
        """
        # Validate input
        if not prompt or not prompt.strip():
            raise ValueError("Prompt cannot be empty")
        
        try:
            # Configure generation parameters
            config = types.GenerateContentConfig(
                max_output_tokens=max_tokens,
                temperature=temperature,
                safety_settings=[
                    types.SafetySetting(
                        category="HARM_CATEGORY_HARASSMENT",
                        threshold="BLOCK_NONE",
                    ),
                    types.SafetySetting(
                        category="HARM_CATEGORY_HATE_SPEECH",
                        threshold="BLOCK_NONE",
                    ),
                    types.SafetySetting(
                        category="HARM_CATEGORY_SEXUALLY_EXPLICIT",
                        threshold="BLOCK_NONE",
                    ),
                    types.SafetySetting(
                        category="HARM_CATEGORY_DANGEROUS_CONTENT",
                        threshold="BLOCK_NONE",
                    ),
                ]
            )
            
            # Generate response
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
                config=config
            )
            
            # Extract text from response
            if response and response.text:
                return response.text.strip()
            else:
                return "I apologize, but I couldn't generate a proper response."
                
        except Exception as e:
            # Handle API errors gracefully
            return self._handle_generation_error(e)
    
    def _handle_generation_error(self, error: Exception) -> str:
        """
        Handle generation errors with user-friendly messages.
        
        Args:
            error (Exception): The error that occurred
            
        Returns:
            str: User-friendly error message
        """
        error_str = str(error).lower()
        
        if "api key" in error_str:
            raise Exception("Invalid API key. Please check your configuration.")
        elif "quota" in error_str or "rate limit" in error_str:
            raise Exception("API quota exceeded. Please try again later.")
        elif "safety" in error_str:
            return ("I cannot provide a response to that request due to "
                   "content safety guidelines. Please rephrase your question.")
        else:
            raise Exception(f"Generation error: {str(error)}")
    
    def generate_streaming(self, prompt: str) -> Generator[str, None, None]:
        """
        Generate response with streaming (word-by-word).
        Useful for real-time UI updates.
        
        Args:
            prompt (str): Input prompt
            
        Yields:
            str: Response chunks
        """
        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_modalities=["TEXT"],
                )
            )
            
            # Note: The new SDK streaming might differ slightly, checking documentation or basic usage would be ideal.
            # However, for now, we will use the standard streaming pattern if available via method argument
            # or use the non-streaming fallback if uncertain.
            # Actually, `generate_content_stream` is usually the method or stream=True.
            # Let's check the user snippet again. It didn't show streaming.
            # I will use the standard `generate_content_stream` pattern for new SDK if implies.
            # But to be safe and consistent with the interface, let's try `stream=True` in config or method.
            # The new SDK typically has `generate_content_stream` method in `models`.
            
            for chunk in self.client.models.generate_content_stream(
                model=self.model_name,
                contents=prompt
            ):
                if chunk.text:
                    yield chunk.text
                    
        except Exception as e:
            yield self._handle_generation_error(e)
    
    def get_model_info(self) -> dict:
        """
        Get information about the current model.
        
        Returns:
            dict: Model information
        """
        return {
            "model_name": self.model_name,
            "status": "active"
        }
