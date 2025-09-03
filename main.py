
# main.py
# A very simple rule-based chatbot using dictionary mapping

def normalize(text: str) -> str:
    """Lowercase, trim spaces, and remove simple punctuation to make matching easier."""
    text = text.strip().lower()
    cleaned = []
    for ch in text:
        if ch.isalnum() or ch.isspace():
            cleaned.append(ch)
    return "".join(cleaned)

# ✅ Dictionary mapping user messages to replies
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
    """Look up the message in the dictionary, or give a default reply."""
    msg = normalize(user_input)
    return RESPONSES.get(msg, "Sorry, I didn't understand that. Type 'help' for options.")

def chat_loop():
    print("Chatbot 🤖: Hello! Type 'help' for options, 'bye' to exit.")
    while True:
        user = input("You: ")
        response = get_response(user)
        print(f"Chatbot 🤖: {response}")
        if normalize(user) in ("bye", "goodbye", "see you"):
            break

if __name__ == "__main__":
    chat_loop()
