# Demonstrates defining functions


def main():
    meow(get_number())


def get_number():
    while True:
        n = int(input("What's n? "))
        if n > 1:
            return n


def meow(n):
    for _ in range(n):
        print("meow")


main()

# the most professional way to structure the code by splitting it into 3 functions: main(), get_number(), and meow(n)
# when main() runs, it first calls get_number() to ask the user until they enter a number greater than 1 and returns it, then passes that value into meow(n) to print "meow" n times
