
from db import get_all_chats

chats = get_all_chats()

print("Total conversations:", len(chats))

for chat in chats:
    print("\nID:", chat["id"])
    print("Question:", chat["question"])
    print("Answer:", chat["answer"])
    print("Sources:", chat["sources"])
    print("Created At:", chat["created_at"])
