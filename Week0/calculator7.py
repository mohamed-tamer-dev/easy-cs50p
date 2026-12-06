# Demonstrates formatting with commas

x = float(input("What's x? "))
y = float(input("What's y? "))

z = round(x + y)

print(f"{z:,}")

# Want to understand what print(f"{z:,}") does? Let me break it down:
# print() is a function that displays output on the screen.
# BUT why did we put the letter "f" before the quotes?
# The "f" stands for formatted string (f-string). It tells Python not to treat "{z:,}" as plain text, and instead to evaluate the variable inside the curly braces.
# BUT WHAT DOES ":," DO?
# It tells Python to format the number with commas so big numbers are easier to read—like 20,000 instead of 20000.
