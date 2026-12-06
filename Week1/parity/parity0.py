# Demonstrates modulo operator

x = int(input("What's x? "))

if x % 2 == 0:
    print("Even")
else:
    print("Odd")

# The modulo operator (%) divides two numbers and gives you the remainder—since even numbers divide by 2 with zero remainder, we convert the input using int() and check if x % 2 == 0 to tell if it's Even or Odd.
