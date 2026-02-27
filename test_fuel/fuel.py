# reimplement Fuel Gauge from Problem Set 3, restructuring your code per the below, wherein:
# convert expects a str in X/Y format as input, wherein X is a non-negative integer and Y is a positive integer, and returns that fraction as a percentage rounded to the nearest int
# between 0 and 100, inclusive. If X and/or Y is not an integer, or if X is greater than Y, then convert should raise a ValueError. If Y is 0, then convert should raise a ZeroDivisionError.
# gauge expects an int and returns a str that is:
# "E" if that int is less than or equal to 1,
# "F" if that int is greater than or equal to 99,
# and "Z%" otherwise, wherein Z is that same int.

def main():

    while True:
        try:
            fraction = input("Fraction: ")
            percentage = convert(fraction)
            print(gauge(percentage))

            break
        except (ValueError, ZeroDivisionError):
            pass

def convert(fraction):
    try:
        x, y = fraction.split("/")
        x = int(x)
        y = int(y)
    except ValueError:
        raise ValueError

    if y == 0:
        raise ZeroDivisionError

    if x < 0 or y < 0 or x > y:
        raise ValueError

    return int(round(x / y) * 100)

def gauge(percentage):
    if percentage <= 1:
        return "E"

    elif percentage >= 99:
        return "F"

    else:
        return f"{percentage}%"

if __name__ == "__main__":
    main()
