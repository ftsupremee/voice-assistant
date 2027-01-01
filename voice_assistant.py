# import the necessary libraries
import speech_recognition as sr
import sys 
import pyaudiowpatch as pyaudio
import pyttsx3
import datetime
import wikipedia
import webbrowser as browser

from pyjokes import get_joke
from random import randint

sys.modules["pyaudio"] = pyaudio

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

def handle_command(question: str):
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
            print(f"{e} occurred. I couldn't find anything.")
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


def create_recognizer():
    recognizer = sr.Recognizer()
    recognizer.dynamic_energy_threshold = True
    recognizer.pause_threshold = 1.0
    recognizer.non_speaking_duration = 0.6
    return recognizer

# function to get voice input
def get_voice_input_fast(recognizer, source):
    print("Listening...", flush=True)
    try:
        audio = recognizer.listen(source, timeout=6, phrase_time_limit=12)
    except sr.WaitTimeoutError:
        return None

    try:
        text = recognizer.recognize_google(audio).strip()  # type: ignore
        print("Text: " + text, flush=True)

        # Extend by 3s only if a single word was heard, keeping the same stream open
        if len(text.split()) == 1:
            print("Single word heard, listening 3s more...", flush=True)
            try:
                extra = recognizer.listen(source, timeout=1.5, phrase_time_limit=3)
                combined = audio.get_raw_data() + extra.get_raw_data()
                audio = sr.AudioData(combined, audio.sample_rate, audio.sample_width)
                text = recognizer.recognize_google(audio).strip()  # type: ignore
                print("Updated Text: " + text, flush=True)
            except (sr.WaitTimeoutError, sr.UnknownValueError, sr.RequestError):
                pass

        return text
    except sr.UnknownValueError:
        speak("Sorry, I did not get that")
    except sr.RequestError as e:
        print(f"Speech service error: {e}", flush=True)

    return None


def main():
    greet_user()
    recognizer = create_recognizer()

    with sr.Microphone() as source:
        # Calibrate once at startup instead of on every single command
        recognizer.adjust_for_ambient_noise(source, duration=0.4)

        while True:
            try:
                command = get_voice_input_fast(recognizer, source)
                if not command:
                    continue

                if not handle_command(command):
                    break
            except KeyboardInterrupt:
                speak("Lovely speaking to you sir!")
                break

if __name__ == '__main__':
    main()