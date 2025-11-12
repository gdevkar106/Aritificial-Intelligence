import nltk
import datetime
from nltk.chat.util import Chat, reflections

# Extended reflections for more natural conversations
reflections.update({
    "i am": "you are",
    "i was": "you were",
    "i": "you",
    "i'm": "you are",
    "my": "your",
    "you": "me",
    "me": "you"
})

# Variable to store user name
user_name = ""

# Chat patterns
pairs = [
    [
        r"my name is (.*)",
        ["Nice to meet you %1! How can I assist you today?", "Hello %1!"]
    ],
    [
        r"hi|hello|hey",
        ["Hello!", "Hey there!", "Hi! How can I help you?"]
    ],
    [
        r"how are you ?",
        ["I'm just a bunch of Python code, but I'm running fine!", "Doing great!"]
    ],
    [
        r"what is your name ?",
        ["I’m RuleBot, your virtual assistant."]
    ],
    [
        r"who created you ?",
        ["I was coded by a smart engineer using Python and NLTK."]
    ],
    [
        r"what time is it ?",
        [f"The current time is {datetime.datetime.now().strftime('%I:%M %p')}."]
    ],
    [
        r"what can you do ?",
        ["I can chat with you, tell the time, and answer basic queries. I'm still learning!"]
    ],
    [
        r"i need (.*)",
        ["Why do you need %1?", "Would getting %1 help you achieve your goal?"]
    ],
    [
        r"i feel (.*)",
        ["Why do you feel %1?", "What makes you feel %1?", "Feelings are valid. Want to talk about it?"]
    ],
    [
        r"(.*) sad|depressed|down",
        ["I'm sorry to hear that. Talking to someone helps. Want to share more?"]
    ],
    [
        r"(.*) thank you(.*)",
        ["You're welcome!", "Glad to help!", "Anytime!"]
    ],
    [
        r"(bye|quit|exit)",
        ["Goodbye! Take care!", "See you later!", "Bye! It was great chatting with you."]
    ],
    [
        r"(.*)",
        ["That's interesting. Tell me more.", "Hmm, could you clarify that?", "Let's explore that further."]
    ]
]

# Chatbot wrapper with custom greeting
def chatbot():
    global user_name
    print("RuleBot: Hi there! I'm RuleBot, your Python-powered chatbot.")
    user_name = input("Before we start, what's your name? ➤ ")
    print(f"\nNice to meet you, {user_name}! Type 'bye' or 'quit' anytime to exit.\n")

    chat = Chat(pairs, reflections)
    chat.converse()

# Run the bot
if __name__ == "__main__":
    chatbot()
