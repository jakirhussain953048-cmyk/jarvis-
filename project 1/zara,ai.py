import speech_recognition as sr
import sounddevice as sd
import soundfile as sf
import pyttsx3
import datetime
import wikipedia
import pywhatkit
import pyjokes
import webbrowser
import tempfile
import os
import time

engine = pyttsx3.init()
engine.setProperty("rate", 170)
API_KEY = os.environ.get("OPENWEATHER_API_KEY")


import subprocess

def speak(text):
    print("zara:", text)
    subprocess.call(["say", text])




def record_audio(duration=6, samplerate=16000):
    audio = sd.rec(int(duration * samplerate),
                   samplerate=samplerate,
                   channels=1,
                   dtype='int16')
    sd.wait()

    temp = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
    sf.write(temp.name, audio, samplerate)
    return temp.name


def take_command():
    recognizer = sr.Recognizer()

    try:
        print("Listening...")
        audio_file = record_audio()
        with sr.AudioFile(audio_file) as source:
            audio = recognizer.record(source)

        os.remove(audio_file)

        print("Recognizing...")
        command = recognizer.recognize_google(audio, language='en-IN')
        print("You:", command)
        return command.lower()

    except Exception as e:
        print("Error:", e)
        return ""


def wish_me():
    hour = int(datetime.datetime.now().hour)
    if hour < 12:
        speak("Good morning boss.")
    elif hour < 18:
        speak("Good afternoon boss.")
    else:
        speak("Good evening boss.")
    speak("Say zara to wake me up.")




def run_jarvis():
    wish_me()

    while True:

        
        command = take_command()
        if "zara" not in command:
            continue

        speak("yes boss i am listening")
        time.sleep(1)   # allow mic to reset / avoid capturing TTS audio

        
        command = take_command()

    
        if "time" in command:
            now = datetime.datetime.now().strftime("%I:%M %p")
            speak("Time is " + now)

        elif "date" in command:
            today = datetime.datetime.now().strftime("%d %B %Y")
            speak("Today's date is " + today)

        elif "search" in command:
            topic = command.replace("search", "").strip()
            speak("Searching " + topic)
            pywhatkit.search(topic)

        elif "arattai" in command:
            speak("Opening Arattai")
            webbrowser.open("https://www.arattai.in/")

        elif "instagram" in command:
            speak("Opening Instagram")
            webbrowser.open("https://www.instagram.com/")

        elif "facebook" in command:
            speak("Opening Facebook")
            webbrowser.open("https://www.facebook.com/")

        elif "google" in command:
            speak("Opening Google")
            webbrowser.open("https://google.com")
        elif "whatsapp" in command:
            speak("Opening WhatsApp")
            webbrowser.open("https://www.whatsapp.com/")
        elif "good morning" in command:
            speak("Good morning boss. Have a nice day!")

        elif "vs code" in command:
            speak("Opening VS Code")
            webbrowser.open("https://code.visualstudio.com/")
            
        elif "open youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com/")
            

        elif "who is" in command or "what is" in command:
            try:
                topic = command.replace("who is", "").replace("what is", "").strip()
                info = wikipedia.summary(topic, 2)
                speak(info)
            except:
                speak("Sorry, I couldn't find that.")

        elif "joke" in command:
            speak(pyjokes.get_joke())

        elif "play" in command:
            song = command.replace("play", "").strip()
            speak(f"Playing {song}")
            pywhatkit.playonyt(song)

        elif "write a notes" in command:
            speak("What should I write?")
            note = take_command()
            with open("notes.txt", "a") as f:
                f.write(note + "\n")
            speak("Note written.")
            
            
            
            
            
            while True:
               speak("Baby, what song should I play?")
               command = take_command()

        if "play" in command:
            song = command.replace("play", "")
            speak(f"Playing {song}")
            print("Playing:", song)
            pywhatkit.playonyt(song)   # YouTube पर song play
        elif "stop" in command:
            speak("Okay baby, stopping.")
            break

run_jarvis()

 


# if __name__ == "__main__":
#     run_jarvis()
# else:
#     print("This script is not meant to be imported as a module.")

# import requests
# import json
# from datetime import datetime


# API_KEY = "Your_OpenWeatherMap_API_Key_Goes_Here" 
# BASE_URL = "http://api.openweathermap.org/data/2.5/weather?"

# def get_weather_report(city_name):
#     """
#     Retrieves weather information from the API for the given city.
#     """

#     complete_url = f"{BASE_URL}appid={API_KEY}&q={city_name}&units=metric"
    
#     try:
#         response = requests.get(complete_url)
#         response.raise_for_status()  
#         data = response.json()
#     except requests.exceptions.RequestException as e:
#         return f"System Error: Network or API issue. Details: {e}"
    
#     if data.get("cod") == 401:
#         return f"Nova: Critical Warning. Your API Key is invalid. Please check your OpenWeatherMap Key."


#     if data.get("cod") == "404":
#         return f"Nova: City '{city_name}' not found in the database, Sir/Ma'am."
        
#     main = data.get("main", {})
#     weather_info = data.get("weather", [{}])[0]
#     wind = data.get("wind", {})
    
#     temperature = main.get("temp")
#     temp_min = main.get("temp_min")
#     temp_max = main.get("temp_max")
#     humidity = main.get("humidity")
#     description = weather_info.get("description", "No information available")
#     wind_speed_mps = wind.get("speed")
    
    
#     wind_speed_kmh = round(wind_speed_mps * 3.6, 2)
    
    
#     report = f"""
#     --- [ Nova Weather Status ] ---
#     Time: {datetime.now().strftime('%H:%M:%S')}
#     City: {city_name.upper()}
    
#     Current Temperature: {temperature}°C
#     Max/Min Temperature: {temp_max}°C / {temp_min}°C
#     Condition: {description.capitalize()}
#     Humidity: {humidity}%
#     Wind Speed: {wind_speed_kmh} kilometers per hour
    
#     Nova: Weather data processing complete.
#     """
#     return report

# if __name__ == "__main__":
    
#     city = "beawar"
    
#     print(f"\nNova, what is the weather report? ({city})")
    
#     weather_report = get_weather_report(city)
#     print(weather_report)
    
    
    