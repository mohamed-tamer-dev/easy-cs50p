# Demonstrates a function that returns a bool


def main():
    x = int(input("What's x? "))
    if is_even(x):
        print("Even")
    else:
        print("Odd")


def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False


main()

# IM GOING INSANE—clearly, studying 2 weeks' worth of stuff in a single day is NOT a good idea.
# ANYWAYS, main() is our starting point: it takes your input, converts it to an int, and passes it into our custom function is_even(x) (where x becomes n).
# Inside is_even(n), it checks if n % 2 == 0 and returns True or False back to main() to print "Even" or "Odd", and finally we kick everything off by calling main() at the bottom.
