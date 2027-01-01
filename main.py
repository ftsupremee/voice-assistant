import datetime
import speech_recognition as sr
from commands import handle_command
from speech import create_recognizer, get_voice_input_fast, speak


def greet_user():
    hour = datetime.datetime.now().hour

    if hour < 12:
        speak("Good Morning")
    elif hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")

    speak("Jarvis Speaking! How may I help you today sir?")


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


if __name__ == "__main__":
    main()
