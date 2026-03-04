def get_response(user_input):
    user_input = user_input.lower().strip()

    if user_input in ["hello", "hi", "hey"]:
        return "Hi! How can I help you today?"

    elif user_input in ["how are you", "how are you?"]:
        return "I'm fine, thanks! How about you?"

    elif user_input in ["what is your name", "who are you"]:
        return "I am a simple rule-based Python chatbot."

    elif user_input in ["bye", "goodbye", "exit"]:
        return "Goodbye! Have a great day!"

    else:
        return "Sorry, I don't understand that. Please try something else."


def chatbot():
    print("===== Simple Python Chatbot =====")
    print("Type 'bye' or 'exit' to end the conversation.\n")

    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print("Bot:", response)

        if user_input.lower() in ["bye", "exit", "goodbye"]:
            break


if __name__ == "__main__":
    chatbot()