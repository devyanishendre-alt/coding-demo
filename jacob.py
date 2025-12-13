import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import os
import platform
import pyjokes
import pywhatkit
import requests
import threading
import time
import ast
import operator as op
import subprocess
import sys

OPENWEATHERMAP_API_KEY = "YOUR_OPENWEATHERMAP_API_KEY" 
USER_NAME = "Sir"

if platform.system() == "Windows":
    engine = pyttsx3.init('sapi5')
else:
    engine = pyttsx3.init()

voices = engine.getProperty('voices')
try:
    engine.setProperty('voice', voices[1].id)
except:
    engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 170)

def speak(text):
    print("Jacob:", text)
    engine.say(text)
    engine.runAndWait()

def wish_me():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good morning!")
    elif hour < 18:
        speak("Good afternoon!")
    else:
        speak("Good evening!")
    speak(f"I am Jacob. How may I help you, {USER_NAME}?")

def take_command(timeout=6, phrase_time_limit=6):
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 0.8
        r.adjust_for_ambient_noise(source, duration=1)
        try:
            audio = r.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
        except:
            return "none"
    try:
        query = r.recognize_google(audio, language='en-in')
        print("You said:", query)
        return query.lower()
    except:
        return "none"

# ---- SAFE MATH ----
ALLOWED_OPERATORS = {
    ast.Add: op.add,
    ast.Sub: op.sub,
    ast.Mult: op.mul,
    ast.Div: op.truediv,
    ast.Pow: op.pow,
    ast.USub: op.neg,
    ast.Mod: op.mod,
    ast.FloorDiv: op.floordiv,
}

def safe_eval(expr):
    try:
        node = ast.parse(expr, mode='eval')
        return eval_node(node.body)
    except:
        raise ValueError("Invalid expression")

def eval_node(node):
    if isinstance(node, ast.Num):
        return node.n
    if isinstance(node, ast.BinOp):
        if type(node.op) in ALLOWED_OPERATORS:
            return ALLOWED_OPERATORS[type(node.op)](
                eval_node(node.left), eval_node(node.right)
            )
    if isinstance(node, ast.UnaryOp):
        if type(node.op) in ALLOWED_OPERATORS:
            return ALLOWED_OPERATORS[type(node.op)](eval_node(node.operand))
    raise ValueError("Unsupported expression")

# ---- WEATHER ----
def get_weather(city):
    if OPENWEATHERMAP_API_KEY == "YOUR_OPENWEATHERMAP_API_KEY":
        raise ValueError("Please set OpenWeatherMap API key")
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHERMAP_API_KEY}&units=metric"
    resp = requests.get(url)
    data = resp.json()
    desc = data['weather'][0]['description']
    temp = data['main']['temp']
    feels = data['main']['feels_like']
    hum = data['main']['humidity']
    return f"{city.title()}: {desc}. Temperature {temp}°C, feels like {feels}°C, humidity {hum}%."

# ---- REMINDERS / ALARMS ----
def set_alarm(alarm_time_str, note="Alarm"):
    def alarm_fn():
        speak(f"Alarm set for {alarm_time_str}")
        now = datetime.datetime.now()
        hh, mm = map(int, alarm_time_str.split(":"))
        alarm_dt = now.replace(hour=hh, minute=mm, second=0, microsecond=0)
        if alarm_dt < now:
            alarm_dt += datetime.timedelta(days=1)
        time.sleep((alarm_dt - now).total_seconds())
        speak(f"Alarm ringing: {note}")
        try:
            pywhatkit.playonyt("alarm sound")
        except:
            pass

    threading.Thread(target=alarm_fn, daemon=True).start()

def set_reminder(delay_minutes, note="Reminder"):
    def reminder_fn():
        speak(f"Reminder set for {delay_minutes} minutes")
        time.sleep(delay_minutes * 60)
        speak(f"Reminder: {note}")
    threading.Thread(target=reminder_fn, daemon=True).start()

