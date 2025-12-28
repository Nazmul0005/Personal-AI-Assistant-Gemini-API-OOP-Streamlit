"""
JARVIS Assistant - Main Controller
Coordinates all components to provide AI assistant functionality
"""

class JarvisAssistant:
    """
    Main assistant class that orchestrates the AI assistant workflow.
    Follows Single Responsibility and Dependency Injection principles.
    """
    
    def __init__(self, engine, prompt_controller, memory):
        """
        Initialize JARVIS with required components.
        
        Args:
            engine: GeminiEngine instance for AI responses
            prompt_controller: PromptController for prompt engineering
            memory: Memory instance for conversation history
        """
        self.engine = engine
        self.prompt_controller = prompt_controller
        self.memory = memory
        self._greeting_shown = False
    
    def greet(self):
        """
        Generate a personalized greeting message.
        
        Returns:
            str: Greeting message
        """
        greetings = [
            "Hello! I'm JARVIS, your personal AI assistant. How may I assist you today?",
            "Greetings! JARVIS at your service. What can I help you with?",
            "Welcome! I'm JARVIS, ready to help with your questions and tasks.",
        ]
        
        import random
        self._greeting_shown = True
        return random.choice(greetings)
    
    def respond(self, user_input):
        """
        Generate response to user input.
        Workflow: User Input → Memory → Prompt → Gemini → Response → Memory
        
        Args:
            user_input (str): User's message
            
        Returns:
            str: AI-generated response
            
        Raises:
            Exception: If response generation fails
        """
        try:
            # Validate input
            if not user_input or not user_input.strip():
                return "I didn't receive any input. Please ask me something!"
            
            # Add user message to memory
            self.memory.add("user", user_input)
            
            # Get conversation history
            history = self.memory.get_history()
            
            # Build prompt with context
            prompt = self.prompt_controller.build_prompt(user_input, history)
            
            # Generate response using Gemini
            response = self.engine.generate(prompt)
            
            # Validate response
            if not response:
                response = "I apologize, but I couldn't generate a response. Please try again."
            
            # Add assistant response to memory
            self.memory.add("assistant", response)
            
            return response
            
        except Exception as e:
            # Graceful error handling
            error_response = self._handle_error(e)
            self.memory.add("assistant", error_response)
            return error_response
    
    def _handle_error(self, error):
        """
        Handle errors gracefully with user-friendly messages.
        
        Args:
            error: Exception object
            
        Returns:
            str: User-friendly error message
        """
        error_msg = str(error).lower()
        
        if "api" in error_msg or "key" in error_msg:
            return ("I'm having trouble connecting to my AI engine. "
                   "Please check the API key configuration.")
        elif "rate" in error_msg or "quota" in error_msg:
            return ("I've reached my usage limit for now. "
                   "Please try again in a few moments.")
        elif "network" in error_msg or "connection" in error_msg:
            return ("I'm experiencing network issues. "
                   "Please check your internet connection.")
        else:
            return (f"I encountered an unexpected issue: {str(error)}. "
                   "Please try rephrasing your question.")
    
    def reset_conversation(self):
        """Clear conversation memory and reset assistant state."""
        self.memory.clear()
        self._greeting_shown = False
    
    def get_status(self):
        """
        Get current assistant status.
        
        Returns:
            dict: Status information
        """
        return {
            "role": self.prompt_controller.current_role,
            "messages_count": len(self.memory.get_history()),
            "greeting_shown": self._greeting_shown
        }