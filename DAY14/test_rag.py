from services.rag_service import ask_question


questions = [
    "Which document should students bring to enter the examination hall?",
    "What is the salary of the college principal?"
]


for question in questions:

    print("\n" + "=" * 50)

    print("Question:", question)

    result = ask_question(question)

    print("\nAnswer:")
    print(result["answer"])

    print("\nSources:")

    if result["sources"]:
        for source in result["sources"]:
            print("-", source)
    else:
        print("No sources found.")