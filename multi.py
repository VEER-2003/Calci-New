def multiply_numbers():
    print("\n--- Multiplication Function ---")
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        result = num1 * num2
        print(f"Result: {num1} * {num2} = {result}\n")
    except ValueError:
        print("Invalid input! Please enter numeric values.\n")