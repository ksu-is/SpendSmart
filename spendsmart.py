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

def select_category():
    categories = [
        "Food",
        "Transportation",
        "Entertainment",
        "Shopping",
        "School Supplies",
        "Other"
    ]

    while True:
        print("\n--- Expense Categories ---")

        for number, category in enumerate(categories, start=1):
            print(f"{number}. {category}")

        choice = input("Select a category (1-6): ")

        if choice in ["1", "2", "3", "4", "5", "6"]:
            return categories[int(choice) - 1]

        else:
            print("Invalid category. Please try again.")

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
            category = select_category()
            print(f"Selected category: {category}")

        elif choice == "3":
            print("Expense history coming soon.")

        elif choice == "4":
            print("Thank you for using SpendSmart!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()