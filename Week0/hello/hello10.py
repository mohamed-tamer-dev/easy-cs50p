# Demonstrates defining a function with a parameter with a default value


def hello(to="world"):
    print("hello,", to)


hello()
name = input("What's your name? ")
hello(name)

# This is the same as hello9.py, except we gave the parameter "to" a default value of "world".
# That way, if you call hello() without passing an argument, it automatically falls back to the default and prints "hello, world"!
