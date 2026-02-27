# prompts the user for names, one per line, until the user inputs control-d. Assume that the user will input at least one name.
# Then bid adieu to those names, separating two names with one and, three names with two commas and one and, and 𝑛 names with 𝑛 −1 commas and one and,

import inflect

def main():
    # 1. Initialize the inflect engine
    p = inflect.engine()
    names = []

    # 2. Collect names until Control-D (EOFError)
    try:
        while True:
            name = input("Name: ")
            # Only add if the name isn't empty
            if name:
                names.append(name)
    except EOFError:
        # 3. Print a newline so the output starts on a fresh line after Ctrl-D
        print()
        pass

    # 4. Use p.join() to handle formatting:
    
    # 1 name: "Name"
    # 2 names: "Name1 and Name2"
    # 3 names: "Name1, Name2, and Name3"
    if names:
        print(f"Adieu, adieu, to {p.join(names)}")

# 5. Execute the main function
if __name__ == "__main__":
    main()
