# Prints square of bricks using a function with a loop and str multiplication


def main():
    print_square(3)


def print_square(size):
    for _ in range(size):
        print_row(size)


def print_row(width):
    print("#" * width)


main()

# the cleanest and most modular version of mario: main() calls print_square(3), which loops "size" times and delegates the actual printing of each row to a separate print_row(width) function
# print_row() uses string multiplication ("#" * width) to print one full horizontal row per call, building the complete square cleanly
