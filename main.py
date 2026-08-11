# ---------------------------------------------
# CodeAlpha Python Internship
# Project: Basic Chatbot
# Author: Abdullah Riaz
# ---------------------------------------------

# Display welcome message
print("=" * 10, "Welcome to the Chatbot", "=" * 10)

# Keep the chatbot running until the user exits
while True:

    # Get user input and convert it to lowercase
    # and remove unnecessary spaces
    user_input = input("You: ").lower().strip()

    # Check if the user wants to exit the chatbot
    if user_input in ["exit", "quit", "bye"]:
        print("Chatbot: Goodbye! Have a great day!")
        break

    # Respond to a greeting
    elif user_input in ["hello", "hi", "hey"]:
        print("Chatbot: Hello! How can I help you?")

    # Respond to a question about its condition
    elif user_input == "how are you":
        print("Chatbot: I'm doing great! How about you?")

    # Respond to the chatbot's name
    elif user_input in ["what is your name", "what's your name"]:
        print("Chatbot: I'm a basic Python chatbot.")

    # Respond to a question about its purpose
    elif user_input in ["what can you do", "help"]:
        print("Chatbot: I can respond to basic questions and conversations.")

    # Respond to a thank-you message
    elif user_input in ["thank you", "thanks"]:
        print("Chatbot: You're welcome!")

    # Respond to a good morning message
    elif user_input == "good morning":
        print("Chatbot: Good morning! I hope you have a great day.")

    # Respond to a good night message
    elif user_input == "good night":
        print("Chatbot: Good night! Sleep well.")

    # Default response for unknown input
    else:
        print("Chatbot: I'm sorry, I didn't understand that. Can you please rephrase?")