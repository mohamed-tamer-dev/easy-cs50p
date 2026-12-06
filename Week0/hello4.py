# Demonstrates a function with a positional argument and a named argument

name = input("What's your name? ")
print("hello, ", end="")
print(name)

# First of all, what is "end"? By default, end="\n" (a newline character), which moves the cursor to the next line after printing.
# Setting end="" removes that newline so both print() statements stay on the same line—or if you change it to end="67", it will print like this:
# "hello, 67Example"
# Similarly, "sep" controls the default separator (a single space) when printing multiple arguments separated by a comma, and you can customize it just like end="".
# You can learn more in Python’s documentation on print https://docs.python.org/3/library/functions.html#print.