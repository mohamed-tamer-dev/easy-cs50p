# Compares multiple strings with if/elif/else

name = input("What's your name? ")

if name == "Harry":
    print("Gryffindor")
elif name == "Hermione":
    print("Gryffindor")
elif name == "Ron":
    print("Gryffindor")
elif name == "Draco":
    print("Slytherin")
else:
    print("Who?")

# It asks for your name and stores the input in the "name" variable, then uses if/elif/else statements to print the matching Hogwarts house.
# If you enter a name that isn't checked in any of the conditions, it falls back to the else block and prints "Who?".
