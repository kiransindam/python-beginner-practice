# Ask the user to enter their marks
marks = float(input("Enter your marks: "))

# Check and print the grade
if marks >= 90:
    print("Your grade is A")
elif marks >= 75:
    print("Your grade is B")
elif marks >= 60:
    print("Your grade is C")
elif marks >= 40:
    print("Your grade is D")
else:
    print("Your grade is F")