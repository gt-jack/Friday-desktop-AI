# FRIDAY — Voice AI × Embedded Hardware

A **Python voice-controlled desktop AI assistant** (`FRIDAY`) bridged directly to **Arduino hardware** over live **UART serial communication (`COM3`, `9600` baud)**. Speak natural commands to switch real-world relays and lights alongside wake-word activation, offline text-to-speech, and hands-free PC automation.

## Key Features

- **Hardware–AI Serial Bridge (`PySerial`)**: Connects directly to an Arduino UNO over `COM3` at `9600` baud, sending live commands (`b'1'` / `b'0'`) to toggle lights and relays by voice.
- **Wake-Word Activation**: Listens continuously for `"FRIDAY"` (or `"hi nova"`) before entering active command mode.
- **Offline Text-to-Speech (`pyttsx3`)**: Responds aloud with adjustable speech rate and can save spoken output to MP3 files.
- **Desktop Automation (`PyAutoGUI`)**: Launches apps (Chrome, VS Code, Notepad, WhatsApp), types dictated text, moves the cursor, and adjusts system volume.
- **Voice Utilities**: Saves notes to `notes.txt`, plays YouTube songs, runs Google/Wikipedia searches, tells jokes, tells the time, and performs voice math calculations.

## Voice Commands

| Command | Action |
| :--- | :--- |
| `"friday"` / `"hi nova"` | Wake up the assistant |
| `"lights on"` / `"lights off"` | Sends `b'1'` / `b'0'` over Arduino serial (`COM3`, `9600` baud) |
| `"open chrome"` / `"vs code"` / `"notepad"` / `"whatsapp"` | Launches desktop application |
| `"play <song>"` | Plays music/video on YouTube (`pywhatkit`) |
| `"who is <person>"` | Reads a Wikipedia summary |
| `"note"` | Dictates and appends a timestamped note to `notes.txt` |
| `"type"` | Dictates and types text at the cursor |
| `"volume up"` / `"volume down"` | Adjusts system volume |
| `"calculate"` / `"what is ..."` | Evaluates basic voice math expressions |
| `"save command"` | Saves spoken audio to an `.mp3` file |
| `"stop"` / `"exit"` / `"sleep"` | Returns to sleep |

## Requirements & Setup

```bash
pip install SpeechRecognition pyttsx3 wikipedia pywhatkit pyjokes pyautogui requests pyserial
python friday.py
```

*(Update `'COM3'` in `setup_arduino()` inside `friday.py` to match your Arduino's COM port.)*

## Repository Files

- `friday.py` — Full voice AI & Arduino serial bridge script
- `FRIDAY.7z` — Screen recording demo archive

## Links

- **LinkedIn Post**: [View Project Post on LinkedIn](https://lnkd.in/p/drSwpQAe)
- **Author**: Giritharan R. (`@gt-jack`)