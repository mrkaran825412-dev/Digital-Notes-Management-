# Digital Notes Manager

A menu-driven console application written in Python that lets you create, view, search and delete short text notes. All notes are saved permanently in a plain text file (`notes.txt`), so they are still available the next time you run the program.

**Course:** PS No. 42 – Programming Fundamentals and Logic Building Using Python
**Programme:** B.Tech in Computer Science & Engineering
**University:** Rungta International Skills University, Bhilai, CG
**Session:** 2026-27
**Author:** Karan Paswan (Ref. No. RU-26-02967)
**Guide:** Satyaprakas Sethy

---

## Features

- **Add Note** – save a note with a title and content
- **View Notes** – display all saved notes as a numbered list
- **Search Note** – find notes by a keyword in the title (partial match, case-insensitive)
- **Delete Note** – remove a note by its number
- **Permanent storage** – notes are stored in `notes.txt`, one note per line
- **Input validation** – handles a missing file, an empty file, an invalid menu choice, text instead of a number and an out-of-range note number without crashing

## Requirements

| Item | Details |
|------|---------|
| Python | 3.8 or above (tested on Python 3.12.3) |
| OS | Windows 10/11, Linux or macOS |
| Libraries | Only the built-in `os` module – no external packages |
| Hardware | Any machine with 2 GB RAM and a keyboard and monitor |

## Getting Started

1. Make sure Python 3 is installed:
   ```bash
   python --version
   ```
2. Save the program as `notes_manager.py` (the full source code is given below).
3. Run it from a terminal in the same folder:
   ```bash
   python notes_manager.py
   ```
4. The file `notes.txt` is created automatically when you add your first note.

## Usage

```
====== DIGITAL NOTES MANAGER ======
1. Add Note
2. View Notes
3. Search Note
4. Delete Note
5. Exit
Enter your choice:
```

Example session:

```
Enter your choice: 1
Enter note title: Shopping List
Enter note content: Milk, eggs and bread
Note added successfully!

Enter your choice: 2

====== ALL NOTES ======

1. Shopping List
    Milk, eggs and bread

Enter your choice: 3
Enter title to search: shopping

Note Found!
Title: Shopping List
Content: Milk, eggs and bread
```

## Data Format

Notes are stored one per line in `notes.txt` as `title|content`, using the vertical bar `|` as the separator:

```
Shopping List|Milk, eggs and bread
Python Exam|Revise loops and functions
```

Each line is split only at the **first** `|` (`split("|", 1)`), so note content may safely contain more `|` characters.

## Program Structure

| Item | Details |
|------|---------|
| Source file | `notes_manager.py` (single file) |
| Global constant | `FILE = "notes.txt"` |
| Functions | `add_note()`, `view_notes()`, `search_note()`, `delete_note()` |
| Main program | `while True` menu loop at the end of the file |
| Data file | `notes.txt` (created on first "Add Note") |

### Python concepts demonstrated

- Functions and modular design
- `if-elif-else` and `while` / `for` loops
- Lists and `enumerate()`
- String methods: `strip()`, `split()`, `lower()`
- File handling with `open()` in modes `a`, `r` and `w`, using the `with` statement
- Exception handling with `try-except` (`ValueError`)
- `os.path.exists()` to check for the data file

## Source Code

```python
import os

FILE = "notes.txt"


def add_note():
    title = input("Enter note title: ")
    content = input("Enter note content: ")
    with open(FILE, "a") as f:
        f.write(title + "|" + content + "\n")
    print("Note added successfully!")


def view_notes():
    if not os.path.exists(FILE):
        print("No notes found!")
        return
    with open(FILE, "r") as f:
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
    with open(FILE, "r") as f:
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
    with open(FILE, "r") as f:
        notes = f.readlines()
    view_notes()
    try:
        number = int(input("\nEnter note number to delete: "))
        if 1 <= number <= len(notes):
            del notes[number - 1]
            with open(FILE, "w") as f:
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
```

## Testing

The program was tested with 13 test cases covering normal use, boundary conditions (no file, empty file, number out of range), wrong input (text instead of a number, wrong menu choice) and special input (empty keyword, `|` inside a title). **12 passed**, and 1 revealed a known limitation.

## Known Limitations

- A `|` character typed inside a **title** is treated as the separator, so the title is split incorrectly (e.g. title `A|B` is shown as title `A` with content `B|test`).
- Editing notes and searching inside note content are not supported.
- No passwords, encryption, GUI, database or cloud storage.

## Future Work

- Use the `csv` or `json` module to remove the `|` limitation
- Add an option to edit an existing note
- Add date and time, categories and tags to notes
- Search inside note content as well as the title
- Add password protection or encryption for private notes
- Build a GUI (Tkinter) or web version and store notes in SQLite

## References

- Eric Matthes, *Python Crash Course*, 3rd Edition, No Starch Press, 2023
- Al Sweigart, *Automate the Boring Stuff with Python*, 2nd Edition, No Starch Press, 2019
- Reema Thareja, *Python Programming Using Problem Solving Approach*, Oxford University Press, 2017
- [The Python Tutorial](https://docs.python.org/3/tutorial/)
- [Reading and Writing Files](https://docs.python.org/3/tutorial/inputoutput.html)
- [Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html)
- [os.path module](https://docs.python.org/3/library/os.path.html)
- Project Mentor
Mentored by: Mr. Satyaprakash Sethy

GitHub: @SATYAPRAKASHSETHY

Role: Python Mentor / Technical Guide
