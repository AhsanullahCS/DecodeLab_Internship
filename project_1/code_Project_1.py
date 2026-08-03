
print("=" * 50)
print("       Welcome to Rule-Based AI Chatbot")
print("       Type 'help' to see available commands.")
print("       Type 'bye' or 'exit' to quit.")
print("=" * 50)

# Knowledge Base (Dictionary)

responses = {
    "hello": "Hello! Nice to meet you.",
    "hi": "Hi! How can I help you?",
    "hey": "Hey! Welcome.",
    "good morning": "Good Morning! Have a wonderful day.",
    "good afternoon": "Good Afternoon!",
    "good evening": "Good Evening!",
    "how are you": "I'm doing great! Thanks for asking.",
    "your name": "I am AI.",
    "who are you": "I am a simple Rule-Based AI Chatbot.",
    "python": "Python is a popular programming language used in AI, ML, Web Development, and Data Science.",
    "ai": "Artificial Intelligence enables machines to perform tasks that normally require human intelligence.",
    "internship": "An internship helps you gain practical skills and industry experience.",
    "thank you": "You're welcome!",
    "thanks": "Happy to help!",

    "help": """
The Available Commands are:
- hello
- hi
- hey
- good morning
- good afternoon
- good evening
- how are you
- your name
- who are you
- python
- ai
- internship
- thank you
- thanks
- bye
- exit
""" 
}

if __name__ == '__main__':
    while True:
        usermeassage = input("\nYou : ").strip().lower()    # This is Input Sanitization

        if usermeassage in ["bye", "exit", "quit"]:
            print("Bot : Goodbye! Have a great day.")
            break

        elif usermeassage in responses:
            print("Bot :", responses[usermeassage])

        else:
            print("Bot : Sorry, I don't understand that.")
            print("Bot : Type 'help' to see available commands.")