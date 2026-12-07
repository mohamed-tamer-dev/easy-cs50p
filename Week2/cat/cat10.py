# Removes continue

while True:
    n = int(input("What's n? "))
    if n > 0:
        break

for _ in range(n):
    print("meow")

# it's pretty much the same as cat10.py, but it simplifies the code by removing "continue" and only checking if n is greater than 0 (1 or more) to break out of the loop
# if n is 0 or negative, the loop naturally repeats and asks again until a positive number is entered, then prints "meow" n times
