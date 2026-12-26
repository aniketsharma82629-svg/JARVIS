import datetime
import os
import urllib.parse
import webbrowser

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


def show_help():
    say("I can do: " + ", ".join(commands) + ", exit")
    say("I can open: " + ", ".join(list(apps) + list(websites)))
    say("I can search: type search and your words")


commands = {
    "time": tell_time,
    "help": show_help,
}

say("Hello! Type 'help' to see what I can do.")

while True:
    command = input("You: ").lower().strip()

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