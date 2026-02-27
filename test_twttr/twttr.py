# restructuring your code per the below, wherein shorten expects a str as input and returns that same str but with all vowels (A, E, I, O, and U) omitted, whether inputted in uppercase or lowercase.
# Then, in a file called test_twttr.py, implement one or more functions that collectively test your implementation of shorten thoroughly, each of whose names should begin with test_ so that you can execute your tests with:

def main():
    answer = input("Input: ")
    print(shorten(answer))

def shorten(word):
    vowels = "aeiouAEIOU"
    result = ""

    for char in word:
        if char not in vowels:
            result += char

    return result

if __name__ == "__main__":
    main()
