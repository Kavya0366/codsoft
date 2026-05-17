# calculator.py

while True:
    try:
        # Input numbers
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Invalid input! Please enter numbers only.\n")
        continue

    # Menu
    print("\n1. Add  2. Subtract  3. Multiply  4. Divide")
    choice = input("Choose operation (1/2/3/4): ")

    # Perform calculation
    if choice == '1':
        result = num1 + num2
    elif choice == '2':
        result = num1 - num2
    elif choice == '3':
        result = num1 * num2
    elif choice == '4':
        if num2 != 0:
            result = num1 / num2
        else:
            result = "Cannot divide by zero"
    else:
        print("Invalid choice!\n")
        continue

    # Display result
    print("Result:", result)

    # Save output safely (NO Unicode issues)
    try:
        with open("output.txt", "a", encoding="utf-8", errors="ignore") as file:
            file.write(
                "Input: " + str(num1) +
                ", " + str(num2) +
                ", Choice: " + str(choice) +
                " -> Result: " + str(result) + "\n"
            )
    except Exception as e:
        print("Error saving file:", e)

    # Continue or exit
    again = input("\nDo you want to continue? (y/n): ").lower()
    if again != 'y':
        print("Exiting calculator. Bye!")
        break