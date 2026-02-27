# Appends to a file "a" and add new line \n after name

name = input("What's your name? ")

file = open("names.txt", "a") # "a" appends to file
file.write(f"{name}\n")
file.close()
