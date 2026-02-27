def main():
    #get user input
    time_str = input("What time is it? ")

    # convert string to a float represent hour
    hours = convert(time_str)

    if 7.0 <= hours <= 8.0:
        print("breakfast time")
    elif 12.0 <= hours <= 13.0:
        print("lunch time")
    elif 18.0 <= hours <= 19.0:
        print("dinner time")


def convert(time):
    # standardize string: remove whitespace and handle lowercase for AM/PM
    time = time.strip().lower()

    # 12-hour format (e.g., "7:30 a.m." or "7:30 pm")
    if "am" in time or "pm" in time:
        # split into the numeric part and the period (am/pm)
        # replace "." to handle "a.m." vs "am"
        parts = time.replace(".", "").split()
        time_part = parts[0]
        period = parts[1]

        h, m = time_part.split(":")
        hours = int(h)
        minutes = int(m)

        # Logic for PM: Add 12 hours (unless it's 12 PM)
        if period == "pm" and hours != 12:
            hours += 12
        # Logic for AM: 12 AM is 0 hours
        if period == "am" and hours == 12:
            hours = 0

    # 24-hour format
    else:
        h, m = time.split(":")
        hours = int(h)
        minutes = int(m)

    return hours + (minutes / 60)

if __name__ == "__main__":
    main()
