# Demonstrates iterating over and index into a dict

students = {
    "Hermione": "Gryffindor",
    "Harry": "Gryffindor",
    "Ron": "Gryffindor",
    "Draco": "Slytherin",
}

for student in students:
    print(student, students[student], sep=", ")

# it uses a for loop to iterate inside students dict and it prints the student variable and its school which is stored by it name and it
# edit the sep deafult to sep it with ", "