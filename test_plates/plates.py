# reimplement Vanity Plates from Problem Set 2, restructuring your code per the below, wherein is_valid still
# expects a str as input and returns True if that str meets all requirements and False if it does not,
# but main is only called if the value of __name__ is "__main__":


def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):

    if not (2 <=len(s) <= 6):
        return False
    if not s[0].isalpha() or not s[1].isalpha():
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
