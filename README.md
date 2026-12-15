# Number to Text Converter (Kyrgyz)

**1-Project: String** — "Programming language - Python" course, IMSU.
Author: Azamat Kambarbekov (AI26005)

- Presentation: [Number-to-Text-Converter.pptx](presentation/Number-to-Text-Converter.pptx)
- Video: VIDEO_LINK_HERE

## Overview

The program converts a number from 0 to 1 000 000 into its written form in the Kyrgyz language.

```
19856  ->  он тогуз миң сегиз жүз элүү алты
```

It can also do the opposite (Kyrgyz words -> number), convert a whole file at once and run its own test cases.

### Features

| Menu option | What it does |
|---|---|
| 1. Number -> text | Reads a number and prints it in Kyrgyz words |
| 2. Text -> number | Reads Kyrgyz words and prints the number (my own extra feature) |
| 3. Convert numbers from a file | Reads an input file line by line and writes the results to an output file |
| 4. Run test cases | Runs all tests from the `tests` folder and prints PASS / FAIL |

### Design

The project is split into four small modules, 24 functions in total:

| File | Functions | Role |
|---|---|---|
| `converter.py` | 11 | All conversion logic and input checking |
| `file_utils.py` | 3 | Reading and writing UTF-8 text files |
| `main.py` | 7 | Menu and file mode |
| `run_tests.py` | 3 | Test runner |

`main.py` only talks to the user. It never builds the words itself — it calls functions from `converter.py`. Because of this the same functions are used by the menu, by the file mode and by the tests.

### Challenges

- **Kyrgyz rules for "one".** 100 is `жүз` and 1000 is `миң`, not `бир жүз` / `бир миң`. But 21 000 is `жыйырма бир миң`, so `бир` cannot be removed everywhere. I solved it with separate `if hundreds == 1` and `if thousands == 1` branches.
- **Zero.** `нөл` is printed only for the number 0. Inside other numbers zero digits are skipped (1001 -> `миң бир`).
- **Messy input.** The user can type `19 856`, `007`, `+15`, `-5`, `12.5` or `abc`. `clean_input` and `parse_number` clean the string and return a clear error message instead of crashing.
- **Kyrgyz letters.** Not every keyboard has `ң`, `ү`, `ө`. For the text -> number mode I added a dictionary of aliases, so `мин`, `жуз`, `эллү` are understood as `миң`, `жүз`, `элүү`.
- **Wrong word order.** `беш беш` consists of correct words but is not a number. After parsing, the program converts the result back to text and compares it with the input.
- **Encoding.** All files are opened with `encoding="utf-8"`, otherwise Kyrgyz letters break on Windows.

### Possible improvements

- Support numbers bigger than one million (`миллиард`).
- Support negative and decimal numbers.
- Ordinal numbers (`биринчи`, `экинчи`).
- Other languages (Russian, English) using the same structure.
- A graphical interface.

## Algorithms and data structures

**Data structures**

- `ONES` — list of 10 words; the digit is the index (`ONES[7]` -> `жети`).
- `TENS` — list of 10 words for 10, 20 ... 90.
- `ALIASES` — dictionary `wrong spelling -> correct spelling`.
- Lists of words that are joined with `" ".join(words)`.

**Number -> text** (splitting the number with `//` and `%`)

```
19856
 thousands = 19856 // 1000 = 19   -> convert_hundreds(19)  -> "он тогуз" + "миң"
 rest      = 19856 %  1000 = 856  -> convert_hundreds(856)
     hundreds = 856 // 100 = 8    -> "сегиз жүз"
     rest     = 856 %  100 = 56   -> convert_tens(56)
         tens = 5 -> "элүү",  ones = 6 -> "алты"
 result: "он тогуз миң сегиз жүз элүү алты"
```

Each function handles one level and calls the smaller one:
`number_to_text` -> `convert_thousands` -> `convert_hundreds` -> `convert_tens` -> `convert_digit`.

**Text -> number** (one pass over the words with two accumulators)

- `current` collects the part before `миң`; `total` collects the final answer.
- digit word: `current += digit`; tens word: `current += tens * 10`
- `жүз`: `current *= 100` (or `current = 100` if there was no digit before it)
- `миң`: `total += current * 1000`, then `current = 0`
- at the end the result is converted back to text to check the word order.

**String processing used:** `strip`, `replace`, `split`, `join`, `lower`, `startswith`, `isalpha`, slicing, character-by-character checks.

## How to run

Python 3 is required, no extra libraries.

```
python main.py                         # menu
python main.py input.txt output.txt    # convert a file at once
python run_tests.py                    # run all test cases
```

## Test files

12 test cases in the `tests` folder. Every test is a pair `inputNN.txt` / `outputNN.txt`.

| Test | What it checks |
|---|---|
| 01 | Single digits 0-9 |
| 02 | Tens: 10, 11, 19, 20, 50, 99 |
| 03 | Hundreds: 100, 101, 110, 256, 900, 999 |
| 04 | Thousands: 1000, 1001, 1100, 2026, 9999 |
| 05 | The example from the task: 19856 |
| 06 | Big numbers: 10000 ... 999999 |
| 07 | Borders of the range: 0 and 1000000 |
| 08 | Input formatting: spaces, leading zeros, plus sign |
| 09 | Wrong input: letters, decimal, negative, empty line, too big |
| 10 | Text -> number |
| 11 | Text -> number with alias spellings and capital letters |
| 12 | Text -> number with wrong text |

## Screenshots

Menu mode:

![Menu](screenshots/menu.png)

File mode:

![File mode](screenshots/file_mode.png)

Test cases:

![Tests](screenshots/tests.png)

## Note about spelling

The example in the task is written as `он тогуз мин сегиз жүз эллү алты`. The program prints the standard Kyrgyz spelling `миң` and `элүү`, and accepts both spellings as input.
