print("Hello! I am ChatBot. Type 'bye' to exit.")

while True:
    user_input = input("You: ").strip().lower()
    
    if user_input in ["hi", "hello", "hey"]:
        print("Bot: Hello! How can I help you today?")
    
    elif "how are you" in user_input:
        print("Bot: I'm doing great! Thanks for asking.")
    
    elif "your name" in user_input:
        print("Bot: I am your friendly chatbot!")
    
    elif "help" in user_input:
        print("Bot: I can answer basic questions. Try asking about my name, how I am, or just say hi.")
    
    elif user_input in ["bye", "exit", "quit"]:
        print("Bot: Goodbye! Have a great day!")
        break
    
    else:
        print("Bot: I'm sorry, I don't understand that.")
