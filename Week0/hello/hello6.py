# Demonstrates str functions

name = input("What's your name? ").strip().title()
print(f"hello, {name}")

# First of all, we already explained print(f"hello, {name}") in hello5.py—go check it out if you need a refresher!
# In name = input("What's your name? ").strip().title(), we are chaining two string methods: .strip() and .title().
# .strip() removes any extra whitespace from the beginning and end of the text, and .title() capitalizes the first letter of every word.
# Personally, I think chaining them on one line like this is the cleanest, most "professional" way—but if you ever need to apply too many methods at once, it's better to split them onto a new line like this:
# name = name.strip().title()
# You can learn more about strings in Python’s documentation on str https://docs.python.org/3/library/stdtypes.html#str