"""Runs the test cases from the tests folder.

Every test is a pair of files: inputNN.txt and outputNN.txt.
"""

import os
import sys

from converter import convert_line
from file_utils import read_lines


def find_test_numbers(folder):
    """Return the sorted list of test numbers found in the folder."""
    numbers = []
    for name in os.listdir(folder):
        if name.startswith("input") and name.endswith(".txt"):
            numbers.append(name[5:-4])
    numbers.sort()
    return numbers


def run_test(folder, number):
    """Run one test. Returns True if the result matches the expected output."""
    inputs = read_lines(os.path.join(folder, "input" + number + ".txt"))
    expected = read_lines(os.path.join(folder, "output" + number + ".txt"))
    actual = []
    for line in inputs:
        actual.append(convert_line(line))
    return actual == expected


def run_all_tests(folder):
    """Run every test and print PASS or FAIL for each one."""
    passed = 0
    numbers = find_test_numbers(folder)
    for number in numbers:
        if run_test(folder, number):
            print("Test " + number + ": PASS")
            passed += 1
        else:
            print("Test " + number + ": FAIL")
    print("Passed " + str(passed) + " of " + str(len(numbers)))
    return passed == len(numbers)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    run_all_tests("tests")
