# program that expects exactly one command-line argument, the name (or path) of a Python file, and outputs the number of lines of code in that file, excluding comments and blank lines.
# If the user does not specify exactly one command-line argument, or if the specified file’s name does not end in .py, or if the specified file does not exist, the program should instead exit via sys.exit.
# Assume that any line that starts with #, optionally preceded by whitespace, is a comment. (A docstring should not be considered a comment.) Assume that any line that only contains whitespace is blank.

import sys

def main():

    # Check command line arg is valid.. [0] is script name [1] is file name
    if len(sys.argv) != 2:
        sys.exit("Usage: python lines.py file.py")

    filename = sys.argv[1]
    # Check file is .py or displsy error
    if not filename.endswith(".py"):
        sys.exit("Not a Python file")

    # If .py open and count each line in file, strip
    try:
        with open(filename) as file: # automatically closes file
            count = 0
            for line in file:
                line = line.strip()

                if line == "":
                    continue
                if line.startswith("#"):
                    continue

                count += 1

        print(count)

    except FileNotFoundError:
        sys.exit("File does not exist")

if __name__ == "__main__":
    main()
