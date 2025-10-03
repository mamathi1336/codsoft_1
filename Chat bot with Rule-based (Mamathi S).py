import datetime
import random

def chatbot():
    print("Hello! I'm your friendly chatbot. Type 'exit' anytime to quit.")

    greetings = ["Hello there!", "Hi! Nice to see you!", "Hey! How's it going?"]
    farewells = ["Goodbye! Have a wonderful day.", "See you later!", "Bye! Take care!"]
    jokes = [
        "Why don’t skeletons fight each other? Because they don’t have the guts!",
        "Why did the computer go to the doctor? Because it caught a virus!",
        "Why did the math book look sad? Because it had too many problems.",
        "Why can’t your nose be 12 inches long? Because then it would be a foot!"
    ]
    feelings = ["I'm glad to hear that!", "That's great!", "Good to know!"]

    while True:
        user_input = input("You: ").strip().lower()

        if user_input in ["exit", "quit", "bye"]:
            print("Chatbot:", random.choice(farewells))
            break

        elif any(word in user_input for word in ["hello", "hi", "hey"]):
            print("Chatbot:", random.choice(greetings))

        elif "how are you" in user_input:
            print("Chatbot: I'm just a program, but I'm feeling energetic!")

        elif "your name" in user_input:
            print("Chatbot: I'm a rule-based chatbot created for chatting with you.")

        elif "help" in user_input:
            print("Chatbot: You can ask me about time, date, jokes, the weather, or just chat!")

        elif any(word in user_input for word in ["thank you", "thanks"]):
            print("Chatbot: You're welcome! Always happy to help.")

        elif "time" in user_input:
            now = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"Chatbot: The current time is {now}.")

        elif "date" in user_input or "day" in user_input:
            today = datetime.datetime.now().strftime("%A, %B %d, %Y")
            print(f"Chatbot: Today is {today}.")

        elif "joke" in user_input:
            print("Chatbot:", random.choice(jokes))

        elif "weather" in user_input:
            print("Chatbot: I can't check live weather yet, but I hope it's nice where you are!")

        elif any(word in user_input for word in ["who made you", "creator"]):
            print("Chatbot: I was created by Mamathi S.")

        elif any(word in user_input for word in ["fine", "good", "great", "well"]):
            print("Chatbot:", random.choice(feelings))

        else:
            print("Chatbot: I'm not sure how to respond to that. Try asking about time, date, or jokes!")

if __name__ == "__main__":
    chatbot()
