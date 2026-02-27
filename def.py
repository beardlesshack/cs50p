#def hello(to):
    #print("Hello,", to)

#name = input("Whats your name? ")
#name = name.title()
#hello(name)
#print(name)


# Create our own function
def hello(to="world"):
    print("hello,", to)


# Output using our own function
name = input("What's your name? ")
hello(name)

# Output without passing the expected arguments
hello()


# call main function
def main():

    # Output using our own function
    name = input("What's your name? ")
    name = name.title()
    hello(name)

    # Output without passing the expected arguments
    hello()


# Create our own function
def hello(to="slim"):
    print("hello,", to)


main()
