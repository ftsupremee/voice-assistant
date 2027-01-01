import sys
import pyaudiowpatch as pyaudio
import pyttsx3
import speech_recognition as sr

# Register pyaudiowpatch as pyaudio so SpeechRecognition's sr.Microphone() finds it
sys.modules["pyaudio"] = pyaudio

_tts_engine = None


def _get_engine():
    global _tts_engine
    if _tts_engine is None:
        _tts_engine = pyttsx3.init()
    return _tts_engine


def speak(text: str):
    print(f"Assistant: {text}", flush=True)
    try:
        engine = _get_engine()
        engine.say(text)
        engine.runAndWait()
    except Exception:
        print("An error occured, try again!", flush=True)


def create_recognizer() -> sr.Recognizer:
    recognizer = sr.Recognizer()
    recognizer.dynamic_energy_threshold = True
    recognizer.pause_threshold = 1.0
    recognizer.non_speaking_duration = 0.6
    return recognizer


def get_voice_input_fast(recognizer: sr.Recognizer, source: sr.Microphone):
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
