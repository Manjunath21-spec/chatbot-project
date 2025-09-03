import streamlit as st

# --- Chatbot logic ---
def normalize(text: str) -> str:
    text = text.strip().lower()
    cleaned = []
    for ch in text:
        if ch.isalnum() or ch.isspace():
            cleaned.append(ch)
    return "".join(cleaned)

RESPONSES = {
    "hi": "Hi!",
    "hello": "Hi!",
    "hey": "Hi!",
    "how are you": "I'm fine, thanks!",
    "how are you doing": "I'm fine, thanks!",
    "how r u": "I'm fine, thanks!",
    "bye": "Goodbye!",
    "goodbye": "Goodbye!",
    "see you": "Goodbye!",
    "help": "Try: 'hello', 'how are you', or 'bye'.",
    "thanks": "You're welcome!",
    "thank you": "You're welcome!"
}

def get_response(user_input: str) -> str:
    msg = normalize(user_input)
    return RESPONSES.get(msg, "Sorry, I didn't understand that. Type 'help' for options.")


# --- Streamlit UI ---
st.set_page_config(page_title="Basic Chatbot", page_icon="🤖")
st.title("🤖 Basic Rule-Based Chatbot")

# Inject CSS for chat bubbles
st.markdown(
    """
    <style>
    .chat-bubble {
        padding: 10px 15px;
        border-radius: 15px;
        margin: 5px;
        max-width: 70%;
        display: inline-block;
        font-size: 16px;
    }
    .user {
        background-color: #DCF8C6;
        margin-left: auto;
        text-align: right;
    }
    .bot {
        background-color: #F1F0F0;
        margin-right: auto;
        text-align: left;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Keep chat history
if "history" not in st.session_state:
    st.session_state.history = []

# --- Input box with ENTER to send ---
user_input = st.chat_input("Type a message...")  # ✅ NEW

if user_input:  # Triggered when you press Enter
    bot_reply = get_response(user_input)
    st.session_state.history.append(("You", user_input))
    st.session_state.history.append(("Bot", bot_reply))

# Display chat history as bubbles
for role, text in st.session_state.history:
    if role == "You":
        st.markdown(f"<div class='chat-bubble user'>🧑 {text}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='chat-bubble bot'>🤖 {text}</div>", unsafe_allow_html=True)
