# Ask the user to enter a number
number = int(input("Enter a number: "))

# Print the multiplication table up to 10
print(f"\n--- Multiplication Table of {number} ---")

for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")