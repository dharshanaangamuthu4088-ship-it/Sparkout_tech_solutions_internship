print("Heyy nice to meet you! It's \"GREETZY AI\" your friendly chatbot. How can I assist you today?")
reply = {
    "hello": "Hello! How are you doing today?",
    "hi": "Hi there! How can I help you?",
    "what is your name?": "I'm \"GREETZY AI\", your friendly chatbot!",
    "good morning": "Good morning! How can I assist you today?",
    "good afternoon": "Good afternoon! How can I assist you today?",
    "good evening": "Good evening! How can I assist you today?",
    "im good": "That's great to hear! How can I assist you today?",
    "fine": "That's great to hear! How can I assist you today?",
    "doing good": "That's great to hear! How can I assist you today?",
    "what can you do?": "I can assist you with various tasks and answer your questions.",
    "thank you": "You're welcome! If you have any more questions, feel free to ask.",
    "guide me": "Sure! I can provide guidance on various topics. What do you need help with?"
}

store_conversation = []
while True:
    user = input("You: ").strip().lower()
    if user in ["exit", "quit", "bye", "goodbye", "see you"]:
        bot_reply = "Goodbye! Have a great day!"
        print("GREETZY AI:", bot_reply)
        store_conversation.append({"role": "user", "content": user})
        store_conversation.append({"role": "bot", "content": bot_reply})
        break

    elif user in reply:
        bot_reply = reply[user]
        print("GREETZY AI:", bot_reply)

    else:
        bot_reply = "I'm sorry, I don't understand that. Can you please rephrase?"
        print("GREETZY AI:", bot_reply)

    store_conversation.append({"role": "user", "content": user})
    store_conversation.append({"role": "bot", "content": bot_reply})

print("\n CONVERSATION HISTORY ")

for msg in store_conversation:
    print(msg["role"], ":", msg["content"])
