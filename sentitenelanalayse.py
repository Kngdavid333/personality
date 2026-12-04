import colorama
from colorama import Fore, Style
from textblob import TextBlob
colorama.init()
print(f"{Fore.GREEN}Hello, I am your AI chatbot. How may I help you today?{Style.RESET_ALL}")
user_name = input(f"{Fore.RED}Please enter your name: {Style.RESET_ALL}")
if not user_name:
    user_name="david"
conversation_history=[]
print("hello agent")
print(f"hello long time no see {user_name}")