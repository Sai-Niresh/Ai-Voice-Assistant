import speech_recognition as sr

def get_speech_input():
    try:
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("🎤 Listening...")
            audio = r.listen(source)
    except (AttributeError, OSError) as exc:
        print(f"Microphone unavailable: {exc}")
        return input("⌨️ Type your question: ")

    try:
        said = r.recognize_google(audio)
    except sr.UnknownValueError:
        print("Speech was not understood.")
        return input("⌨️ Type your question: ")
    except sr.RequestError as exc:
        print(f"Speech recognition service error: {exc}")
        return input("⌨️ Type your question: ")

    print(f"You said: {said}")
    return said