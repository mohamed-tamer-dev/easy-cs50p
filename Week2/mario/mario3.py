# Prints column of bricks using a function with str multiplication


def main():
    print_column(3)


def print_column(height):
    print("#\n" * height, end="")


main()

# a cleaner and more professional version where main() passes 3 to the "height" parameter in print_column()
# instead of using a loop, it multiplies "#\n" by height to print a vertical column of 3 bricks,
# setting end="" to avoid an extra blank line at the bottom
