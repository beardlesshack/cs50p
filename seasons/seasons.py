# implement a program that prompts the user for their date of birth in YYYY-MM-DD format and then prints how old they are in minutes, rounded to the nearest integer,
# using English words instead of numerals, just like the song from Rent, without any and between words. Since a user might not know the time at which they were born, assume,
# for simplicity, that the user was born at midnight (i.e., 00:00:00) on that date. And assume that the current time is also midnight. In other words, even if the user runs the program at noon,
# assume that it’s actually midnight, on the same date. Use datetime.date.today to get today’s date
import sys
from datetime import date
import inflect

def main():

    dob = input("Date of Birth: ")

    try:
        year, month, day = map(int, dob.split("-")) # convert spilt strings to integers
        birth = date(year, month, day)
    except ValueError:
        sys.exit("Invalid date")

    today = date.today()

    days = (today - birth).days
    minutes = days * 24 * 60

    p = inflect.engine()
    words = p.number_to_words(minutes, andword="") # andword="" removes the "and" (e.g., "five hundred and twenty-five thousand")

    print(words.capitalize() + " minutes") # capitalize() ensures only the first letter of the whole string is uppercase

if __name__ == "__main__":
    main()

