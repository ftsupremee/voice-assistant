import re
import datetime
import speech_recognition as sr
from commands import handle_command
from speech import create_recognizer, get_voice_input_fast, speak

WAKE_WORD = "jarvis"
SLEEP_PHRASES = ("sleep", "go to sleep", "standby", "stop listening")

def greet_user():
    hour = datetime.datetime.now().hour

    if hour < 12:
        speak("Good Morning")
    elif hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")

    speak("Jarvis Speaking! How may I help you today sir?")


def _extract_after_wake_word(text: str):
    pattern = rf"\b{re.escape(WAKE_WORD)}\b"
    match = re.search(pattern, text)
    if not match:
        return None
    return text[match.end():].strip()


def main():
    greet_user()
    recognizer = create_recognizer()
    session_active = False

    with sr.Microphone() as source:
        # Calibrate once at startup instead of on every single command
        recognizer.adjust_for_ambient_noise(source, duration=0.4)

        while True:
            try:
                raw_input = get_voice_input_fast(recognizer, source)
                if not raw_input:
                    continue

                cleaned = raw_input.lower().strip()

                if not session_active:
                    command_part = _extract_after_wake_word(cleaned)
                    if command_part is None:
                        continue

                    session_active = True
                    if command_part:
                        if not handle_command(command_part):
                            break
                    else:
                        speak("Yes sir? I'm listening.")
                    continue

                # Active session: no wake word required until sleeping or exiting
                if cleaned in SLEEP_PHRASES:
                    session_active = False
                    speak("Going to standby. Say Jarvis whenever you need me.")
                    continue

                if not handle_command(cleaned):
                    break
            except KeyboardInterrupt:
                speak("Lovely speaking to you sir!")
                break


if __name__ == "__main__":
    main()
