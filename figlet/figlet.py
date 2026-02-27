# Expects zero or two command-line arguments:
# Zero if the user would like to output text in a random font.
# Two if the user would like to output text in a specific font, in which case the first of the two should be -f or --font, and the second of the two should be the name of the font.
# Prompts the user for a str of text.
# Outputs that text in the desired font.
# If the user provides two command-line arguments and the first is not -f or --font or the second is not the name of a font, the program should exit via sys.exit with an error message.

import sys
from pyfiglet import Figlet
import random

def main():
    # 1. Initialize Figlet
    figlet = Figlet()

    # 2. Check Command-Line Arguments
    # Zero arguments: Random font
    if len(sys.argv) == 1:
        font = random.choice(figlet.getFonts())
        figlet.setFont(font=font)

    # Two arguments: Specific font
    elif len(sys.argv) == 3:

        if sys.argv[1] not in ["-f", "--font"]:
            sys.exit("Invalid usage")

        font = sys.argv[2]

        # Check if the requested font exists
        if font not in figlet.getFonts():
            sys.exit("Invalid usage")

        figlet.setFont(font=font)

    # Any other number of arguments is invalid
    else:
        sys.exit("Invalid usage")

    # 3. Get input and render
    text = input("Input: ")
    print(figlet.renderText(text))

if __name__ == "__main__":
    main()
