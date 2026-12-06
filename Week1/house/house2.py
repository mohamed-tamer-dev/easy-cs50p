# Uses match with case

name = input("What's your name? ")

match name:
    case "Harry":
        print("Gryffindor")
    case "Hermione":
        print("Gryffindor")
    case "Ron":
        print("Gryffindor")
    case "Draco":
        print("Slytherin")
    case _:
        print("Who?")

# This works just like if/elif/else, but uses the "match" statement to cleanly check the variable against different cases.
# Note: "_" acts as a wildcard that catches anything else, just like "else".
