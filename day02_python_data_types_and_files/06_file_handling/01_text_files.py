# File: 06_file_handling/01_text_files.py
# Topic: Text files - open, read, write, append
# Run from anywhere:  python 06_file_handling/01_text_files.py

from pathlib import Path
# Path(__file__) = this file. .parent.parent = the main folder. So the code works from any folder.
DATA = Path(__file__).resolve().parent.parent / "data"
OUT = Path(__file__).resolve().parent.parent / "output"
OUT.mkdir(exist_ok=True)

# Modes: "r" = read, "w" = write (makes new / ERASES old), "a" = append (add at end)
# 'with' closes the file automatically, even if an error happens.

with open(OUT / "my_notes.txt", "w") as f:
    f.write("Day 2: Python data types\n")
    f.write("List, tuple, set, dict\n")

with open(OUT / "my_notes.txt", "a") as f:
    f.write("Next: file handling\n")

with open(OUT / "my_notes.txt", "r") as f:
    print(f.read())

# Read a file line by line (good for big files)
with open(DATA / "store_notes.txt", "r", encoding="utf-8") as f:
    for line_no, line in enumerate(f, start=1):
        print(line_no, line.strip())     # strip() removes the newline at the end

# readlines() gives a LIST of lines
with open(DATA / "store_notes.txt", encoding="utf-8") as f:
    lines = f.readlines()
print("Lines in file:", len(lines))
