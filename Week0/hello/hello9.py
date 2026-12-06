# Demonstrates defining a function with a parameter


def hello(to):
    print("hello,", to)


name = input("What's your name? ")
hello(name)

# Let's say you want to create a function that says hello to whatever name the user enters.
# In def hello(to):, "to" is a parameter (a placeholder variable) that gets used inside print("hello,", to)—you can name it whatever you want!
# Because "to" is just a placeholder, when you call hello(name), Python passes the value of "name" into "to".
# So instead of printing the word "to", it prints print("hello,", name)!
