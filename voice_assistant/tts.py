import pyttsx3

engine = None

def _init_engine():
    global engine
    if engine is None:
        try:
            engine = pyttsx3.init()
        except Exception:
            engine = None


def speak(text: str):
    _init_engine()
    if engine:
        engine.say(text)
        engine.runAndWait()
