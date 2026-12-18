
def jarvis():
    print("JARVIS: System online.")
    print("Salom! Men sening yordamchi AI'ingman.")

    while True:
        command = input("Sen: ").lower()

        if command in ["salom", "hello"]:
            print("JARVIS: Salom! Qanday yordam beray?")

        elif command == "vaqt":
            from datetime import datetime
            print("JARVIS:", datetime.now().strftime("%H:%M:%S"))

        elif command in ["chiqish", "exit"]:
            print("JARVIS: System offline.")
            break

        else:
            print("JARVIS: Bu buyruqni hali bilmayman.")

if __name__ == "__main__":
    jarvis()
