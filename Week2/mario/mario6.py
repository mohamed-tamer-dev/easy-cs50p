# Prints square of bricks using a function with a loop and str multiplication


def main():
    print_square(3)


def print_square(size):
    for _ in range(size):
        print("#" * size)


main()

# a much simpler version of mario5.py that replaces the inner loop with string multiplication ("#" * size) to print a full row of 3 bricks at once
# the single for loop repeats this 3 times (using "_" since we don't need the loop variable), naturally moving to a new line after each row to form a 3x3 square
