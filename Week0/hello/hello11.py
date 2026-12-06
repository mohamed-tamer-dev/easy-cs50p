# Demonstrates defining a main function


def main():
    name = input("What's your name? ")
    hello(name)


def hello(to="world"):
    print("hello,", to)


main()

# Here, we created a function called main() to hold the main logic of our program, along with our custom hello(to) function.
# Inside main(), we call hello(name), and then we call main() at the very bottom to run the program.
# Why do we structure code like this?
# - More professional
# - More readable
# - Easier to organize and scale as your code grows
