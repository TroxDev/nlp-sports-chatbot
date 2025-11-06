# main.py

from chatbot import Chatbot

# Create an instance of the chatbot, pointing to our intents file
sports_bot = Chatbot('intents.json')

print("Sportsbot is ready! Type 'quit' to exit.")

while True:
    # Get user input
    user_input = input("You: ").strip()

    # Check for exit condition
    if user_input.lower() == 'quit':
        print("Bot: Goodbye!")
        break
    
    # Get a response from the chatbot and print it
    response = sports_bot.get_response(user_input)
    print("Bot:", response)