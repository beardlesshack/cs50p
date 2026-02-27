# program that expects exactly two command-line arguments:
# in sys.argv[1], the name (or path) of a JPEG or PNG to read (i.e., open) as input
# in sys.argv[2], the name (or path) of a JPEG or PNG to write (i.e., save) as output
# program should then overlay shirt.png (which has a transparent background) on the input after resizing and cropping the input to be the same size, saving the result as its output.
# Open the input with Image.open, per pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.open, resize and crop the input with ImageOps.fit, per pillow.readthedocs.io/en/stable/reference/ImageOps.html#PIL.ImageOps.fit,
# using default values for method, bleed, and centering, overlay the shirt with Image.paste, per pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Image.paste, and save the result with
# Image.save, per pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Image.save.
# program should instead exit via sys.exit: not specify exactly two command-line arguments, input’s and output’s names do not end in .jpg, .jpeg, or .png, case-insensitively,
#  input’s name does not have the same extension as the output’s name, or the specified input does not exist.
import os
import sys
from PIL import Image, ImageOps

def main():

    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")

    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    # Validate extensions
    valid_ext = (".jpg", ".jpeg", ".png")

    if not input_file.lower().endswith(valid_ext):
        sys.exit("Invalid input")

    if not output_file.lower().endswith(valid_ext):
        sys.exit("Invalid output")

    # Matching extensions
   # if input_file.split(".")[-1].lower() != output_file.split(".")[-1].lower():
    #    sys.exit("Input and output have different extensions")

    # Robust matching of extensions .jpg vs .jpeg
    ext_input = os.path.splitext(input_file)[1].lower()
    ext_output = os.path.splitext(output_file)[1].lower()

    normalized_input = ".jpg" if ext_input == ".jpeg" else ext_input
    normalized_output = ".jpg" if ext_output == ".jpeg" else ext_output

    if normalized_input != normalized_output:
        sys.exit("Input and output have different extensions")

    # Processing image
    try:
        with Image.open(input_file) as photo, Image.open("shirt.png") as shirt:
            resized = ImageOps.fit(photo, shirt.size)
            resized.paste(shirt, shirt)
            resized.save(output_file)

    except FileNotFoundError:
        sys.exit("Input does not exist")

if __name__ == "__main__":
    main()
