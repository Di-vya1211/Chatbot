import random

# Predefined responses
responses = {
    "hello": ["Hi! How can I help you?", "Hello! How can I help you today?", "Hey there! How can I help you today?"],
    "how are you": ["I am fine, thank you!", "Doing great! How about you?"],
    "fine": ["Glad to hear that!", "That's great!"],
    "what is your name": ["I am DivyaBot.", "Call me DivyaBot!"],
    "what can you do": ["I can chat with you and play a simple game!"],
    "what is the time": ["I don't have a watch, but you can check your device!"],
    "who created you": ["I was created by Divya."],
    "what is python": ["Python is a programming language that lets you work quickly and integrate systems more effectively."],
    "what is ai": ["AI stands for Artificial Intelligence, which is the simulation of human intelligence in machines."],
    "tell me a joke": ["Why did the scarecrow win an award? Because he was outstanding in his field!"],
    "bye": ["Goodbye!", "See you later!"],
    "play game": ["Sure! Let's play a number guessing game."]
}

def play_game():
    print("DivyaBot: I am thinking of a number between 1 and 10.")
    number = random.randint(1, 10)
    attempts = 3
    while attempts > 0:
        guess = input("Your guess: ")
        if not guess.isdigit():
            print("Please enter a number.")
            continue
        guess = int(guess)
        if guess == number:
            print("DivyaBot: Congratulations! You guessed it right!")
            return
        elif guess < number:
            print("DivyaBot: Too low!")
        else:
            print("DivyaBot: Too high!")
        attempts -= 1
    print(f"DivyaBot: Sorry! The number was {number}.")

def chatbot():
    print("DivyaBot: Hello! Type 'bye' to exit or 'play game' to play.")
    while True:
        user_input = input("You: ").lower()
        if user_input == "bye":
            print("DivyaBot:", random.choice(responses["bye"]))
            break
        elif user_input == "play game":
            print("DivyaBot:", random.choice(responses["play game"]))
            play_game()
        else:
            response_found = False
            for key in responses:
                if key in user_input:
                    print("DivyaBot:", random.choice(responses[key]))
                    response_found = True
                    break
            if not response_found:
                print("DivyaBot: Sorry, I didn't understand that.")

chatbot()
