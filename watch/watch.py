# implement a function called parse that expects a str of HTML as input, extracts any YouTube URL that’s the value of a src attribute of an iframe element therein,
# and returns its shorter, shareable youtu.be equivalent as a str. Expect that any such URL will be in one of the formats below. Assume that the value of src will be surrounded by double quotes.
# And assume that the input will contain no more than one such URL. If the input does not contain any such URL at all, return None.
# Structure watch.py as follows, wherein you’re welcome to modify main and/or implement other functions as you see fit, but you may not import any other libraries. You’re welcome, but not required, to use re and/or sys.

import re
import sys

def main():
    print(parse(input("HTML: ")))

def parse(html):
    # Regex pattern
    #<iframe[^>]+       matches the start of the iframe tag and any attributes before 'src'
    # src="             matches the literal start of the source attribute
    # https?://         matches http or https (the '?' makes 's' optional)
    # (?:www\.)?        non-capturing group that optionally matches 'www.'
    # youtube\.com/embed/   matches the specific embed domain required
    # ([a-zA-Z0-9_-]+)      Capturing Group: matches the video ID (letters, numbers, underscores, hyphens)
    # "                     matches the closing quote of the src attribute

    # Extract and transform
    match = re.search(r'<iframe[^>]+src="https?://(?:www\.)?youtube\.com/embed/([a-zA-Z0-9_-]+)"', html)
    # return shorter version using captured group (1)
    if match:
        return f"https://youtu.be/{match.group(1)}"

    return None


if __name__ == "__main__":
    main()

