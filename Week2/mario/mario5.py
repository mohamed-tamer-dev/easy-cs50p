# Prints square of bricks using a function with nested loops


def main():
    print_square(3)


def print_square(size):
    for i in range(size):
        for j in range(size):
            print("#", end="")
        print()


main()

# it uses nested loops (a loop inside a loop) to print a 3x3 square of bricks: the outer loop (i) handles each row, and the inner loop (j) prints 3 "#" side-by-side in that row using end=""
# after the inner loop finishes a full row ("###"), the empty print() moves the cursor to a new line before the outer loop starts the next row
