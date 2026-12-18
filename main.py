
import datetime
import wikipedia
import webbrowser

def jarvis():
    print("JARVIS: System online.")
    print("Salom! Men sening yordamchi AI'ingman.")

    while True:
        command = input("Sen: ").lower().strip()

        if command in ["salom", "hello"]:
            print("JARVIS: Salom! Qanday yordam beray?")

        elif command == "vaqt":
            now = datetime.datetime.now()
            print("JARVIS:", now.strftime("%H:%M:%S"))

        elif command == "sana":
            today = datetime.datetime.now()
            print("JARVIS:", today.strftime("%d-%m-%Y"))

        elif command == "google":
            webbrowser.open("https://www.google.com")
            print("JARVIS: Google ochildi.")

        elif command == "youtube":
            webbrowser.open("https://www.youtube.com")
            print("JARVIS: YouTube ochildi.")

        elif command.startswith("qidir "):
            query = command.replace("qidir ", "", 1)
            webbrowser.open(
                "https://www.google.com/search?q=" + query.replace(" ", "+")
            )
            print("JARVIS: Qidiruv boshlandi.")

        elif command in ["chiqish", "exit"]:
            print("JARVIS: System offline.")
            break

        else:
            print("JARVIS: Bu buyruqni hali bilmayman.")

if __name__ == "__main__":
    jarvis() 