# ---- OPEN APPS ----
def open_app(name):
    name = name.lower()
    try:
        if "notepad" in name:
            os.startfile("notepad.exe")
        elif "calc" in name:
            os.startfile("calc.exe")
        elif "camera" in name:
            subprocess.Popen('start microsoft.windows.camera:', shell=True)
        elif "chrome" in name:
            webbrowser.open("https://google.com")
        elif "vs code" in name or "vscode" in name:
            os.startfile("code")
        elif "explorer" in name:
            os.startfile("explorer")
        else:
            webbrowser.open(f"https://www.google.com/search?q={name}")
    except:
        speak("App cannot be opened.")

# ---- SYSTEM COMMANDS ----
def system_shutdown():
    speak("Shutting down.")
    os.system("shutdown /s /t 5")

def system_restart():
    speak("Restarting.")
    os.system("shutdown /r /t 5")

def system_lock():
    speak("Locking the system.")
    ctypes = __import__("ctypes")
    ctypes.windll.user32.LockWorkStation()

def system_sleep():
    speak("Sleeping system.")
    os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")

# ---- CHAT MODE ----
def chat_mode():
    speak("Chat mode activated. Say 'exit chat mode' to stop.")
    while True:
        q = take_command()
        if "exit" in q:
            speak("Exiting chat mode.")
            break
        if "who is" in q or "what is" in q:
            topic = q.replace("who is", "").replace("what is", "")
            try:
                ans = wikipedia.summary(topic, sentences=2)
                speak(ans)
            except:
                webbrowser.open(f"https://www.google.com/search?q={topic}")
        else:
            webbrowser.open(f"https://www.google.com/search?q={q}")

# ---- MAIN LOOP ----
def main():
    wish_me()
    while True:
        query = take_command()

        if query == "none":
            continue

        if "exit" in query or "quit" in query:
            speak("Okay, shutting down.")
            break

        if "joke" in query:
            speak(pyjokes.get_joke())
            continue

        if query.startswith("play"):
            song = query.replace("play", "").strip()
            if song == "":
                pywhatkit.playonyt("latest songs")
            else:
                pywhatkit.playonyt(song)
            continue

        if "wikipedia" in query or "who is" in query or "what is" in query:
            speak("Searching Wikipedia...")
            topic = query.replace("wikipedia", "").replace("who is", "").replace("what is", "")
            try:
                info = wikipedia.summary(topic, sentences=2)
                speak(info)
            except:
                webbrowser.open(f"https://www.google.com/search?q={topic}")
            continue

        if "time" in query:
            speak(datetime.datetime.now().strftime("%I:%M %p"))
            continue

        if "weather" in query:
            speak("Which city?")
            city = take_command()
            if city != "none":
                try:
                    w = get_weather(city)
                    speak(w)
                except:
                    speak("Weather error.")
            continue

        if "open" in query:
            app = query.replace("open", "").strip()
            open_app(app)
            continue

        if "shutdown" in query:
            system_shutdown()
            continue

        if "restart" in query:
            system_restart()
            continue

        if "lock" in query:
            system_lock()
            continue

        if "sleep" in query:
            system_sleep()
            continue

        if "set alarm" in query:
            try:
                time_part = query.split("at")[1].strip()
                set_alarm(time_part)
            except:
                speak("Say: set alarm at HH:MM")
            continue

        if "reminder" in query:
            try:
                mins = int([w for w in query.split() if w.isdigit()][0])
                set_reminder(mins, "Your reminder")
            except:
                speak("Say: set reminder for 5 minutes")
            continue

        if "calculate" in query:
            expr = query.replace("calculate", "")
            try:
                result = safe_eval(expr)
                speak(f"The result is {result}")
            except:
                speak("Invalid calculation.")
            continue

        if "chat mode" in query:
            chat_mode()
            continue

        speak("I didn't understand. Searching the web.")
        webbrowser.open(f"https://www.google.com/search?q={query}")

if __name__== "__main__":
    main()