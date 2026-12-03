print("Hello, I am your AI chatbot. How may I help you today?")

name = input("enter your name: ")

print(f"Nice to meet you, {name}!")
print("what do you need me to assist you with?")
print("option: 1. would you like me to make you a video?")
print("option: 2. would you like me to make you a script for a play?")
print("option: 3. what question do you have in your mind to ask?")
print("please type the number of the option you want me to assist you with.")
assistance = input("type your request")

if assistance == "1":
        print("I will create a video for you based on the topic you provided.")
        duration = input("may I know the duration of the video you want me to create?")
elif assistance == "2":
        print("I will create a script for a play based on the topic you provided.")
        words = input("may I know how many words you want the script to be?")
elif assistance == "3":
        print("I will answer your question based on the topic you provided.")
        answer = input("may I know what you want me to do about your question?")
else:
            print("I'm sorry, I didn't understand your request. Could you please rephrase it?")
print(f"Thanks for your response, {name}. I will work on {assistance} for you.")

topic = input("may I know what the topic of your request is about?")

print(f"Thanks for sharing that, {name}. I will consider the topic '{topic}' while working on your request.")
print("I will now start working on your request. Please wait a moment this will take a few minutes...")
