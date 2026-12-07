# Prints column of bricks using a function with a loop


def main():
    print_column(3)


def print_column(height):
    for _ in range(height):
        print("#")


main()

# main() starts the program and calls the custom print_column() function, passing 3 as the value for the "height" parameter
# inside print_column(), it uses range(height) to loop 3 times and print "#" on each line, forming a vertical column of bricks
