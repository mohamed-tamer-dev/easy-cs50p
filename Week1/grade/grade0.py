# Demonstrates inequalities and logical operators

score = int(input("Score: "))

if score >= 90 and score <= 100:
    print("Grade: A")
elif score >= 80 and score < 90:
    print("Grade: B")
elif score >= 70 and score < 80:
    print("Grade: C")
elif score >= 60 and score < 70:
    print("Grade: D")
else:
    print("Grade: F")

# Okay, I'm not explaining all of that—I'll explain one and you can figure out the rest.
# You enter your score as a string, and int() converts it to an integer. Then it checks if the score is greater than or equal to 90 AND less than or equal to 100 to print "Grade: A", and the same logic applies to the rest.
