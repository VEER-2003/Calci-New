import addition
import multi

def main():
    while True:
        print("=== Calculator Main Menu ===")
        print("1. Addition")
        print("2. Multiplication")
        print("3. Exit")

        choice = input("Enter choice (1, 2, or 3): ")

        match choice:
            case "1":
                addition.add_numbers()
            case "2":
                multi.multiply_numbers()
            case "3":
                print("Exiting calculator. Goodbye!")
                break
            case _:
                print("Invalid choice! Please select 1, 2, or 3.\n")

if __name__ == "__main__":
    main()