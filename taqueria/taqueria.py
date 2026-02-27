# Promt user to place an order, prompting them for items, one per line, until the user inputs control-d (which is a common way of ending one’s input to a program).
# After each inputted item, display the total cost of all items inputted thus far, prefixed with a dollar sign ($) and formatted to two decimal places.
# Treat the user’s input case insensitively. Ignore any input that isn’t an item. Assume that every item on the menu will be titlecased.

def main():
    # Dictionary of menu items and their prices
    menu = {
        "Baja Taco": 4.25,
        "Burrito": 7.50,
        "Bowl": 8.50,
        "Nachos": 11.00,
        "Quesadilla": 8.50,
        "Super Burrito": 8.50,
        "Super Quesadilla": 9.50,
        "Taco": 3.00,
        "Tortilla Salad": 8.00
    }

    total = 0.0

    while True:
        try:
            # 1. Prompt for input inside the try block to catch Ctrl-D (EOFError)
            raw_input = input("Item: ")

            # 2. Normalize the input: remove whitespace and Title Case it
            item = raw_input.strip().title()

            # 3. Validation: Only update and print if the item is in the menu
            if item in menu:
                total += menu[item]
                # Display the running total formatted to 2 decimal places
                print(f"Total: ${total:.2f}")

        except EOFError:
            # 4. Handle Ctrl-D: print a newline and exit the loop cleanly
            print()
            break
        except KeyError:
            # Optional: handle unexpected dictionary errors, though 'if in' prevents this
            pass

if __name__ == "__main__":
    main()
