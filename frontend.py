import streamlit as st
import backend as demo

# Page configuration
st.set_page_config(
    page_title="BEPEC Gemini Chatbot",
    page_icon="📌",
    layout="centered"
)

# Title
st.title("📌 BEPEC Memory Chatbot")
st.caption("Powered by Google Gemini + LangChain")

# Sidebar
with st.sidebar:

    st.header("Controls")

    # Clear chat button
    if st.button("Clear Conversation", use_container_width=True):

        st.session_state.memory = demo.demo_memory()
        st.session_state.chat_history = []

        st.rerun()

    st.divider()

    st.markdown(
        """
### About this bot

- Uses summary-buffer memory
- Remembers full session context
- Model: `gemini-2.5-flash`
"""
    )

# Initialize memory
if "memory" not in st.session_state:

    st.session_state.memory = demo.demo_memory()

# Initialize chat history
if "chat_history" not in st.session_state:

    st.session_state.chat_history = []

# Display old messages
for message in st.session_state.chat_history:

    with st.chat_message(message["role"]):

        st.markdown(message["text"])

# User input
input_text = st.chat_input("Ask me anything...")

if input_text:

    # Show user message
    with st.chat_message("user"):

        st.markdown(input_text)

    st.session_state.chat_history.append(
        {
            "role": "user",
            "text": input_text
        }
    )

    # Generate response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            response, updated_memory = demo.demo_conversation(
                input_text=input_text,
                memory=st.session_state.memory
            )

        st.markdown(response)

    # Save memory
    st.session_state.memory = updated_memory

    # Save assistant response
    st.session_state.chat_history.append(
        {
            "role": "assistant",
            "text": response
        }
    )