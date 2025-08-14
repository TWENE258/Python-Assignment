# A more advanced calculator program that loops and handles a variety of inputs.

# --- Main Program Loop ---
# A loop that continues until the user decides to exit.
while True:
    try:
        # Get user input for two numbers and an operation.
        num1 = float(input("Enter the first number: "))
        operation = input("Enter the operation (+, -, *, /): ")
        num2 = float(input("Enter the second number: "))

        # Initialize the result variable.
        result = None

        # Perform the calculation based on the operation.
        if operation == '+':
            result = num1 + num2
        elif operation == '-':
            result = num1 - num2
        elif operation == '*':
            result = num1 * num2
        elif operation == '/':
            # Check for division by zero before performing the calculation.
            if num2 == 0:
                print("Error: Cannot divide by zero.")
                # Skip to the next iteration of the loop.
                continue
            result = num1 / num2
        else:
            # If the operation is not one of the valid options, print an error message.
            print("Invalid operation. Please choose from +, -, *, or /.")
            # Skip to the next iteration of the loop.
            continue

        # Print the formatted result.
        # This part of the code is only reached if the calculation was successful.
        print(f"Result: {num1} {operation} {num2} = {result}")

    except ValueError:
        # Handle cases where the user enters non-numeric input for the numbers.
        print("Invalid input. Please enter valid numbers.")

    # Ask the user if they want to perform another calculation.
    # The strip().lower() methods make the input case-insensitive and remove whitespace.
    another_calculation = input("Do you want to perform another calculation? (yes/no): ").strip().lower()

    # If the user's input is "no", break the loop to exit the program.
    if another_calculation == 'no':
        print("Thank you for using the calculator. Goodbye!")
        break

