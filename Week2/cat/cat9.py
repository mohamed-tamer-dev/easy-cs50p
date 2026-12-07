# Introduces continue, break

while True:
    n = int(input("What's n? "))
    if n <= 0:
        continue
    else:
        break

for _ in range(n):
    print("meow")

# it uses an infinite "while True" loop that keeps asking for n; if n is 0 or negative, it uses "continue" to ask again, otherwise it uses "break" to exit the loop once a positive number is entered
# then it uses that valid number n in a for loop (with "_" as an unused variable) to print "meow" n times
