#prompts the user for a time and outputs If it’s not time for a meal, don’t output anything..user’s input will be formatted in 24-hour

def main():

    time = input("What time is it? ")
    hours = convert(time)

# breakfast between 7:00 and 8:00, lunch between 12:00 and 13:00, and dinner between 18:00 and 19:00

    if 7 <= hours <= 8:
        print("breakfast time")
    elif 12 <= hours <= 13:
        print("lunch time")
    elif 18 <= hours <= 19:
        print("dinner time")


def convert(time):  # add support for 12-hour times

    time = time.strip().lower()

    if "am" in time or "pm" in time:
        time, period = time.replace(".", "").split()
        hours, minutes = time.split(":")
        hours = int(hours)
        minutes = int(minutes)

        if period == "pm" and hours != 12:
            hours += 12
        if period == "am" and hours == 12:
            hours = 0

    else:
        hours, minutes = time.split(":")
        hours = int(hours)
        minutes = int(minutes)

        return (hours) + (minutes) / 60


if __name__ == "__main__":
    main()
