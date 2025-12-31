# 🤖 JARVIS - Personal AI Assistant

A sophisticated AI-powered personal assistant built with **Object-Oriented Programming (OOP)** principles,  **Gemini API** , and  **Streamlit** . JARVIS can act as your tutor, coding assistant, career mentor, or general helper.

---

## ✨ Features

### Core Capabilities

* 💬 **Natural Conversation** - Engage in human-like dialogue
* 🧠 **Context Awareness** - Remembers conversation history
* 🎭 **Multiple Roles** - Switch between Tutor, Coder, Mentor, or General Assistant
* 💾 **Persistent Memory** - Saves conversations to JSON
* 🔒 **Secure Configuration** - API keys stored in environment variables
* ⚡ **Error Handling** - Graceful fallbacks and user-friendly messages
* 📊 **Chat Statistics** - Track conversation metrics
* 📥 **Export Functionality** - Download chat history

### Assistant Roles

1. **General Assistant** - All-purpose help and information
2. **Tutor** - Educational explanations and learning support
3. **Coding Assistant** - Programming help and code review
4. **Career Mentor** - Professional development guidance

---

## 📁 Project Structure

```
jarvis_assistant/
│
├── app.py                          # Streamlit UI (Main Entry Point)
│
├── jarvis/                         # Core Assistant Modules
│   ├── __init__.py
│   ├── assistant.py                # Main controller (orchestrates workflow)
│   ├── gemini_engine.py            # Gemini API handler
│   ├── prompt_controller.py        # Prompt engineering & roles
│   └── memory.py                   # Conversation memory manager
│
├── config/                         # Configuration
│   ├── __init__.py
│   └── settings.py                 # Environment & API key management
│
├── .env                            # Environment variables (API key)
├── .env.example                    # Environment template
├── .gitignore                      # Git ignore rules
├── requirements.txt                # Python dependencies
├── conversation_history.json       # Chat memory (auto-generated)
└── README.md                       # This file
```

---

## 🚀 Setup & Installation

### Prerequisites

* Python 3.10+ or higher
* Google Gemini API key
* pip (Python package manager)

### Installation Steps

1. **Clone the repository**

```bash
git clone https://github.com/Nazmul0005/Personal-AI-Assistant-Gemini-API-OOP-Streamlit.git
cd jarvis_assistant
```

2. **Create virtual environment** (Recommended)

```bash
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Configure API key**

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your Gemini API key
# GEMINI_API_KEY=your_actual_api_key_here
```

5. **Run the application**

```bash
streamlit run app.py
```

The app will open in your default browser at `http://localhost:8501`

---

## 🎓 OOP Concepts Implemented

### 1. **Classes & Objects**

* Each component is encapsulated in its own class
* Clear separation of concerns
* Reusable and maintainable code structure

### 2. **Encapsulation**

* Private methods (prefixed with `_`) for internal logic
* Public interfaces for external interaction
* Data hiding and abstraction

```python
class GeminiEngine:
    def generate(self, prompt):  # Public method
        return self._handle_generation()  # Private method
```

### 3. **Inheritance**

* Base functionality can be extended
* Settings class demonstrates configuration management
* Memory class shows data persistence patterns

### 4. **Modular Design**

* Each module has a single responsibility
* Components are loosely coupled
* Easy to test and maintain

---

## 🏗️ Architecture Overview

```
User Input → Streamlit UI → JarvisAssistant
                                    ↓
                          PromptController (builds prompt)
                                    ↓
                          Memory (adds context)
                                    ↓
                          GeminiEngine (generates response)
                                    ↓
                          Memory (saves response)
                                    ↓
                          Streamlit UI (displays result)
```

---

## 💻 Usage Guide

### Basic Conversation

1. Launch the app
2. Type your message in the chat input
3. JARVIS will respond based on the selected role

### Changing Roles

1. Use the sidebar dropdown
2. Select: General Assistant, Tutor, Coding Assistant, or Career Mentor
3. JARVIS adapts its personality and expertise

### Memory Management

* **Clear Memory** : Removes all conversation history
* **Save Chat** : Manually saves current conversation
* **Export Chat** : Downloads conversation as text file

### Tips for Best Results

* Be specific in your questions
* Use the appropriate role for your task
* Build on previous context in the conversation
* Clear memory when switching to unrelated topics

