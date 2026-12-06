# Demonstrates defining a function with a return value


def main():
    x = int(input("What's x? "))
    print("x squared is", square(x))


def square(n):
    return n * n


main()

# OH HELL NAH, WHAT IS THAT?! I think we need someone to explain it to me too! Okay, let me break it down:
# "def" stands for "define"—it lets you create your own custom function.
# First, main() asks for your input, stores it in x, and prints the result by calling a custom function: square(x).
# BUT wait—where does square(x) come from? It's defined right below on lines 9–10: def square(n).
# Here, "n" is just a parameter name representing the number passed in (you can name it whatever you want).
# Finally, "return n * n" sends the calculated result back to main(). Since x gets passed into n, square(x) effectively calculates x * x!
