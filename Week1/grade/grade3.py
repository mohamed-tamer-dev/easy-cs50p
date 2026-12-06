# Demonstrates fewer comparisons

score = int(input("Score: "))

if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
elif score >= 60:
    print("Grade: D")
else:
    print("Grade: F")

# This works just like grade2.py, but it's the cleanest and most professional version because it avoids redundant checks by relying on elif's top-down order.
# You can learn more in Python’s documentation on control flow: https://docs.python.org/3/tutorial/controlflow.html
