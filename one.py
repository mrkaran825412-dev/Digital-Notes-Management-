import os

FILE = "notes.txt"


def add_note():
    title = input("Enter note title: ")
    content = input("Enter note content: ")

    with open(FILE, "a", encoding="utf-8") as f:
        f.write(title + "|" + content + "\n")

    print("Note added successfully!")


def view_notes():
    if not os.path.exists(FILE):
        print("No notes found!")
        return

    with open(FILE, "r", encoding="utf-8") as f:
        notes = f.readlines()

    if len(notes) == 0:
        print("No notes available!")
    else:
        print("\n====== ALL NOTES ======")
        for i, note in enumerate(notes, start=1):
            title, content = note.strip().split("|", 1)
            print(f"\n{i}. {title}")
            print("   ", content)


def search_note():
    keyword = input("Enter title to search: ")

    if not os.path.exists(FILE):
        print("No notes found!")
        return

    with open(FILE, "r", encoding="utf-8") as f:
        notes = f.readlines()

    found = False

    for note in notes:
        title, content = note.strip().split("|", 1)

        if keyword.lower() in title.lower():
            print("\nNote Found!")
            print("Title:", title)
            print("Content:", content)
            found = True

    if not found:
        print("Note not found!")


def delete_note():
    if not os.path.exists(FILE):
        print("No notes found!")
        return

    with open(FILE, "r", encoding="utf-8") as f:
        notes = f.readlines()

    if not notes:
        print("No notes available!")
        return

    view_notes()

    try:
        number = int(input("\nEnter note number to delete: "))

        if 1 <= number <= len(notes):
            del notes[number - 1]

            with open(FILE, "w", encoding="utf-8") as f:
                f.writelines(notes)

            print("Note deleted successfully!")
        else:
            print("Invalid note number!")

    except ValueError:
        print("Please enter a valid number!")


while True:
    print("\n====== DIGITAL NOTES MANAGER ======")
    print("1. Add Note")
    print("2. View Notes")
    print("3. Search Note")
    print("4. Delete Note")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_note()

    elif choice == "2":
        view_notes()

    elif choice == "3":
        search_note()

    elif choice == "4":
        delete_note()

    elif choice == "5":
        print("Thank you for using Digital Notes Manager!")
        break

    else:
        print("Invalid choice! Try again.")
