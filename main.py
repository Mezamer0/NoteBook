from os import path


def build_note(name, text):
    with open(f"{name}.txt", 'w', encoding="utf-8") as file:
        file.write(text + "\n")

def create_note():
    note_name = input("Enter name of the new note: ")
    text = input("Enter text: ")
    build_note(note_name, text)

def check_note(note_name):
    if path.isfile(f"{note_name}.txt"):
            return True
    else:
        return False


def read_note():
    note_name = input("Enter name of the note: ")
    if check_note(note_name):
        with open(f"{note_name}.txt", 'r', encoding="utf-8") as file:
            print(file.read())


def adit_note():
    note_name = input("Enter name of the new note: ")
    if check_note(note_name):
        print("Entry in a notebook:\n")
        with open(f"{note_name}.txt", 'r', encoding="utf-8") as file:
            print(file.read())
        text = input("Enter a new text: ")
        if input("Are you sure? Previous data will be overwritten. (y/n): ") == "y":
            build_note(note_name, text)


if __name__ == '__main__':
    print('Welcome to NoteBook')
    while True:
        print('1. Create a new note')
        print('2. Read a note')
        print('3. Adit note')
        print('4. Exit')
        ask = input("Enter your choice: ")
        if ask == "1":
            create_note()
        elif ask == "2":
            read_note()
        elif ask == "3":
            adit_note()
        elif ask == "4":
            break



# See PyCharm help at https://www.jetbrains.com/help/pycharm/
