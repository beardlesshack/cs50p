# prompts the user for items, one per line, until the user inputs control-d (which is a common way of ending one’s input to a program).
# Then output the user’s grocery list in all uppercase, sorted alphabetically by item,
# prefixing each line with the number of times the user inputted that item. No need to
# pluralize the items. Treat the user’s input case-insensitively.

def main():

    items = {}

    while True:
        try:
            # 1. Prompt for input and normalize
            item = input().strip().lower()

            # 2. Add item to dictionary or increment count
            # .get(item, 0) looks for the item; if not found, it starts at 0
            if item:
                items[item] = items.get(item, 0) + 1

        except EOFError:
            # 3. Handle Ctrl-D by breaking the loop and moving to printing
            # print a newline just to keep the terminal clean
            print()
            break

    # 4. Sort alphabetically and print
    # sorted(items) returns a list of the keys in alphabetical order
    for item in sorted(items):
        # Access the count using items[item]
        # Use .upper() to meet the requirement for uppercase output
        print(f"{items[item]} {item.upper()}")

if __name__ == "__main__":
    main()
