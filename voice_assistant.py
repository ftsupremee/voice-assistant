# import the necessary libraries
import pyttsx3
import datetime
import wikipedia
import webbrowser as browser

from pyjokes import get_joke
from random import randint

def speak(text):
    print(f"Assistant: {text}")
    try:
        engine = pyttsx3.init()
        engine.say(text) # say the command
        engine.runAndWait()
    except Exception:
        print("An error occured, try again!")

def greet_user():
    hour = int(datetime.datetime.now().hour)

    # greet correctly according to time
    if hour < 12: speak("Good Morning")
    elif hour < 18: speak("Good Afternoon!")
    else: speak("Good Evening!")

    speak("Jarvis Speaking! How may I help you today sir?")

def run_assistant():
    greet_user()

    while True: # infinite loop until user exits
        try:
            question = input("You: ").lower()
            situation = True
            for word in question.split():
                greetings = ("hi", "hello", "yo", "wassup",
                             "what's up", "what's good")
                if word in greetings: 
                    speak("Hello Sir!")
                    situation = False
                    break

            if 'what is' in question:
                speak("Searching Wikipedia Sir")

                query = question.replace("what is", "")
                query = question.replace("jarvis", "")

                try:
                    result = wikipedia.summary(query, sentences=randint(1,3))
                    speak("Here's what I found: ")
                    speak(result)

                except Exception:
                    print(f"{Exception} occured. I couldn't find anything.")

            elif 'open' in question:
                speak("Opening...")
                words = question.split()
                site = words[words.index("open") + 1]
                browser.open(f"https://www.{site}.com")

            elif 'time' in question:
                time=  datetime.datetime.now().strftime("%H:%M:%S")
                speak(f"The current time is {time}")

            elif 'joke' in question:
                joke = get_joke()
                speak(joke)

            elif 'exit' in question or 'quit' in question:
                break

            elif situation:
                speak("An error occured, try again!")

        except KeyboardInterrupt:
            speak("Lovely speaking to you sir!")
            break

run_assistant()