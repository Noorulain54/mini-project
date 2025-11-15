import os
import webbrowser
import datetime
import random
import pyttsx3  # or import win32com.client for an alternative TTS library
import speech_recognition as sr
from openai import chat


chatStr = ""

# Define functions first

def say(text):
    # Use pyttsx3 for text-to-speech on Windows
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        audio = r.listen(source)
        try:
            print("Recognizing...")
            query = r.recognize_google(audio, language="en-in")
            print(f"User said: {query}")
            return query
        except Exception as e:
            return "Some Error Occurred. Sorry from Jarvis"

# Other functions...

if __name__ == '__main__':
    print('Welcome to Jarvis A.I')
    say("Jarvis A.I")

    while True:
        print("Listening...")
        query = takeCommand()

        # Windows-specific changes for opening applications
        if "open facetime" in query.lower():
            os.system("start facetime.exe")  # Update with the correct command

        elif "open pass" in query.lower():
            os.system("start passky.exe")  # Update with the correct command

        else:
            print("Chatting...")
            chat(query)
