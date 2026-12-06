# Demonstrates (unintended) concatenation of strings

# Prompt user for two integers
x = input("What's x? ")
y = input("What's y? ")

# Print sum
z = x + y
print(z)

# x is a variable that asks the user to input a number, and y does the same.
# However, there is a problem: input() always returns user input as a string (text), not a number.
# Because they are strings, + joins (concatenates) them together instead of adding them mathematically (e.g., "1" + "2" becomes "12").
# To fix this, we need to convert the inputs using the int() function, which will appear in calculator2.py.

# Notes:
# str = String (text)
# int = Integer (whole number)
