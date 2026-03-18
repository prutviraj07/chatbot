
def run_chatbot():
    print("🤖 Chatbot is online! (type 'exit' to quit)\n")

    while True:
        
        message = input("You: ").strip().lower()
        
        if message == "exit":
            print("Bot: See you later! 👋")
            break

        
        if "hello" in message or "hi" in message:
            print("Bot: Hello! How can I help you?")
        elif "how are you" in message:
            print("Bot: I'm just a bot, but I'm doing well. Thanks for asking!")
        elif "name" in message:
            print("Bot: My name is PyBot, your friendly assistant.")
        elif "thanks" in message or "thank you" in message:
            print("Bot: Anytime! 😊")
        else:
            print("Bot: Hmm, I don’t have a reply for that yet.")

if __name__ == "__main__":
    run_chatbot()
