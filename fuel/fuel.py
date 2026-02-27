# Prompt user for a fraction, formatted as X/Y, wherein each of X and Y is a positive integer, and then outputs, as a percentage rounded to the nearest integer,
# How much fuel is in the tank. If, though, 1% or less remains, output E instead to indicate that the tank is essentially empty. And if 99% or more remains,
# Output F instead to indicate that the tank is essentially full.
# If, though, X or Y is not an integer, X is greater than Y, or Y is 0, instead prompt the user again.
# (It is not necessary for Y to be 4.) Be sure to catch any exceptions like ValueError or ZeroDivisionError

while True:

    try:
        fraction = input("Fraction: ")
        x, y = fraction.split("/")

        x = int(x)
        y = int(y)

        if y == 0 or x > y or x < 0:
            raise ValueError # No neg numbers

        # Calculate percentage
        percent = round((x / y) * 100)
        break # Exits the loop if valid

    except (ValueError, ZeroDivisionError):
        # If input isn't an integer, no "/", or Y is 0, ,, pass to loop again
        pass

# Output results based on percentage
if percent <= 1:
    print("E")
elif percent >= 99:
    print("F")
else:
    print(f"{percent}%")
