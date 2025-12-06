import speech_recognition as sr
import sounddevice as sd
import wavio
import datetime
import wikipedia
import pywhatkit
import pyjokes
import webbrowser
import tempfile
import os
import time
import subprocess


# Speak Function
def record_audio(duration=2, samplerate=16000):
    print("Recording...")

    audio = sd.rec(
        int(duration * samplerate),
        samplerate=samplerate,
        channels=1,
        dtype='int16'
    )
    sd.wait()

    file_path = "temp.wav"
    wavio.write(file_path, audio, samplerate, sampwidth=2)

    return file_path
def speak(text):
    print("zara:", text)
    subprocess.call(["say", text])


# FIXED audio recorder (100% working on Mac)
def record_audio(duration=5, samplerate=16000):
    print("Recording...")

    audio = sd.rec(
        int(duration * samplerate),
        samplerate=samplerate,
        channels=1,
        dtype='int16'
    )
    sd.wait()

    file_path = "temp.wav"
    wavio.write(file_path, audio, samplerate, sampwidth=2)

    return file_path


# FIXED Listening System
def take_command():
    recognizer = sr.Recognizer()
    print("Listening...")

    try:
        audio_file = record_audio()

        with sr.AudioFile(audio_file) as source:
            recognizer.adjust_for_ambient_noise(source)
            audio = recognizer.record(source)

        print("Recognizing...")
        command = recognizer.recognize_google(audio, language="en-IN")
        print("You:", command)

        os.remove(audio_file)
        return command.lower()

    except Exception as e:
        print("Error:", e)
        return ""


# Greetings
def wish_me():
    hour = int(datetime.datetime.now().hour)
    if hour < 12:
        speak("Good morning boss.")
    elif hour < 18:
        speak("Good afternoon boss.")
    else:
        speak("Good evening boss.")
    speak("Say zara to wake me up.")


# MAIN Function
def run_jarvis():
    wish_me()

    while True:
        command = take_command()

        if "zara" not in command:
            continue

        speak("yes boss, I am listening")
        time.sleep(1)

        command = take_command()

        # TIME
        if "time" in command:
            now = datetime.datetime.now().strftime("%I:%M %p")
            speak("Time is " + now)

        # DATE
        elif "date" in command:
            today = datetime.datetime.now().strftime("%d %B %Y")
            speak("Today's date is " + today)

        # SEARCH
        elif "search" in command:
            topic = command.replace("search", "").strip()
            speak("Searching " + topic)
            pywhatkit.search(topic)

        # OPEN WEBSITES
        elif "instagram" in command:
            speak("Opening Instagram")
            webbrowser.open("https://instagram.com")

        elif "facebook" in command:
            speak("Opening Facebook")
            webbrowser.open("https://facebook.com")

        elif "open youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://youtube.com")

        elif "google" in command:
            speak("Opening Google")
            webbrowser.open("https://google.com")

        # WIKIPEDIA
        elif "who is" in command or "what is" in command:
            try:
                topic = command.replace("who is", "").replace("what is", "").strip()
                info = wikipedia.summary(topic, 2)
                speak(info)
            except:
                speak("Sorry boss, I couldn't find that.")

        # JOKE
        elif "joke" in command:
            speak(pyjokes.get_joke())

        # SONGS / MUSIC
        elif "play" in command:
            song = command.replace("play", "").strip()
            speak(f"Playing {song}")
            pywhatkit.playonyt(song)

        # NOTES
        elif "write a notes" in command:
            speak("What should I write boss?")
            note = take_command()
            with open("notes.txt", "a") as f:
                f.write(note + "\n")
            speak("Note written.")
        elif "show notes" in command:
            speak("Showing notes")
            with open("notes.txt", "r") as f:
                notes = f.read()
                speak(notes)
                



run_jarvis()
