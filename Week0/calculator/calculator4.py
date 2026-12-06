# Demonstrates conversion of str to float

x = float(input("What's x? "))
y = float(input("What's y? "))

z = x + y

print(z)

# float() converts the input into a floating-point number (a number with a decimal point).
# Even if you type a whole number like 3, it stores it as 3.0.
# It also allows you to calculate decimal numbers like 3.5 + 4.3 = 7.8, whereas using int() on a decimal would crash with a ValueError.

# Notes:
# float = Floating-point number (decimal)
