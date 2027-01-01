# Create an empty list to store marks
marks = []

# Keep asking for marks until the user types "done"
while True:
    user_input = input("Enter marks (or type 'done' to finish): ")

    if user_input.lower() == "done":
        break

    try:
        mark = float(user_input)

        if 0 <= mark <= 100:
            marks.append(mark)
        else:
            print("Please enter marks between 0 and 100.")

    except ValueError:
        print("Invalid input! Enter a number or type 'done'.")

# Check whether marks were entered
if len(marks) == 0:
    print("\nNo marks were entered.")
else:
    # Calculate statistics
    count = len(marks)
    average = sum(marks) / count
    highest = max(marks)
    lowest = min(marks)

    # Count students who passed (40 or above)
    passes = 0

    for mark in marks:
        if mark >= 40:
            passes += 1

    # Display results
    print("\n--- Marks Manager Results ---")
    print("Marks:", marks)
    print("Count:", count)
    print("Average:", round(average, 2))
    print("Highest:", highest)
    print("Lowest:", lowest)
    print("Number of passes:", passes)
