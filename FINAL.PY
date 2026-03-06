import speech_recognition as sr
import pyttsx3
import wikipedia
import webbrowser
import requests
import asyncio
import python_weather
import os
from datetime import datetime

def speak(text):
    print(f"Assistant: {text}")      # ➜ TEXT OUTPUT
    engine = pyttsx3.init()
    engine.say(text)                 # ➜ VOICE OUTPUT
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)
        try:
            command = recognizer.recognize_google(audio, language='en-IN')
            print(f"You said: {command}")
            return command.lower()
        except Exception as e:
            print("Sorry, could not understand.")
            return ""

async def get_weather(city):
    async with python_weather.Client() as client:
        weather = await client.get(city)
        return f"Weather in {city}: {weather.temperature}°C, {weather.description}"

def open_whatsapp():
    webbrowser.open("https://web.whatsapp.com/")

def open_youtube():
    webbrowser.open("https://youtube.com/")

def open_gmail():
    webbrowser.open("https://mail.google.com/")

def open_browser(url=None):
    if url:
        webbrowser.open(url)
    else:
        webbrowser.open("https://google.com/")

def calculate(expression):
    try:
        result = eval(expression)
        return f"Result: {result}"
    except Exception:
        return "Sorry, I can't compute that."

def search_wikipedia(query):
    try:
        summary = wikipedia.summary(query, sentences=2)
        return summary
    except Exception:
        return "No result found on Wikipedia."

def get_news():
    url = "https://news.google.com/?hl=en-IN&gl=IN&ceid=IN:en"
    webbrowser.open(url)
    return "Opening Google News..."

def open_maps(location):
    location = location.replace(' ', '+')
    url = f"https://www.google.com/maps/search/{location}"
    webbrowser.open(url)

def get_date_time_response(command: str) -> str:
    now = datetime.now()
    if "date" in command and "time" in command:
        return now.strftime("Today is %d %B %Y and the time is %I:%M %p")
    elif "date" in command:
        return now.strftime("Today is %d %B %Y")
    else:
        return now.strftime("The time is %I:%M %p")

def run():
    speak("How can I help you?")
    while True:
        command = listen()
        if not command:
            continue

        if 'weather' in command:
            city = command.split("in")[-1].strip()
            weather_info = asyncio.run(get_weather(city))
            speak(weather_info)

        elif 'news' in command:
            message = get_news()
            speak(message)

        elif 'wikipedia' in command:
            query = command.replace("wikipedia", "").strip()
            info = search_wikipedia(query)
            speak(info)

        elif 'maps' in command or 'location' in command:
            location = command.replace("maps", "").replace("location", "").strip()
            open_maps(location)
            speak(f"Opening maps for {location}")

        elif 'date' in command or 'time' in command:
            response = get_date_time_response(command)
            speak(response)

        elif 'calculate' in command or 'plus' in command or 'minus' in command:
            expression = command.replace("calculate", "").strip()
            result = calculate(expression)
            speak(result)

        elif 'whatsapp' in command:
            open_whatsapp()
            speak("Opening WhatsApp")

        elif 'youtube' in command:
            open_youtube()
            speak("Opening YouTube")

        elif 'gmail' in command:
            open_gmail()
            speak("Opening Gmail")

        elif 'browser' in command or 'website' in command:
            parts = command.split(' ')
            if 'browser' in parts or 'website' in parts:
                idx = parts.index('browser') if 'browser' in parts else parts.index('website')
                url = parts[idx+1] if len(parts) > idx+1 else None
                open_browser(url)
                speak(f"Opening browser {url if url else ''}")

        elif 'exit' in command or 'quit' in command:
            speak("Goodbye!")
            break

        else:
            speak("I can help with weather, news, Wikipedia, maps, date and time, math, and opening WhatsApp, YouTube, Gmail, or browser.")

if __name__ == "__main__":
    run()