---

## 🔧 Configuration

### Environment Variables (.env)

```bash
GEMINI_API_KEY=your_api_key_here
MODEL_NAME=gemini-pro              # Optional
MAX_TOKENS=1000                    # Optional
TEMPERATURE=0.7                    # Optional
MEMORY_LIMIT=50                    # Optional
```

### Customization Options

* Modify role descriptions in `prompt_controller.py`
* Adjust UI theme in `app.py`
* Change memory storage path in `memory.py`
* Configure generation parameters in `gemini_engine.py`

---

## 📚 Class Documentation

### JarvisAssistant (`assistant.py`)

 **Purpose** : Main controller orchestrating all components

 **Key Methods** :

* `greet()` - Generate greeting message
* `respond(user_input)` - Process user input and generate response
* `reset_conversation()` - Clear conversation state

### GeminiEngine (`gemini_engine.py`)

 **Purpose** : Handle Gemini API interactions

 **Key Methods** :

* `generate(prompt)` - Generate AI response
* `generate_streaming(prompt)` - Stream response (bonus feature)

### PromptController (`prompt_controller.py`)

 **Purpose** : Manage prompts and assistant roles

 **Key Methods** :

* `build_prompt(user_input, memory)` - Construct complete prompt
* `set_role(role)` - Change assistant personality
* `_format_context(memory)` - Format conversation history

### Memory (`memory.py`)

 **Purpose** : Persistent conversation storage

 **Key Methods** :

* `add(role, message)` - Add message to history
* `get_history()` - Retrieve conversation
* `export_chat()` - Export conversation
* `clear()` - Reset memory

### Settings (`settings.py`)

 **Purpose** : Secure configuration management

 **Key Methods** :

* `load_api_key()` - Load API key from environment
* `get_config()` - Get all configuration settings

---

## 🛡️ Security Best Practices

✅  **Implemented** :

* API keys stored in `.env` file
* `.env` added to `.gitignore`
* No hardcoded credentials
* Environment validation on startup

⚠️  **Important** :

* Never commit `.env` to version control
* Never share your API key
* Regenerate API key if compromised

---

## 🐛 Troubleshooting

### API Key Errors

```
Error: GEMINI_API_KEY not found
Solution: Ensure .env file exists with valid API key
```

### Import Errors

```
Error: No module named 'google.generativeai'
Solution: Run 'pip install -r requirements.txt'
```

### Streamlit Not Opening

```
Solution: Check if port 8501 is available, or use:
streamlit run app.py --server.port 8502
```

### Memory Not Persisting

```
Solution: Check file permissions for conversation_history.json
```

---

## 🎯 Bonus Features

### 🚀 Implemented

* ✅ Conversation statistics
* ✅ Chat export functionality
* ✅ Multiple role support
* ✅ Error handling with fallbacks
* ✅ JARVIS-themed UI

### 💡 Future Enhancements

* 🔄 Streaming responses (method already implemented)
* 🎤 Voice input (speech-to-text)
* 🌐 Multi-language support
* 📊 Advanced analytics dashboard
* 🔌 Plugin system for extensions

---

## 📖 Learning Outcomes

By studying this project, you'll learn:

1. **OOP Principles**
   * Class design and architecture
   * Encapsulation and abstraction
   * Separation of concerns
2. **API Integration**
   * Working with external APIs
   * Error handling and rate limiting
   * Secure credential management
3. **UI Development**
   * Streamlit framework
   * Interactive web applications
   * User experience design
4. **Software Engineering**
   * Project structure
   * Documentation
   * Version control best practices

---

## 🤝 Contributing

Contributions are welcome! Areas for improvement:

* Additional assistant roles
* Enhanced error handling
* Performance optimizations
* UI/UX improvements
* Testing suite

---

## 📝 License

This project is created for educational purposes.

---

## 👨‍💻 Author

Designed and developed by Nazmul Islam to illustrate robust object-oriented programming principles alongside modern AI integration.

---

## 🙏 Acknowledgments

* Google Gemini API for AI capabilities
* Streamlit for the amazing UI framework
* Python community for excellent libraries

---

## 📞 Support

For issues or questions:

1. Check the troubleshooting section
2. Review the code documentation
3. Verify your environment setup
4. Check API key validity

---

**Happy Coding! 🚀**
