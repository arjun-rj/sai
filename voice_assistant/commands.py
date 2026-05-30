import datetime
import webbrowser
from .model import predict_command
from .tts import speak


def process_command(text: str) -> str:
    if not text:
        return "No command provided"

    prediction = predict_command(text)

    url_map = {
        'google': 'https://google.com',
        'youtube': 'https://youtube.com',
        'twitter': 'https://twitter.com',
        'facebook': 'https://facebook.com',
        'instagram': 'https://instagram.com',
        'espn': 'https://espn.com',
    }

    if prediction in url_map:
        webbrowser.open(url_map[prediction])
        response = f"Opening {prediction.title()}"

    elif prediction == "time":
        current_time = datetime.datetime.now().strftime("%H:%M")
        response = f"Current time is {current_time}"

    elif prediction == 'sports':
        webbrowser.open('https://espn.com')
        response = 'Opening sports news (ESPN)'

    else:
        response = "Command not recognized"

    try:
        speak(response)
    except Exception:
        # TTS may fail in headless environments; ignore
        pass

    return response
