# Demonstrates a function with two positional arguments

name = input("What's your name? ")
print("hello,", name)

# This is another way to do what we did in hello2.py—instead of using the + operator, we used a comma (,).
# OKAY, I KNOW PYTHON MIGHT NOT SEEM AS EASY AS WE SAID IN hello2.py!
# BUT personally, I think using a comma looks way more "professional".
# Here is a subtle detail you might have missed: unlike hello2.py where we typed "hello, " with a space at the end, here we only wrote "hello,".
# Why? Because passing multiple arguments separated by a comma automatically adds a single space between them by default!
# You can actually customize this default space using the "sep" (short for separator) parameter—I'll explain all of that in hello4.py.
