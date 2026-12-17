
# ==================================================
# PROJECT 12: SIMPLE RULE-BASED CHATBOT
# ==================================================

import string


# MODULE 1: WELCOME INTERFACE

print("=" * 45)
print("          WELCOME TO PYTHON CHATBOT")
print("=" * 45)

name = input("Hello! What is your name? ").strip()

if not name:
    name = "Guest"

print(f"\nNice to meet you, {name}!")
print("I am your Simple Python Chatbot.")
print("You can ask me questions about Python.")
print("\nType 'bye', 'exit', or 'quit' to end the conversation.")


# MODULE 2: FAQ SYSTEM USING DICTIONARY

faq = {
    "what is python":
        "Python is a high-level programming language.",

    "who developed python":
        "Python was developed by Guido van Rossum.",

    "what is a variable":
        "A variable is used to store data in a program.",

    "what is a programming language":
        "A programming language is used to give instructions to a computer.",

    "what is cse":
        "CSE stands for Computer Science and Engineering."
}


# MODULE 3: CONTINUOUS CONVERSATION

print("\nChatbot: You can start chatting with me now!")

while True:

    user_message = input("\nYou: ").lower().strip()
    user_message = user_message.translate(
        str.maketrans("", "", string.punctuation)
    )
    if not user_message:
        print("Chatbot: Please enter something.")
        continue
    if user_message in ["bye", "exit", "quit"]:
        print(f"Chatbot: Goodbye, {name}! Have a nice day!")
        break
    elif user_message in faq:
        print("Chatbot:", faq[user_message])
    elif any(word in user_message.split()
             for word in ["hello", "hi", "hey"]):
        print("Chatbot: Hello! How can I help you?")
    elif "how are you" in user_message:
        print("Chatbot: I am doing great! Thanks for asking.")
    elif "python" in user_message:
        print("Chatbot: Python is a powerful and easy-to-learn programming language.")
    elif "programming" in user_message:
        print("Chatbot: Programming means writing instructions for computers.")
    elif "thank" in user_message:
        print("Chatbot: You're welcome!")
    else:
        print("Chatbot: Sorry, I don't understand. Can you ask something else?")
