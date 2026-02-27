# convert from camelCase and print snake_case
camel = input("camelCase: ").strip()
snake = ""
for char in camel: # If character is uppercase add an underscore and the lowercase version
    if char.isupper():
        snake += "_" + char.lower()
    else: # If the character is already lowercase, just add it to the string
        snake += char
print("snake_case: ", snake)
