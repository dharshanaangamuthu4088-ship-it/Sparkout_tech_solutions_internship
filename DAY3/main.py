import os
from dotenv import load_dotenv

from chatbot import FriendlyChatBot
from student_analysis import analyze_students


def main() -> None:

    load_dotenv()

    bot_name = os.getenv("BOT_NAME", "GREETZY AI")

    bot = FriendlyChatBot(bot_name)

    print(bot)
    print("\nWelcome to GREETZY AI!")
    print("Type 'bye' to exit.\n")

    bot.load_history()

    while True:

        user_input = input("You: ").strip()

        if not user_input:
            print("Please enter a message.")
            continue

        reply = bot.get_reply(user_input)

        bot.add_message("user", user_input)
        bot.add_message("bot", reply)

        print(f"{bot.bot_name}: {reply}")

        if user_input.lower() == "bye":
            break

    bot.save_history()

    print("\n===== CONVERSATION HISTORY =====")

    for message in bot.conversation_history:
        print(f"{message['role'].capitalize()}: {message['content']}")

    print("\n===== STUDENT SUMMARY =====")

    analyze_students()


if __name__ == "__main__":
    main()