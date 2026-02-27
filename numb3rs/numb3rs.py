# implement a function called validate that expects an IPv4 address as input as a str and then returns True or False, respectively, if that input is a valid IPv4 address or not.
# Structure numb3rs.py as follows, wherein you’re welcome to modify main and/or implement other functions as you see fit, but you may not import any other libraries. You’re welcome, but not required, to use re and/or sys.
# Either before or after you implement validate in numb3rs.py, additionally implement, in a file called test_numb3rs.py, two or more functions that collectively test your implementation of validate thoroughly,
# each of whose names should begin with test_ so that you can execute your tests with: pytest test_numb3rs.py
# ecause backslashes in regular expressions could be mistaken for escape sequences (like \n), best to use Python’s raw string notation for regular expression patterns, else pytest will warn with DeprecationWarning:
# invalid escape sequence. Just as format strings are prefixed with f, so are raw strings prefixed with r

import re
import sys

def main():
    print(validate(input("IPv4 Address: ")))

def validate(ip):
    if not re.fullmatch(r"\d+\.\d+\.\d+\.d+", ip):
        return False

    for part in ip.split("."):
        if not (0 <= int(part) <= 255):
            return False

    return True




















#def validate(ip):
    # Group restrictions ###.###.###.###
     #if not re.fullmatch(r"(\d+)\.(\d+)\.(\d+)\.(\d+)", ip):
         #return False
    # Split and check groups
     #parts = ip.split(".")

     #for part in parts:
    # No leading zero
        #if len(part) > 1 and part.startswith("0"):
            #return False

    # Check range 0-255
        #if not (0 <= int(part) <= 255):
            #return False

        #return True

if __name__ == "__main__":
    main()
