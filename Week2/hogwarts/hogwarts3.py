# Demonstrates indexing into a dict

students = {
    "Hermione": "Gryffindor",
    "Harry": "Gryffindor",
    "Ron": "Gryffindor",
    "Draco": "Slytherin",
}

print(students["Hermione"])
print(students["Harry"])
print(students["Ron"])
print(students["Draco"])

# it stores the data in a dictionary (dict) called "students", which maps keys (student names) to values (their houses) using curly braces {}
# instead of using number indexes like in a list, we look up and print each house by passing the student's name (the key) inside square brackets []
