# Demonstrates rounding after the decimal point

x = float(input("What's x? "))
y = float(input("What's y? "))

z = round(x / y, 2)

print(z)

# The ", 2" inside round(x / y, 2) tells Python to round the result to 2 decimal places.
# This keeps the output clean instead of printing an endless "poem" of digits like 0.6666666666666666!
