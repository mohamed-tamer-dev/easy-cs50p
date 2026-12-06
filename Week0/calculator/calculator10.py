# Demonstrates formatting after the decimal place

x = int(input("What's x? "))
y = int(input("What's y? "))

z = x / y

print(f"{z:.2f}")

# This achieves the same result as calculator9.py by displaying only the first 2 decimal places, using an f-string instead of round().
# You can learn more in Python’s documentation of float https://docs.python.org/3/library/functions.html?highlight=float#float.