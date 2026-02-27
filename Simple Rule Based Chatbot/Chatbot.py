import datetime
import re
import pyttsx3

engine = pyttsx3.init('sapi5')
engine.setProperty('rate', 170)
engine.setProperty('volume', 1)

def speak(text):
    engine.say(text)
    engine.runAndWait()
    engine.stop()


print("🤖 Smart Rule-Based Chatbot")
print("Type 'exit' to quit\n")

speak("Hello! I am your chatbot. How can I help you?")

# -------- Knowledge Base --------
knowledge_base = {
    "python": "Python is a high-level programming language known for its simple syntax and readability. It is widely used in web development, artificial intelligence, data science, and automation.",

    "artificial intelligence": "Artificial Intelligence is a field of computer science that focuses on building systems capable of performing tasks that normally require human intelligence, such as learning and reasoning.",

    "machine learning": "Machine learning is a branch of artificial intelligence that allows computers to learn from data and improve their performance without being explicitly programmed.",

    "chatbot": "A chatbot is a software program designed to simulate conversation with users and provide responses based on rules or artificial intelligence.",

    "algorithm": "An algorithm is a step-by-step procedure designed to solve a problem or complete a task efficiently.",

    "database": "A database is an organized collection of data that can be stored, accessed, and managed electronically.",

    "cybersecurity": "Cybersecurity is the practice of protecting systems, networks, and data from cyber threats, attacks, or unauthorized access.",

    "cloud computing": "Cloud computing is a technology that allows users to access computing services such as storage and servers over the internet.",

    "git": "Git is a version control system used by developers to track code changes, collaborate with others, and manage project versions.",

    "programming": "Programming is the process of writing instructions for computers using programming languages to perform specific tasks."
}

#  Synonyms
synonyms = {
    "ai": "artificial intelligence",
    "ml": "machine learning",
    "db": "database"
}

#  Intents 
greetings = ["hello", "hi", "hey","hii"]
help_words = ["help", "assist", "support"]
small_talk = ["how are you", "whats up", "how is it going"]

# Clean Text 
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    return text

# Knowledge Matching 
def get_knowledge_response(user_input):

    # check synonyms first
    for short, full in synonyms.items():
        if short in user_input:
            return knowledge_base[full]

    # keyword match
    for key in knowledge_base:
        if key in user_input:
            return knowledge_base[key]

    return None


# Chat Loop 
while True:

    user_input = input("You: ")
    clean_input = clean_text(user_input)

    if clean_input == "exit":
        print("Bot: Goodbye! Have a great day 😊")
        speak("Goodbye! Have a great day")
        break

    response = None

    # Greeting
    if any(word in clean_input.split() for word in greetings):
        response = "Hello! How can I assist you today?"

    # Help
    elif any(word in clean_input.split() for word in help_words):
        response = "I can explain topics like Python, artificial intelligence, machine learning, databases, cybersecurity, and more. Just ask your question."

    # Small Talk
    elif any(phrase in clean_input for phrase in small_talk):
        response = "I'm functioning perfectly and ready to help you."

    # Knowledge base
    else:
        response = get_knowledge_response(clean_input)

    # Default
    if not response:
        response = "I'm not sure about that yet, but I'm still learning. Try asking a different technical question."

    # Print + Speak
    print("Bot:", response)
    speak(str(response))

    # -------- Logging --------
    with open("chat_log.txt", "a", encoding="utf-8") as log:
        time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log.write(f"[{time}] You: {user_input}\n")
        log.write(f"[{time}] Bot: {response}\n")