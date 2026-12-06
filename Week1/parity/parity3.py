# Demonstrates returning the value of a Boolean expression


def main():
    x = int(input("What's x? "))
    if is_even(x):
        print("Even")
    else:
        print("Odd")


def is_even(n):
    return n % 2 == 0


main()

# Same idea, just even cleaner—since `n % 2 == 0` already evaluates to True or False on its own, we can return it directly without needing if/else.
