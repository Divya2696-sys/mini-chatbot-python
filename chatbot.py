def chatbot():
    print("🤖 Chatbot: Hello! Type 'exit' to stop.")

    while True:
        user_input = input("You: ").lower()

        if user_input == "hello":
            print("Bot: Hi there!")
        elif user_input == "how are you":
            print("Bot: I'm just a bot, but I'm doing great!")
        elif user_input == "bye":
            print("Bot: Goodbye!")
            break
        elif user_input == "exit":
            print("Bot: Chat ended.")
            break
        else:
            print("Bot: I don't understand that.")

chatbot()