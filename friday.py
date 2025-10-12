import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import pywhatkit
import os
import pyjokes
import pyautogui
import webbrowser
import requests
import time
import serial
import math  # For square root

# ================================= CONFIGURATION=====================
chat_history = []
arduino = None

# ==================================== SETUP ARDUINO CONNECTION ===========================
def setup_arduino():
    global arduino
    try:
        arduino = serial.Serial('COM3', 9600)  # Change COM port if needed
        time.sleep(2)
    except Exception as e:
        print("Could not connect to Arduino:", e)
        arduino = None


# ============================== TEXT TO SPEECH ==============================
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)
engine.setProperty('rate', 150)
def talk(text):
    print("FRIDAY:", text)
    engine.say(text)
    engine.runAndWait()

def talk_and_save(text, filename=None, rate=160):
    global chat_history
    chat_history.append(("FRIDAY", text))
    print("FRIDAY:", text)
    engine.setProperty('rate', rate)

    if not filename:
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"speech_{timestamp}.mp3"

    filepath = os.path.join(os.getcwd(), filename)

    try:
        engine.save_to_file(text, filepath)
        engine.runAndWait()
        print(f"Saved spoken audio to: {filepath}")
        talk("Audio saved")
    except Exception as e:
        print("Error saving speech to file:", e)
        talk("Sorry, I couldn't save the audio.")


# ============================== LISTEN TO USER COMMAND ==============================
def listen_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        voice = recognizer.listen(source)
        command = ""
        try:
            command = recognizer.recognize_google(voice)
            command = command.lower()
            print("You said:", command)
        except sr.UnknownValueError:
            print("Sorry, I didn't catch that.")
        except sr.RequestError:
            print("Network error.")
        return command

# === ===========================ASK GOOGLE INSTEAD OF OPENAI ==============================
def ask_google(question):
    query = question.strip()  # Clean the command
    # Talk before searching
    talk(f"Searching for {query} on Google.")
    # Use pywhatkit to perform the Google search
    pywhatkit.search(query)  # This will search Google
    # Respond to user
    talk(f"Here is what I found for {query}.")


# ==============================CALCULATE FROM VOICE ==============================
def calculate_from_voice(command):
    try:
        command = command.replace("what is", "").replace("calculate", "").replace("by", "").strip()
        command = command.replace("plus", "+").replace("minus", "-")
        command = command.replace("times", "").replace("multiplied", "")
        command = command.replace("divided", "/").replace("over", "/")       
        return eval(command)
    except Exception as e:
        print("Calc error:", e)
    return None


# ============================== RUN FRIDAY ==============================
def run_friday():
    while True:
        command = listen_command()
        if not command:
            continue
        if 'stop' in command or 'exit' in command or 'sleep' in command:
            talk("Okay, going to sleep.")
            break
        elif 'play' in command:
            song = command.replace('play', '').strip()
            talk(f'Playing {song}')
            pywhatkit.playonyt(song)
        elif 'time' in command:
            engine.setProperty('rate', 150)
            now = datetime.datetime.now().strftime('%I:%M %p')
            talk(f'Time is {now}')
        elif 'who is' in command:
            engine.setProperty('rate', 130)
            person = command.replace('who is', '').strip()
            try:
                info = wikipedia.summary(person, sentences=1)
                talk(info)
            except:
                talk("Sorry, I couldn't find info on that.")
        elif 'open' in command:
            app = command.replace("open", "").strip().lower()
            try:
                if "notepad" in app:
                    os.system("notepad")
                    talk("Opening Notepad.")
                elif "whatsapp" in app:
        # Method 1: If WhatsApp is in system PATH
                     os.system("start whatsapp")
                     talk("Opening WhatsApp.")
        # OR Method 2: Use full path to WhatsApp executable
        # os.system('"C:\\Users\\<your-username>\\AppData\\Local\\WhatsApp\\WhatsApp.exe"')   
                elif "chrome" in app:
                    os.system("start chrome")
                    talk("Opening Google Chrome.")
                elif "vs code" in app or "visual studio code" in app:
            # Either this, if 'code' command works
                    os.system("code")
            # Or this, use full path if 'code' is not in PATH
            # os.system('"C:\\Program Files\\Microsoft VS Code\\Code.exe"')
                    talk("Opening Visual Studio Code.")
                else:
                    talk("Sorry, I don't recognize that app.")
            except Exception as e:
                    talk("Sorry, I couldn't open that.")
                    print("Error:", e)
        elif 'joke' in command:
            engine.setProperty('rate', 130)
            talk(pyjokes.get_joke())
        elif 'note' in command:
            talk("What should I write?")
            note = listen_command()
            with open("notes.txt", "a") as f:
                f.write(f"{datetime.datetime.now()}: {note}\n")
            talk("Note saved.")
        elif 'cursor move' in command:
            talk("Moving the mouse.")
            pyautogui.moveTo(100, 100, duration=1)
        elif 'type' in command:
            talk("What should I type?")
            text = listen_command()
            pyautogui.write(text)
        elif 'volume up' in command:
            pyautogui.press("volumeup")
            talk("Volume increased.")
        elif 'volume down' in command:
            pyautogui.press("volumedown")
            talk("Volume decreased.")
        elif 'lights on' in command:
            if arduino:
                arduino.write(b'1')
                talk("Light turned on.")
            else:
                talk("Arduino not connected.")
        elif 'lights off' in command:
            if arduino:
                arduino.write(b'0')
                talk("Light turned off.")
            else:
                talk("Arduino not connected.")
        elif 'save command' in command:
               talk("What should I save to audio?")
               to_save = listen_command()
               if to_save:
                   talk_and_save(to_save)
               else:
                  talk("I didn't catch that.")       
        elif 'ask ai' in command:
            engine.setProperty('rate', 120)
            talk("What do you want to ask?")
            question = listen_command()
            if question:
                ask_google(question)  # Search Google directly
            continue
        elif 'calculate' in command or 'what is' in command:
            result = calculate_from_voice(command)
            if result is not None:
                talk(f"The answer is {result}")
            else:
                talk("Sorry, I couldn't calculate that.")


# ============================== WAKE WORD ==============================
def wait_for_wake_word():
    talk("Say 'FRIDAY' to wake me up.")
    while True:
        command = listen_command()
        if "friday" in command or "hi nova" in command:
            talk("Yes boss I'm listening.")
            run_friday()


# ============================== START JARVIS ==============================
setup_arduino()
wait_for_wake_word()
