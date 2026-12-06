
def get_reply(user_message: str) -> str:

    message = user_message.lower().strip()

    if message in ["hi", "hello", "hey"]:
        return "Hello! How can I help you?"

    elif "your name" in message:
        return "I am GREETZY AI."

    elif "how are you" in message:
        return "I am doing great! Thank you."

    elif "bye" in message:
        return "Goodbye! Have a nice day."

    elif "help" in message:
        return "Sure! Tell me what you need help with."

    else:
        return "Sorry, I don't understand. Can you ask something else?"
