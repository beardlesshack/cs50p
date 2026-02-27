# re.search(pattern, string, flags=0)
import re

email = input("What's email? ").srtip()

if re.search(r".+@.+\.edu", email): # (r")raw string not to interpret \ as escape char but read next char raw
    print("Valid")
else:
    print("Invalid")
