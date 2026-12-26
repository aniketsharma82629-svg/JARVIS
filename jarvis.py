import datetime
import os
import webbrowser


def say(message):
    print("Jarvis:", message)


def tell_time():
    now = datetime.datetime.now()
    say("It is " + now.strftime("%I:%M %p"))


def open_notepad():
    os.startfile("notepad.exe")
    say("Opening Notepad.")


def open_youtube():
    webbrowser.open("https://www.youtube.com")
    say("Opening YouTube.")


def show_help():
    say("I can do: " + ", ".join(commands) + ", exit")


commands = {
    "time": tell_time,
    "open notepad": open_notepad,
    "open youtube": open_youtube,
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
    else:
        say("I don't know that yet.")