# Strips string before comparing

answer = input("Do you agree? ").strip()
if answer == "yes":
    print("Agreed")
else:
    print("Not agreed")

# This works just like agree0.py, except it uses the strip() method to remove any accidental spaces.
# So even if the user types "  yes  " with extra spaces, it still cleans it up and prints "Agreed".

