# Demonstrates iterating over and indexing into a list

students = ["Hermione", "Harry", "Ron"]

for i in range(len(students)):
    print(i + 1, students[i])

# it saves the names in a list called "students" and uses len(students) to get its length (3),
#  turning range(len(students)) into range(3) so the loop runs with i = 0, 1, 2
# inside the loop, it prints i + 1 (to start numbering from 1 instead of 0) next to students[i], creating a numbered ranking like "top students"
# You can learn more in Python’s documentation of len https://docs.python.org/3/library/functions.html?highlight=len#len.