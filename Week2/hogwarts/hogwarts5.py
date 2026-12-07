# Demonstrates iterating over a list of dict objects

students = [
    {"name": "Hermione", "house": "Gryffindor", "patronus": "Otter"},
    {"name": "Harry", "house": "Gryffindor", "patronus": "Stag"},
    {"name": "Ron", "house": "Gryffindor", "patronus": "Jack Russell terrier"},
    {"name": "Draco", "house": "Slytherin", "patronus": None},
]

for student in students:
    print(student["name"], student["house"], student["patronus"], sep=", ")

# it stores the data as a list of dictionaries, where each student is a dict with multiple keys ("name", "house", "patronus")
# the loop goes through each dictionary and prints its values separated by ", ", using Python's special keyword None for Draco to explicitly show
# he has no patronus (rather than leaving an empty string "" which might look like missing or forgotten data)
# You can learn more in Python’s Documentation of dicts https://docs.python.org/3/tutorial/datastructures.html#dictionaries.
