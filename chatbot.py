print("Welcome to PythonBot!")

question = input("You: ").lower()

if question == "hello":
    print("Bot: Hello!")

elif question == "how are you":
    print("Bot: I'm doing great!")

elif question == "what is your name":
    print("Bot: My name is PythonBot.")

elif question == "bye":
    print("Bot: Goodbye!")

else:
    print("Bot: Sorry, I don't know that.")