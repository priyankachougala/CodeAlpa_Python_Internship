
# CodeAlpha Internship - Task 3
# Basic Chatbot

def chatbot():
    print("================================")
    print("       WELCOME TO CHATBOT")
    print("================================")
    print("Chatbot: Hello! How can I help you?")
    print("Type 'bye' to exit.")

    while True:
        user = input("\nYou: ").lower().strip()

        if user == "hello" or user == "hi":
            print("Chatbot: Hi! Nice to meet you.")

        elif user == "how are you":
            print("Chatbot: I'm fine, thanks! How are you?")

        elif user == "what is your name":
            print("Chatbot: I am a Python Chatbot.")

        elif user == "what can you do":
            print("Chatbot: I can answer simple questions.")

        elif user == "thank you" or user == "thanks":
            print("Chatbot: You're welcome!")

        elif user == "bye":
            print("Chatbot: Goodbye! Have a nice day!")
            break

        else:
            print("Chatbot: Sorry, I don't understand.")

# Start chatbot
chatbot()
