# implement a function called convert that expects a str in any of the 12-hour formats below and returns the corresponding str in 24-hour format (i.e., 9:00 to 17:00).
# Expect that AM and PM will be capitalized (with no periods therein) and that there will be a space before each. Assume that these times are representative of actual times,
# not necessarily 9:00 AM and 5:00 PM specifically.
# Raise a ValueError instead if the input to convert is not in either of those formats or if either time is invalid (e.g., 12:60 AM, 13:00 PM, etc.).
# But do not assume that someone’s hours will start ante meridiem and end post meridiem; someone might work late and even long hours (e.g., 5:00 PM to 9:00 AM).

import re
import sys

def main():
    print(convert(input("Hours: ")))


def convert(s):

    regex = r"^(\d{1,2})(?::([0-5]\d))? (AM|PM) to (\d{1,2})(?::([0-5]\d))? (AM|PM)$"

    match = re.search(regex, s)

    if not match:
        raise ValueError

    # groups (9, 00, AM, 5, 00, PM)
    h1, m1, p1, h2, m2, p2 = match.groups()

    # if minutes are none (9AM) default to (00)
    m1 = m1 if m1 else "00"
    m2 = m2 if m2 else "00"

    # convert and validate
    h1 = int(h1)
    h2 = int(h2)

    # Validate hour range
    if h1 < 1 or h1 > 12 or h2 < 1 or h2 > 12:
        raise ValueError

    if p1 == "PM" and h1 != 12:
        h1 += 12
    if p1 == "AM" and h1 == 12:
        h1 = 0

    if p2 == "PM" and h2 != 12:
        h2 += 12
    if p2 == "AM" and h2 == 12:
        h2 = 0

    return f"{h1:02}:{m1} to {h2:02}:{m2}"

if __name__ == "__main__":
    main()
