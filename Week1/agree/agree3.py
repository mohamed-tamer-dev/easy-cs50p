# Compares multiple strings

answer = input("Do you agree? ").strip().lower()
if answer == "yes" or answer == "y":
    print("Agreed")
else:
    print("Not agreed")

# This builds on the previous versions by using the "or" operator to give the user a new option, allowing them to simply type "y" instead of "yes".
