# Demonstrates conditional expressions (ternary operators)


def main():
    x = int(input("What's x? "))
    if is_even(x):
        print("Even")
    else:
        print("Odd")


def is_even(n):
    return True if n % 2 == 0 else False


main()

# This works the exact same way as parity2.py, except it condenses the entire if/else logic inside is_even() into a single, Pythonic line of code.
