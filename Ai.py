import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser
import os

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def wishMe():
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        speak("Good Morning Sir, How may I help you")
    elif 12 <= hour < 18:
        speak("Good Afternoon Sir, How may I help you")
    else:
        speak("Good Evening Sir, How may I help you")

def takecommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-IN')
        print(f"User said: {query}\n")
        return query.lower()

    except Exception:
        print("Say that again please...")
        return None


if __name__ == "__main__":
    wishMe()

    while True:
        query = takecommand()

        if query is None:
            continue

        elif 'wikipedia' in query:
            speak('Searching Wikipedia...')
            topic = query.replace("wikipedia", "")
            try:
                results = wikipedia.summary(topic, sentences=3)
                speak("According to Wikipedia")
                print(results)
                speak(results)
            except:
                speak("Sorry sir, I couldn't find that.")

        elif 'open youtube' in query:
            webbrowser.open("https://youtube.com")

        elif 'open google' in query:
            webbrowser.open("https://google.com")

        elif 'open instagram' in query:
            webbrowser.open("https://instagram.com")

        elif 'open my playlist' in query:
            webbrowser.open("https://open.spotify.com")

        elif 'time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"Sir, the time is {strTime}")

        elif 'date' in query:
            strDate = datetime.datetime.now().strftime("%d %B %Y")
            speak(f"Sir, today's date is {strDate}")