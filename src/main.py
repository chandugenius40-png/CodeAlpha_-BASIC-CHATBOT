
from src.chatbot import get_response


def start_chatbot():
    print("--------------------------------")
    print("       BASIC CHATBOT")
    print("--------------------------------")
    print("Chatbot: Hello! Welcome to my chatbot.")
    print("Chatbot: Type 'bye' to end the conversation.")
    print()

    while True:
        user_message = input("You: ")

        if user_message.lower().strip() in ["bye", "goodbye"]:
            print("Chatbot:", get_response(user_message))
            break

        response = get_response(user_message)
        print("Chatbot:", response)


if __name__ == "__main__":
    start_chatbot()
