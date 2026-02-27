# implement a program that expects exactly one command-line argument, the name (or path) of a CSV file in Pinocchio’s format, and outputs a table formatted as ASCII art using tabulate,
# a package on PyPI at pypi.org/project/tabulate. Format the table using the library’s grid format. If the user does not specify exactly one command-line argument,
# or if the specified file’s name does not end in .csv, or if the specified file does not exist, the program should instead exit via sys.exit.
import csv
import sys
from tabulate import tabulate


filename = sys.argv[1]


def main():

    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")

    if len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    filename = sys.argv[1]

    if not filename.endswith(".csv"):
        sys.exit("Not a CSV file")

    # Open and read

    try:
        with open(filename) as file:
            reader = csv.DictReader(file)
            rows = list(reader)

    except FileNotFoundError:
        sys.exit("File does not exist")

     # Output table
    print(tabulate(rows, headers="keys",tablefmt="grid"))


if __name__ == "__main__":
    main()
