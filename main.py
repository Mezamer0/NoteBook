from os import path, remove


def build_note(name, text):
    with open(f"{name}.txt", 'w', encoding="utf-8") as file:
        file.write(text + "\n")

def create_note():
    note_name = input("Enter name of the new note: ")
    text = input("Enter text: ")
    build_note(note_name, text)

def check_note(note_name):
    return path.isfile(f"{note_name}.txt")


def read_note():
    note_name = input("Enter name of the note: ")
    if check_note(note_name):
        with open(f"{note_name}.txt", 'r', encoding="utf-8") as file:
            print(file.read())
    else:
        print("File not found.")

def edit_note():
    note_name = input("Enter name of the note: ")
    if check_note(note_name):
        print("Entry in a notebook:\n")
        with open(f"{note_name}.txt", 'r', encoding="utf-8") as file:
            print(file.read())
        text = input("Enter a new text: ")
        if input("Are you sure? Previous data will be overwritten. (y/n): ").lower() == "y":
            build_note(note_name, text)
    else:
        print("File not found.")


def delete_note():
    note_name = input("Enter name of the note: ")
    if check_note(note_name):
        if input("Are you sure? Previous data will be overwritten. (y/n): ").lower() == "y":
            remove(f"{note_name}.txt")

def display_all_notes():
    pass


if __name__ == '__main__':
    print('Welcome to NoteBook')
    while True:
        print('1. Create a new note')
        print('2. Read a note')
        print('3. Edit note')
        print('4. Delete a note')
        print('5. Show all notes')
        print('6. Exit')
        ask = input("Enter your choice: ")
        actions = {"1": create_note, "2": read_note, "3": edit_note,
                   "4": delete_note, "5": display_all_notes}
        if ask in actions:
            actions[ask]()




