# Prints row of coins using a function with str multiplication


def main():
    print_row(4)


def print_row(width):
    print("?" * width)


main()

# similar to mario3.py, but main() passes 4 to "width" in print_row() to print a horizontal row ("????") instead of a vertical column
# since we want all question marks on the same line, we don't need "\n" or end="" here
