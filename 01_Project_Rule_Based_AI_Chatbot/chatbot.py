# Rule Based AI Chatbot

# AI Responces
responses = {
    "hello": "Hey! How can I help you today?",
    "hi": "Hello there!",
    "how are you": "Doing great, ready to chat!",
    "what is your name": "I'm a Rule-Based AI Chatbot.",
    "who created you": "I was created by Mehdi",
    "help": "Ask me general facts, greetings, or basic concepts!",
    "what is ai": "AI is machines simulating human intelligence.",
    "what is python": "A high-level programming language known for simplicity.",
    "what is 2+2": "That's 4. Easy math!",
    "sky color": "The sky looks blue due to Rayleigh scattering of light.",
    "capital of france": "Paris.",
    "what is gravity": "A force that pulls objects toward Earth's center.",
    "thank you": "You're welcome!",
    "thanks": "No problem at all!",
    "bye": "Goodbye! Have a great day."
}

# Welcome
print('\n')
print("--------------------------------")
print("Welcome to Rule Based AI Chatbot")
print("--------------------------------")


# Getting User Input
def get_user_input():
    print('\n')
    raw_input = input("You: ")
    cleaned_input = raw_input.lower().strip()
    return cleaned_input

# Continous loop until user wants to leave
while True:
    user_input = get_user_input()
    if user_input == "exit" or user_input == "bye":
        break
    reply = responses.get(user_input,"I do not understand")
    print('\n')
    print(f"AI: {reply}")
