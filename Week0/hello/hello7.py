# Demonstrates str functions

name = input("What's your name? ").strip().title()
first, last = name.split(" ")
print(f"hello, {first}")

# OMG, this looks kinda complicated at first—let's break it down!
# In first, last = name.split(" "), the .split(" ") method splits the string wherever there is a space (" ").
# Those two separated words get unpacked into two separate variables: "first" and "last".
# Finally, we tell print() to output only the "first" variable using an f-string!
