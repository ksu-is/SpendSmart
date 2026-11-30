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


def main():
    print("Welcome to SpendSmart!")
    print("Take control of your student finances.")

    while True:
        display_menu()
        choice = input("Select an option (1-4): ")

        if choice == "1":
            print("Income tracking coming soon.")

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