# Demonstrates conditionals

x = int(input("What's x? "))
y = int(input("What's y? "))

if x < y:
    print("x is less than y")
if x > y:
    print("x is greater than y")
if x == y:
    print("x is equal to y")

# This is simple math comparing whether x is less than, greater than, or equal to y—just make sure to convert the input from a string to an integer using the int() function.
# Note: "=" is for assignment (like x = 1), while "==" checks for equality (like x == y).
