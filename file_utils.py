"""Reading and writing text files."""

import os


def file_exists(path):
    """Return True if the file exists."""
    return os.path.isfile(path)


def read_lines(path):
    """Read a UTF-8 text file and return its lines without line endings."""
    lines = []
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            lines.append(line.rstrip("\n").rstrip("\r"))
    return lines


def write_lines(path, lines):
    """Write the lines to a UTF-8 text file."""
    with open(path, "w", encoding="utf-8") as file:
        for line in lines:
            file.write(line + "\n")
