# display the question, nomalize text and compare
answer = input("What is the answer to the Great Question of Life, the Universe and Everything? ").lower().strip()
answer = answer.replace("-", " ")
answer = " ".join(answer.split())

if answer == "42" or answer == "forty two":
    print("Yes")
else:
    print("No")
