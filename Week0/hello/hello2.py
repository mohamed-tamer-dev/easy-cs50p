# Demonstrates concatenation of strings

name = input("What's your name? ")
print("hello, " + name)

# Okay, this is a great simple example of how to actually use user input!
# First, you store the user's input in the variable "name", and then pass it into the print() function.
# BUT WAIT—did you notice something cool in print("hello, " + name)?
# We didn't put quotes around "name", because Python would have treated it as plain text (a string) instead of a variable.
# Instead, we closed the quotes after "hello, ", added a + operator (which joins strings together), and typed name.
# ISN'T THIS SIMPLE?! Bruh, Python is easy :)
