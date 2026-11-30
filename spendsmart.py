# SpendSmart: Student Budget & Expense Tracker
# Developer: Adriana Reyes
# Course: IS 3020 - Application Development

def display_menu():
    print("\n========== SPENDSMART ==========")
    print("Student Budget & Expense Tracker")
    print("1. Enter Monthly Income")
    print("2. Add Expense")
    print("3. View Expenses")
    print("4. Exit")
    print("================================")

def enter_income():
    while True:
        try:
            income = float(input("Enter your monthly income: $"))

            if income < 0:
                print("Income cannot be negative.")
            else:
                print(f"Monthly income saved: ${income:.2f}")
                return income

        except ValueError:
            print("Please enter a valid dollar amount.")

def main():
    print("Welcome to SpendSmart!")
    print("Take control of your student finances.")
    monthly_income = 0.0

    while True:
        display_menu()
        choice = input("Select an option (1-4): ")

        if choice == "1":
            monthly_income = enter_income()

        elif choice == "2":
            print("Expense entry coming soon.")

        elif choice == "3":
            print("Expense history coming soon.")

        elif choice == "4":
            print("Thank you for using SpendSmart!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()