"""
Memory - Conversation History Manager
Handles persistent storage and retrieval of chat history
"""

import json
import os
from datetime import datetime
from typing import List, Dict
from pathlib import Path

class Memory:
    """
    Manages conversation history with persistent JSON storage.
    Implements conversation context management.
    """
    
    def __init__(self, storage_path: str = "conversation_history.json"):
        """
        Initialize memory with storage configuration.
        
        Args:
            storage_path (str): Path to JSON storage file
        """
        self.storage_path = storage_path
        self.conversation_history = []
        self._load_from_file()
    
    def add(self, role: str, message: str):
        """
        Add a message to conversation history.
        
        Args:
            role (str): Message role ('user' or 'assistant')
            message (str): Message content
        """
        if not message or not message.strip():
            return
        
        message_entry = {
            "role": role,
            "content": message.strip(),
            "timestamp": datetime.now().isoformat()
        }
        
        self.conversation_history.append(message_entry)
        self._save_to_file()
    
    def get_history(self, limit: int = None) -> List[Dict[str, str]]:
        """
        Retrieve conversation history.
        
        Args:
            limit (int): Maximum number of messages to return (None for all)
            
        Returns:
            list: List of message dictionaries
        """
        if limit:
            return self.conversation_history[-limit:]
        return self.conversation_history.copy()
    
    def clear(self):
        """Clear all conversation history."""
        self.conversation_history = []
        self._save_to_file()
    
    def _load_from_file(self):
        """Load conversation history from JSON file."""
        try:
            if os.path.exists(self.storage_path):
                with open(self.storage_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.conversation_history = data.get("messages", [])
        except Exception as e:
            print(f"Warning: Could not load conversation history: {e}")
            self.conversation_history = []
    
    def _save_to_file(self):
        """Save conversation history to JSON file."""
        try:
            data = {
                "messages": self.conversation_history,
                "last_updated": datetime.now().isoformat(),
                "total_messages": len(self.conversation_history)
            }
            
            with open(self.storage_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
                
        except Exception as e:
            print(f"Warning: Could not save conversation history: {e}")
    
    def save(self):
        """Manually trigger save operation."""
        self._save_to_file()
    
    def export_chat(self, format_type: str = "text") -> str:
        """
        Export conversation history in readable format.
        
        Args:
            format_type (str): Export format ('text' or 'json')
            
        Returns:
            str: Formatted chat history
        """
        if format_type == "json":
            return json.dumps(self.conversation_history, indent=2)
        
        # Text format
        export_lines = [
            "=" * 60,
            "JARVIS Conversation History",
            f"Exported: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"Total Messages: {len(self.conversation_history)}",
            "=" * 60,
            ""
        ]
        
        for msg in self.conversation_history:
            role = msg.get("role", "").upper()
            content = msg.get("content", "")
            timestamp = msg.get("timestamp", "")
            
            export_lines.append(f"[{timestamp}] {role}:")
            export_lines.append(content)
            export_lines.append("-" * 60)
            export_lines.append("")
        
        return "\n".join(export_lines)
    
    def get_statistics(self) -> Dict[str, int]:
        """
        Get conversation statistics.
        
        Returns:
            dict: Statistics about the conversation
        """
        user_messages = sum(1 for msg in self.conversation_history if msg.get("role") == "user")
        assistant_messages = sum(1 for msg in self.conversation_history if msg.get("role") == "assistant")
        
        return {
            "total_messages": len(self.conversation_history),
            "user_messages": user_messages,
            "assistant_messages": assistant_messages
        }
    
    def search_messages(self, keyword: str) -> List[Dict[str, str]]:
        """
        Search for messages containing a keyword.
        
        Args:
            keyword (str): Search term
            
        Returns:
            list: Matching messages
        """
        keyword_lower = keyword.lower()
        return [
            msg for msg in self.conversation_history
            if keyword_lower in msg.get("content", "").lower()
        ]