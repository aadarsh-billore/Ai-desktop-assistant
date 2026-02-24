import speech_recognition as sr
import os
import webbrowser
import datetime
import random
from openai import OpenAI
import pyttsx3

# 🔐 Add your API key here
client = OpenAI(api_key="YOUR_API_KEY")

chatStr = ""

# Text to Speech (Works on Windows)
engine = pyttsx3.init()

def say(text):
    engine.say(text)
    engine.runAndWait()

def chat(query):
    global chatStr
    chatStr += f"User: {query}\nAssistant: "

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are Jarvis AI assistant."},
                {"role": "user", "content": chatStr}
            ]
        )

        reply = response.choices[0].message.content
        chatStr += reply + "\n"
        say(reply)
        return reply

    except Exception as e:
        print("Error:", e)
        return "Something went wrong."

def ai(prompt):
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        text = response.choices[0].message.content

        if not os.path.exists("Openai"):
            os.mkdir("Openai")

        filename = f"Openai/prompt_{random.randint(1,10000)}.txt"

        with open(filename, "w", encoding="utf-8") as f:
            f.write(text)

        print("Saved to", filename)

    except Exception as e:
        print("Error:", e)

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)

        try:
            print("Recognizing...")
            query = r.recognize_google(audio, language="en-in")
            print("User said:", query)
            return query
        except:
            return ""

if __name__ == '__main__':
    print('Welcome to Jarvis A.I')
    say("Welcome to Jarvis A I")

    while True:
        query = takeCommand().lower()

        sites = {
            "youtube": "https://www.youtube.com",
            "google": "https://www.google.com",
            "wikipedia": "https://www.wikipedia.com"
        }

        for site in sites:
            if f"open {site}" in query:
                say(f"Opening {site}")
                webbrowser.open(sites[site])

        if "time" in query:
            now = datetime.datetime.now()
            say(f"Sir, time is {now.strftime('%H')}:{now.strftime('%M')}")

        elif "using artificial intelligence" in query:
            ai(prompt=query)

        elif "reset chat" in query:
            chatStr = ""
            say("Chat reset done.")

        elif "quit" in query:
            say("Goodbye sir")
            break

        else:
            if query != "":
                chat(query)