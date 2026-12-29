from os import path


def build_note(name, text):
    with open(f"{name}.txt", 'w', encoding="utf-8") as file:
        file.write(text + "\n")

def create_note():
    note_name = input("Enter name of the new note: ")
    text = input("Enter text: ")
    build_note(note_name, text)

def read_note():
    note_name = input("Enter name of the note: ")
    if path.isfile(f"{note_name}.txt"):
        with open(f"{note_name}.txt", 'r', encoding="utf-8") as file:
            print(file.read())
    else:
        print("File not found.")
        if input("Would you like to create a new note? (y/n): ") == "y":
            create_note()


if __name__ == '__main__':
    print('Welcome to NoteBook')
    while True:
        print('1. Create a new note')
        print('2. Read a note')
        print('3. Exit')
        ask = input("Enter your choice: ")
        if ask == "1":
            create_note()
        elif ask == "2":
            read_note()
        elif ask == "3":
            break



# See PyCharm help at https://www.jetbrains.com/help/pycharm/
