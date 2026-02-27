# prompt the user for a vanity plate and then output Valid if meets all of the requirements or Invalid if it does not.
# Assume that any letters in the user’s input will be uppercase.
# Structure your program per the below, wherein is_valid returns True if (s) meets all requirements and False if it does not.
# Assume that s will be a str.

def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):

    if not (2 <=len(s) <= 6):
        return False
    if not s[0].isalpha() or not s[1].isalpha:
        return False
    if not s.isalnum():
        return False

    for i in range(len(s)):
        if s[i].isdigit():
            if s[i] == "0":
                return False
            if not s[i:].isdigit():
                return False
            break
    return True

if __name__ == "__main__":
    main()
