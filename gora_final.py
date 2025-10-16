def get_response(user_input):
    user_input = user_input.lower()

    greetings = ['hi', 'hello', 'hey']
    name_queries = ['your name', 'who are you']
    feelings = ['how are you', 'how do you do']
    help_queries = ['help', 'support', 'assist']
    farewell = ['bye', 'goodbye', 'see you']

    if any(word in user_input for word in greetings):
        return "Hello! How can I help you today?"

    elif any(word in user_input for word in name_queries):
        return "I'm PyBot, your simple Python chatbot."

    elif any(word in user_input for word in feelings):
        return "I'm doing well, thank you! How can I assist you today?"

    elif any(word in user_input for word in help_queries):
        return "Of course! You can ask me about Python or just chat with me."

    elif any(word in user_input for word in farewell):
        return "Goodbye! Have a great day."

    else:
        return "Hmm... I'm not sure I understand. Could you ask that in a different way?"

def chatbot():
    print("PyBot: Hello! I'm PyBot, i am your simple chatbot companion. Type 'bye' anytime to exit. \n")

    while True:
        user_input = input("You: ")

        if user_input.lower() in ['bye', 'exit', 'quit']:
            print("PyBot: Goodbye! Have a nice day.")
            break

        response = get_response(user_input)
        print("PyBot:", response)


chatbot()
