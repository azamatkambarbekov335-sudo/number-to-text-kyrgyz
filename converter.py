"""Number <-> Kyrgyz text conversion functions."""

ONES = ["нөл", "бир", "эки", "үч", "төрт", "беш", "алты", "жети", "сегиз", "тогуз"]
TENS = ["", "он", "жыйырма", "отуз", "кырк", "элүү", "алтымыш", "жетимиш", "сексен", "токсон"]
HUNDRED = "жүз"
THOUSAND = "миң"
MILLION = "миллион"

MIN_NUMBER = 0
MAX_NUMBER = 1000000

# Spellings typed without Kyrgyz letters (ң, ү, ө) and their correct forms.
ALIASES = {
    "мин": "миң",
    "эллү": "элүү",
    "элуу": "элүү",
    "жуз": "жүз",
    "уч": "үч",
    "торт": "төрт",
    "нол": "нөл",
}


def clean_input(raw):
    """Remove spaces around and inside the number, and a leading plus sign."""
    text = raw.strip().replace(" ", "")
    if text.startswith("+"):
        text = text[1:]
    return text


def is_digits(text):
    """Return True if the text has only the characters 0-9."""
    if text == "":
        return False
    for ch in text:
        if ch not in "0123456789":
            return False
    return True


def parse_number(raw):
    """Turn user input into an integer. Returns (number, error_message)."""
    text = clean_input(raw)
    if text == "":
        return None, "empty input"
    if text.startswith("-"):
        return None, "negative numbers are not supported"
    if "." in text or "," in text:
        return None, "only whole numbers are supported"
    if not is_digits(text):
        return None, "'" + raw.strip() + "' is not a number"
    number = int(text)
    if number > MAX_NUMBER:
        return None, "number must be from " + str(MIN_NUMBER) + " to " + str(MAX_NUMBER)
    return number, ""


def convert_digit(digit):
    """Convert one digit (0-9) to its Kyrgyz word."""
    return ONES[digit]


def convert_tens(number):
    """Convert 1-99 to words. Returns an empty string for 0."""
    words = []
    tens = number // 10
    ones = number % 10
    if tens > 0:
        words.append(TENS[tens])
    if ones > 0:
        words.append(convert_digit(ones))
    return " ".join(words)


def convert_hundreds(number):
    """Convert 1-999 to words. Returns an empty string for 0."""
    words = []
    hundreds = number // 100
    rest = number % 100
    if hundreds == 1:
        words.append(HUNDRED)
    elif hundreds > 1:
        words.append(convert_digit(hundreds) + " " + HUNDRED)
    if rest > 0:
        words.append(convert_tens(rest))
    return " ".join(words)


def convert_thousands(number):
    """Convert 1-999999 to words. Returns an empty string for 0."""
    words = []
    thousands = number // 1000
    rest = number % 1000
    if thousands == 1:
        words.append(THOUSAND)
    elif thousands > 1:
        words.append(convert_hundreds(thousands) + " " + THOUSAND)
    if rest > 0:
        words.append(convert_hundreds(rest))
    return " ".join(words)


def number_to_text(number):
    """Convert an integer from 0 to 1000000 to Kyrgyz text."""
    if number == 0:
        return convert_digit(0)
    if number == MAX_NUMBER:
        return convert_digit(1) + " " + MILLION
    return convert_thousands(number)


def normalize_words(text):
    """Lowercase the text, split it into words and fix alias spellings."""
    words = []
    for word in text.lower().split():
        if word in ALIASES:
            word = ALIASES[word]
        words.append(word)
    return words


def text_to_number(text):
    """Convert Kyrgyz text back to an integer. Returns (number, error_message)."""
    words = normalize_words(text)
    if len(words) == 0:
        return None, "empty input"

    total = 0
    current = 0
    for word in words:
        if word in ONES:
            current += ONES.index(word)
        elif word in TENS:
            current += TENS.index(word) * 10
        elif word == HUNDRED:
            if current == 0:
                current = 100
            else:
                current *= 100
        elif word == THOUSAND:
            if current == 0:
                current = 1
            total += current * 1000
            current = 0
        elif word == MILLION:
            if current == 0:
                current = 1
            total += current * 1000000
            current = 0
        else:
            return None, "unknown word '" + word + "'"
    total += current

    # Check the word order: converting the result back must give the same text.
    typed = " ".join(words).replace("бир " + HUNDRED, HUNDRED)
    if typed.startswith("бир " + THOUSAND):
        typed = typed[4:]
    if total > MAX_NUMBER or number_to_text(total) != typed:
        return None, "'" + text.strip() + "' is not a correct Kyrgyz number"
    return total, ""


def convert_line(raw):
    """Convert one line: digits -> Kyrgyz text, Kyrgyz words -> digits."""
    text = raw.strip()
    is_words = text != "" and text.replace(" ", "").isalpha()
    if is_words:
        number, error = text_to_number(text)
        if error != "":
            return "Error: " + error
        return str(number)
    number, error = parse_number(text)
    if error != "":
        return "Error: " + error
    return number_to_text(number)
