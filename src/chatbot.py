
def get_response(user_message):
    message = user_message.lower().strip()

    if message == "hello" or message == "hi":
        return "Hi! How can I help you?"

    elif message == "how are you":
        return "I'm fine, thanks! How about you?"

    elif message == "what is your name":
        return "I am a simple Python chatbot."

    elif message == "what can you do":
        return "I can answer simple messages and have a basic conversation."

    elif message == "good morning":
        return "Good morning! Have a nice day."

    elif message == "good evening":
        return "Good evening! How can I help you?"

    elif message == "thank you" or message == "thanks":
        return "You're welcome!"

    elif message == "bye" or message == "goodbye":
        return "Goodbye! Have a nice day!"

    else:
        return "Sorry, I don't understand that message."
