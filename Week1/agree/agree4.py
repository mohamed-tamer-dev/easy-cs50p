# Compares multiple strings

answer = input("Do you agree? ").strip().lower()
if answer.startswith("y"):
    print("Agreed")
else:
    print("Not agreed")

# This builds on agree0.py, agree1.py, and agree2.py by using the startswith() method to check if the input starts with "y", printing "Agreed" if true or "Not agreed" if false.
