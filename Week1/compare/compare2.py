# Demonstrates fewer conditions

x = int(input("What's x? "))
y = int(input("What's y? "))

if x < y:
    print("x is less than y")
elif x > y:
    print("x is greater than y")
else:
    print("x is equal to y")

# This works just like compare1.py, but uses pure logic with "else"—if x isn't less than or greater than y, it must be equal to it.
# Note: "=" is for assignment (like x = 1), while "==" checks for equality (like x == y).
