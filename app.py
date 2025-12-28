import streamlit as st
import sys
from pathlib import Path

# Add project root to path
sys.path.append(str(Path(__file__).parent))

from jarvis.assistant import JarvisAssistant
from jarvis.gemini_engine import GeminiEngine
from jarvis.prompt_controller import PromptController
from jarvis.memory import Memory
from config.settings import Settings

# Page configuration
st.set_page_config(
    page_title="JARVIS AI Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for JARVIS theme
st.markdown("""
    <style>
    .main {
        background-color: #0a0e27;
    }
    .stChatMessage {
        background-color: #E0E8FF;
        border-radius: 10px;
        padding: 10px;
        margin: 5px 0;
    }
    h1 {
        color: #00d9ff;
        text-align: center;
        font-family: 'Courier New', monospace;
    }
    .sidebar .sidebar-content {
        background-color: #0f1525;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize session state
if 'jarvis' not in st.session_state:
    try:
        settings = Settings()
        api_key = settings.load_api_key()
        
        engine = GeminiEngine(api_key)
        prompt_controller = PromptController()
        memory = Memory()
        
        st.session_state.jarvis = JarvisAssistant(engine, prompt_controller, memory)
        st.session_state.messages = []
    except Exception as e:
        st.error(f"⚠️ Initialization Error: {str(e)}")
        st.info("Please ensure your .env file contains a valid GEMINI_API_KEY")
        st.stop()

# Header
st.markdown("<h1>🤖 JARVIS – My Personal AI Assistant</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #00d9ff;'>Powered by Gemini AI | Built with OOP Principles</p>", unsafe_allow_html=True)
st.divider()

# Sidebar
with st.sidebar:
    st.header("⚙️ Control Panel")
    
    # Assistant role selection
    role = st.selectbox(
        "Select Assistant Role:",
        ["General Assistant", "Tutor", "Coding Assistant", "Career Mentor"],
        key="role"
    )
    
    st.session_state.jarvis.prompt_controller.set_role(role)
    
    st.divider()
    
    # Memory controls
    st.subheader("💾 Memory Management")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🗑️ Clear Memory", use_container_width=True):
            st.session_state.jarvis.memory.clear()
            st.session_state.messages = []
            st.success("Memory cleared!")
            st.rerun()
    
    with col2:
        if st.button("💾 Save Chat", use_container_width=True):
            st.session_state.jarvis.memory.save()
            st.success("Chat saved!")
    
    # Display conversation count
    history = st.session_state.jarvis.memory.get_history()
    st.metric("Total Messages", len(history))
    
    st.divider()
    
    # Info section
    st.subheader("ℹ️ About JARVIS")
    st.info("""
    **Features:**
    - 💬 Natural conversation
    - 🧠 Context-aware responses
    - 📚 Multiple roles (Tutor, Coder, Mentor)
    - 💾 Persistent memory
    - 🔒 Secure API handling
    
    **Current Role:** """ + role + """
    """)
    
    st.divider()
    
    # Export chat
    if st.button("📥 Export Chat", use_container_width=True):
        chat_history = st.session_state.jarvis.memory.export_chat()
        st.download_button(
            label="Download Chat History",
            data=chat_history,
            file_name="jarvis_chat_history.txt",
            mime="text/plain",
            use_container_width=True
        )

# Main chat interface
chat_container = st.container()

with chat_container:
    # Display greeting if no messages
    # Display greeting if no messages
    if not st.session_state.messages:
        greeting = st.session_state.jarvis.greet()
        st.session_state.messages.append({"role": "assistant", "content": greeting})
    
    # Display chat history
    for message in st.session_state.messages:
        avatar = "🤖" if message["role"] == "assistant" else "👤"
        with st.chat_message(message["role"], avatar=avatar):
            st.markdown(message["content"])

# Chat input
if user_input := st.chat_input("Ask JARVIS anything..."):
    # Display user message
    with st.chat_message("user", avatar="👤"):
        st.markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    # Get JARVIS response
    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("JARVIS is thinking..."):
            try:
                response = st.session_state.jarvis.respond(user_input)
                st.markdown(response)
                st.session_state.messages.append({"role": "assistant", "content": response})
            except Exception as e:
                error_msg = f"⚠️ Error: {str(e)}"
                st.error(error_msg)
                st.session_state.messages.append({"role": "assistant", "content": error_msg})

# Footer
st.divider()
st.markdown("""
<p style='text-align: center; color: #666; font-size: 12px;'>
Built with ❤️ using Streamlit & Gemini API | OOP Design Pattern
</p>
""", unsafe_allow_html=True)