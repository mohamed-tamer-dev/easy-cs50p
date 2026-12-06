# Demonstrates nesting of function calls

x = int(input("What's x? "))
y = int(input("What's y? "))

z = x + y

print(z)

# This is a cleaner, more "pro" way to do the same thing as calculator2.py.
# Instead of converting the variables later on line 6, we nest input() directly inside int() to convert the user's input right away.

# Notes:
# str = String (text)
# int = Integer (whole number)
# You can learn more in Python’s documentation of int https://docs.python.org/3/library/functions.html?highlight=float#int.