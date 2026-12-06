# Uses |

name = input("What's your name? ")

match name:
    case "Harry" | "Hermione" | "Ron":
        print("Gryffindor")
    case "Draco":
        print("Slytherin")
    case _:
        print("Who?")

# A cleaner and more professional way to check multiple values in a single case by separating them with "|" (which acts like "or").
