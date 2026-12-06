# Lowercases string before comparing

answer = input("Do you agree? ").strip().lower()
if answer == "yes":
    print("Agreed")
else:
    print("Not agreed")

# This builds on agree0.py and agree1.py by using strip() to remove extra spaces, 
# and lower() to convert the entire input to lowercase before checking it.
