# Demonstrates rounding to nearest int

x = float(input("What's x? "))
y = float(input("What's y? "))

z = round(x + y)

print(z)

# Remember how float() shows decimals (like cents) and lets you enter numbers like 3.5?
# If you used int() directly on 3.5, Python would crash with a ValueError.
# However, if you want to accept decimal inputs without getting a decimal result, you can use the round() function to round the sum to the nearest whole number.
