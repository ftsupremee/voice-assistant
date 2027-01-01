import datetime
from random import randint
import webbrowser as browser
import wikipedia
from pyjokes import get_joke
from speech import speak


def handle_command(question: str) -> bool:
    """Handle a voice or text command. Returns False if the assistant should exit."""
    question = question.lower().strip()
    if not question:
        return True

    greetings = ("hi", "hello", "yo", "wassup", "what's up", "what's good")
    for word in question.split():
        if word in greetings:
            speak("Hello Sir!")
            return True

    if "exit" in question or "quit" in question:
        speak("Lovely speaking to you sir!")
        return False

    if "what is" in question:
        speak("Searching Wikipedia Sir")
        query = question.replace("what is", "").replace("jarvis", "").strip()
        if not query:
            speak("What would you like me to search for?")
            return True

        try:
            result = wikipedia.summary(query, sentences=randint(1, 3))
            speak("Here's what I found:")
            speak(result)
        except Exception as e:
            print(f"{e} occurred. I couldn't find anything.", flush=True)
        return True

    if "open" in question:
        words = question.split()
        open_idx = words.index("open")
        if open_idx + 1 < len(words):
            site = words[open_idx + 1].strip(".")
            speak(f"Opening {site}...")
            browser.open(f"https://www.{site}.com")
        else:
            speak("Which website should I open?")
        return True

    if "time" in question:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"The current time is {current_time}")
        return True

    if "joke" in question:
        joke = get_joke()
        speak(joke)
        return True

    speak("An error occured, try again!")
    return True
