# Ask the user to enter two numbers
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Perform arithmetic operations
print("\n--- Calculator Results ---")

# Addition
print("Sum:", num1 + num2)

# Subtraction
print("Difference:", num1 - num2)

# Multiplication
print("Product:", num1 * num2)

# Division (check for zero)
if num2 != 0:
    print("Division:", num1 / num2)
else:
    print("Division: Cannot divide by zero!")
