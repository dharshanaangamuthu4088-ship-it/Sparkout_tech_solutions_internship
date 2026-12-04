import json
from pathlib import Path


class Chatbot:

    def __init__(self, bot_name: str):
        self.bot_name = bot_name

        self.conversation_history: list[dict[str, str]] = []

        self.responses = {
            "hello": "Hello! How can I assist you today?",
            "name": f"My name is {self.bot_name}.",
            "how are you": "I'm just a bot, but I'm functioning as expected!",
            "bye": "Goodbye! Have a great day!"
        }

    def add_message(self, role: str, content: str) -> None:
        self.conversation_history.append({
            "role": role,
            "content": content
        })

    def get_reply(self, user_input: str) -> str:
        user_input = user_input.lower().strip()

        for keyword in self.responses:
            if keyword in user_input:
                return self.responses[keyword]

        return "I'm sorry, I don't understand that."

    def save_history(self) -> None:
        file_path = Path(__file__).parent / "chat_history.json"

        with open(file_path, "w") as file:
            json.dump(self.conversation_history, file, indent=4)

        print("Chat history saved successfully!")

    def load_history(self) -> None:
        file_path = Path(__file__).parent / "chat_history.json"

        try:
            with open(file_path, "r") as file:
                self.conversation_history = json.load(file)

            print("Previous chat history loaded!")

        except FileNotFoundError:
            print("No previous chat history found.")
            self.conversation_history = []

        except json.JSONDecodeError:
            print("Chat history file is invalid.")
            self.conversation_history = []

    def __str__(self) -> str:
        return f"Chatbot Name: {self.bot_name}"


class FriendlyChatBot(Chatbot):

    def __init__(self, bot_name: str):
        super().__init__(bot_name)

    def get_reply(self, user_input: str) -> str:
        user_input = user_input.lower().strip()

        if "joke" in user_input:
            return "Why did the programmer quit his job? Because he didn't get arrays!"

        return super().get_reply(user_input)