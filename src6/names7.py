# Appends names to a list for sorting

names = []

with open("names.txt") as file:
    for line in file:
        names.append(line.rstrip())

for name in sorted(names):
    print(f"hello, {name}")


# just sorting

with open("names.txt") as file:
    for line in sorted(file):
        print(f"Hello,", line.rstrip())
