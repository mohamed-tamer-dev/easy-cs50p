# Uses or

name = input("What's your name? ")

if name == "Harry" or name == "Hermione" or name == "Ron":
    print("Gryffindor")
elif name == "Draco":
    print("Slytherin")
else:
    print("Who?")

# A cleaner and more professional way to get the same result as house0.py by combining the conditions with "or".
# Note: You can't write `if name == "Harry" or "Hermione" or "Ron":` in Python because non-empty strings always evaluate to True—if you want a shorter way, use `if name in ["Harry", "Hermione", "Ron"]:`.
