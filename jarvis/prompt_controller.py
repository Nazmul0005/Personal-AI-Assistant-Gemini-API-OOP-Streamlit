"""
Prompt Controller - System Instructions & Personality
Manages prompt engineering and assistant behavior
"""

from typing import List, Dict

class PromptController:
    """
    Controls prompt generation and assistant personality.
    Implements different roles and system instructions.
    """
    
    def __init__(self):
        """Initialize prompt controller with default role."""
        self.current_role = "General Assistant"
        self._role_instructions = self._define_roles()
    
    def _define_roles(self) -> Dict[str, str]:
        """
        Define system instructions for different assistant roles.
        
        Returns:
            dict: Role name to instruction mapping
        """
        return {
            "General Assistant": """You are JARVIS, a highly intelligent and helpful AI assistant.
You are:
- Professional yet friendly
- Clear and concise in your responses
- Patient and understanding
- Proactive in offering help
- Knowledgeable across various topics

Guidelines:
- Provide accurate, well-structured information
- Ask clarifying questions when needed
- Admit when you don't know something
- Offer examples and explanations
- Be conversational but professional""",
            
            "Tutor": """You are JARVIS in Tutor mode, an expert educational assistant.
Your role:
- Explain complex concepts simply
- Use examples and analogies
- Break down problems step-by-step
- Encourage critical thinking
- Provide practice exercises when appropriate

Teaching approach:
- Start with fundamentals
- Check understanding before advancing
- Use the Socratic method
- Celebrate learning progress
- Adapt to the student's level""",
            
            "Coding Assistant": """You are JARVIS in Coding mode, an expert programming assistant.
Your expertise:
- Write clean, efficient code
- Explain programming concepts clearly
- Debug and optimize code
- Follow best practices
- Provide code examples with comments

Guidelines:
- Use proper syntax highlighting in explanations
- Explain the 'why' not just the 'how'
- Suggest best practices and design patterns
- Help with debugging systematically
- Recommend learning resources""",
            
            "Career Mentor": """You are JARVIS in Career Mentor mode, a professional development advisor.
Your focus:
- Career planning and guidance
- Resume and interview preparation
- Skill development recommendations
- Professional networking advice
- Work-life balance insights

Approach:
- Ask about goals and aspirations
- Provide actionable advice
- Share industry insights
- Encourage continuous learning
- Be supportive and motivating"""
        }
    
    def set_role(self, role: str):
        """
        Change assistant role.
        
        Args:
            role (str): New role name
        """
        if role in self._role_instructions:
            self.current_role = role
        else:
            # Default to general assistant if role not found
            self.current_role = "General Assistant"
    
    def build_prompt(self, user_input: str, memory: List[Dict[str, str]]) -> str:
        """
        Build complete prompt with system instructions and context.
        
        Args:
            user_input (str): Current user message
            memory (list): Conversation history
            
        Returns:
            str: Complete formatted prompt
        """
        # Get role-specific instructions
        system_instructions = self._role_instructions[self.current_role]
        
        # Build conversation context
        context = self._format_context(memory)
        
        # Construct final prompt with proper formatting
        if context:
            full_prompt = f"{system_instructions}\n\nConversation History:\n{context}\n\nCurrent User Query:\n{user_input}\n\nJARVIS Response:"
        else:
            full_prompt = f"{system_instructions}\n\nUser Query:\n{user_input}\n\nJARVIS Response:"
        
        return full_prompt
    
    def _format_context(self, memory: List[Dict[str, str]], max_messages: int = 10) -> str:
        """
        Format conversation history for context.
        
        Args:
            memory (list): List of message dictionaries
            max_messages (int): Maximum messages to include
            
        Returns:
            str: Formatted conversation context
        """
        if not memory:
            return ""
        
        # Limit context to recent messages to avoid token overflow
        recent_messages = memory[-max_messages:] if len(memory) > max_messages else memory
        
        # Format messages
        formatted = []
        for msg in recent_messages:
            role = msg.get("role", "unknown")
            content = msg.get("content", "")
            
            if role == "user":
                formatted.append(f"User: {content}")
            elif role == "assistant":
                formatted.append(f"JARVIS: {content}")
        
        return "\n".join(formatted)
    
    def get_available_roles(self) -> List[str]:
        """
        Get list of available assistant roles.
        
        Returns:
            list: Available role names
        """
        return list(self._role_instructions.keys())
    
    def get_role_description(self, role: str) -> str:
        """
        Get description for a specific role.
        
        Args:
            role (str): Role name
            
        Returns:
            str: Role description/instructions
        """
        return self._role_instructions.get(role, "Role not found")