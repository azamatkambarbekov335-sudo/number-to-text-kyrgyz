"""Number to Text Converter (Kyrgyz language).

Run with a menu:        python main.py
Convert a file at once: python main.py input.txt output.txt
"""

import sys

from converter import convert_line, number_to_text, parse_number, text_to_number
from file_utils import file_exists, read_lines, write_lines
from run_tests import run_all_tests


def show_menu():
    """Print the main menu."""
    print()
    print("=== Number to Text Converter (Kyrgyz) ===")
    print("1. Number -> text")
    print("2. Text -> number")
    print("3. Convert numbers from a file")
    print("4. Run test cases")
    print("0. Exit")


def menu_number_to_text():
    """Ask for a number and print it in Kyrgyz words."""
    raw = input("Enter a number (0 - 1000000): ")
    number, error = parse_number(raw)
    if error != "":
        print("Error: " + error)
    else:
        print(number_to_text(number))


def menu_text_to_number():
    """Ask for Kyrgyz words and print the number."""
    raw = input("Enter a number in Kyrgyz words: ")
    number, error = text_to_number(raw)
    if error != "":
        print("Error: " + error)
    else:
        print(number)


def convert_file(input_path, output_path):
    """Convert every line of the input file and save the results."""
    if not file_exists(input_path):
        print("Error: file '" + input_path + "' not found")
        return False
    results = []
    for line in read_lines(input_path):
        results.append(convert_line(line))
    write_lines(output_path, results)
    print("Converted " + str(len(results)) + " lines -> " + output_path)
    return True


def menu_convert_file():
    """Ask for file names and convert the file."""
    input_path = input("Input file: ").strip()
    output_path = input("Output file: ").strip()
    if output_path == "":
        output_path = "output.txt"
    convert_file(input_path, output_path)


def run_menu():
    """Show the menu until the user chooses to exit."""
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()
        if choice == "1":
            menu_number_to_text()
        elif choice == "2":
            menu_text_to_number()
        elif choice == "3":
            menu_convert_file()
        elif choice == "4":
            run_all_tests("tests")
        elif choice == "0":
            print("Bye!")
            break
        else:
            print("Unknown option, try again")


def main():
    """Start in file mode if two file names are given, otherwise show the menu."""
    # Kyrgyz letters need UTF-8 when the output is not a normal console.
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) == 3:
        convert_file(sys.argv[1], sys.argv[2])
    else:
        run_menu()


if __name__ == "__main__":
    main()
