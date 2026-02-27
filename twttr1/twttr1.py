# prompts the user for a str of text and then outputs that same text but with all vowels (A, E, I, O, and U) omitted, whether inputted in uppercase or lowercase.

# 1. Prompt user for input
text = input("Input: ")

# 2. Initialize an empty string to store the consonants
result = ""

# 3. Iterate through each character
for char in text:
    # If the lowercase version of the char is NOT in our vowel string
    if char.lower() not in "aeiou":
        # add each consonant (preserving its case) to the result
        result += char

# 4. Print final result
print("Output:", result)



# Alt (pythonic)versoin: print("".join(c for c in input("Input: ") if c.lower() not in "aeiou"))




