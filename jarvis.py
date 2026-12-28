import datetime
import os
import urllib.parse
import webbrowser
import ctypes
from PIL import ImageGrab


apps = {
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "paint": "mspaint.exe",
    "file explorer": "explorer.exe",
}

websites = {
    "youtube": "https://www.youtube.com",
    "google": "https://www.google.com",
    "github": "https://github.com",
}

LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "jarvis.log")


def say(message):
    print("Jarvis:", message)


def tell_time():
    now = datetime.datetime.now()
    say("It is " + now.strftime("%I:%M %p"))


def open_app(name):
    os.startfile(apps[name])
    say("Opening " + name + ".")


def open_website(name):
    webbrowser.open(websites[name])
    say("Opening " + name + ".")


def search_google(text):
    webbrowser.open("https://www.google.com/search?q=" + urllib.parse.quote_plus(text))
    say("Searching for " + text + ".")

def press_key(key, times=1):
    for i in range(times):
        ctypes.windll.user32.keybd_event(key, 0, 0, 0)  # press
        ctypes.windll.user32.keybd_event(key, 0, 2, 0)  # release


def volume_up():
    press_key(0xAF, 5)
    say("Volume up.")


def volume_down():
    press_key(0xAE, 5)
    say("Volume down.")


def mute():
    press_key(0xAD)
    say("Mute switched.")

def take_screenshot():
    folder = os.path.join(os.path.expanduser("~"), "Pictures")
    os.makedirs(folder, exist_ok=True)
    name = datetime.datetime.now().strftime("jarvis-%Y%m%d-%H%M%S.png")
    path = os.path.join(folder, name)
    ImageGrab.grab().save(path)
    say("Screenshot saved: " + path)

def confirm(question):
    answer = input("Jarvis: " + question + " (yes/no): ").lower().strip()
    write_log(question + " answer: " + answer)
    return answer == "yes"


def shutdown():
    if not confirm("Shut down the laptop?"):
        say("Okay, I will not shut down.")
    elif os.system("shutdown /s /t 60") == 0:
        say("Shutting down in 60 seconds. Type cancel shutdown to stop it.")
    else:
        say("I couldn't start the shutdown.")


def cancel_shutdown():
    if os.system("shutdown /a") == 0:
        say("Shutdown cancelled.")
    else:
        say("I couldn't cancel. There may be no shutdown waiting.")

def write_log(text):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(now + "  " + text + "\n")


def show_log():
    with open(LOG_FILE, encoding="utf-8") as file:
        for line in file.readlines()[-10:]:
            print(line.strip())


def show_help():
    say("I can do: " + ", ".join(commands) + ", exit")
    say("I can open: " + ", ".join(list(apps) + list(websites)))
    say("I can search: type search and your words")


commands = commands = {
    "time": tell_time,
    "help": show_help,
    "volume up": volume_up,
    "volume down": volume_down,
    "mute": mute,
    "screenshot": take_screenshot,
    "shutdown": shutdown,
    "cancel shutdown": cancel_shutdown,
    "show log": show_log,
}

say("Hello! Type 'help' to see what I can do.")

while True:
    command = input("You: ").lower().strip()
    write_log(command)

    if command == "exit":
        say("Bye!")
        break
    elif command in commands:
        commands[command]()
    elif command.startswith("open ") and command[5:] in apps:
        open_app(command[5:])
    elif command.startswith("open ") and command[5:] in websites:
        open_website(command[5:])
    elif command.startswith("search "):
        search_google(command[7:])
    else:
        say("I don't know that yet.")