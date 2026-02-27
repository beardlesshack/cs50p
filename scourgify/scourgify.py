# user to provide two command-line arguments
# the name of an existing CSV file to read as input, whose columns are assumed to be, in order, name and house, and
# the name of a new CSV to write as output, whose columns should be, in order, first, last, and house.
# Converts that input to that output, splitting each name into a first name and last name. Assume that each student will have both a first name and last name.
# If the user does not provide exactly two command-line arguments, or if the first cannot be read, the program should exit via sys.exit with an error message.
# Run your program with python scourgify.py before.csv after.csv. Assuming before.csv exists, your program should create a new file, after.csv, whose columns should be, in order, first, last, and house.
import csv
import sys


def main():

    if len(sys.argv) != 3:
        sys.exit("Useage: python scourgify.py before.csv after.csv")
   # if len(sys.argv) < 3:
    #  sys.exit("Too few command-line arguments")

    # elif len(sys.argv) > 3:
       # sys.exit("Too many command-line arguments")

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    # open input and output files
    try:
        with open(input_file, newline="") as infile:
            reader = csv.DictReader(infile)

                # define output structure
            with open(output_file, "w", newline="") as outfile:
                writer = csv.DictWriter(outfile, fieldnames=["first", "last", "house"])
                writer.writeheader()

                # split name input into two variables
                for row in reader:
                    last, first = row["name"].split(", ")

                # write split data in row
                    writer.writerow({
                        "first": first,
                        "last": last,
                        "house": row["house"]
                    })

    except FileNotFoundError:
        sys.exit(f"Could not read {input_file}")


if __name__ == "__main__":
    main()
