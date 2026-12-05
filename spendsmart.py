
# SpendSmart: Student Budget & Expense Tracker
# Developer: Adriana Reyes
# Course: IS 3020 - Application Development

import math


def display_menu():
    print("\n========== SPENDSMART ==========")
    print("Student Budget & Expense Tracker")
    print("1. Enter Monthly Income")
    print("2. Add Expense")
    print("3. View Expenses")
    print("4. View Budget Summary")
    print("5. View Category Summary")
    print("6. Set Savings Goal")
    print("7. View Savings Progress")
    print("8. Delete Expense")
    print("9. Exit")
    print("================================")


def enter_income():
    while True:
        user_input = input("Enter your monthly income (or type cancel): $").strip()

        if user_input.lower() == "cancel":
            print("Income entry cancelled.")
            return None

        try:
            income = float(user_input)

            if not math.isfinite(income):
                print("Please enter a finite dollar amount.")
            elif income < 0:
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

        print("0. Cancel")

        choice = input("Select a category (0-6): ").strip()

        if choice == "0" or choice.lower() == "cancel":
            return None

        elif choice in ["1", "2", "3", "4", "5", "6"]:
            return categories[int(choice) - 1]

        else:
            print("Invalid category. Please try again.")

    while True:
        print("\n--- Expense Categories ---")

        for number, category in enumerate(categories, start=1):
            print(f"{number}. {category}")

        choice = input("Select a category (1-6): ").strip()

        if choice in ["1", "2", "3", "4", "5", "6"]:
            return categories[int(choice) - 1]

        else:
            print("Invalid category. Please try again.")


def add_expense(expenses):
    category = select_category()

    if category is None:
        print("Expense entry cancelled.")
        return

    while True:
        description = input("Enter expense description (or type cancel): ").strip()

        if description.lower() == "cancel":
            print("Expense entry cancelled.")
            return

        if description:
            break

        print("Expense description cannot be empty.")

    while True:
        user_input = input("Enter expense amount (or type cancel): $").strip()

        if user_input.lower() == "cancel":
            print("Expense entry cancelled.")
            return

        try:
            amount = float(user_input)

            if not math.isfinite(amount):
                print("Please enter a finite dollar amount.")
            elif amount <= 0:
                print("Expense amount must be greater than zero.")
            else:
                break

        except ValueError:
            print("Please enter a valid dollar amount.")

    expense = {
        "category": category,
        "description": description,
        "amount": amount
    }

    expenses.append(expense)

    print(f"Expense added successfully: ${amount:.2f}")


def view_expenses(expenses):
    print("\n========== EXPENSE HISTORY ==========")

    if not expenses:
        print("No expenses have been recorded yet.")
        return

    for number, expense in enumerate(expenses, start=1):
        print(f"\nExpense #{number}")
        print(f"Category: {expense['category']}")
        print(f"Description: {expense['description']}")
        print(f"Amount: ${expense['amount']:.2f}")

    print("\n=====================================")

def view_budget_summary(monthly_income, expenses):
    total_expenses = sum(expense["amount"] for expense in expenses)
    remaining_budget = monthly_income - total_expenses

    print("\n========== BUDGET SUMMARY ==========")
    print(f"Monthly Income: ${monthly_income:.2f}")
    print(f"Total Expenses: ${total_expenses:.2f}")
    print(f"Remaining Budget: ${remaining_budget:.2f}")

    if monthly_income <= 0:
        print("Budget Status: Please enter a positive monthly income.")
    else:
        spending_percentage = (total_expenses / monthly_income) * 100

        print(f"Percentage of Income Spent: {spending_percentage:.2f}%")

        if spending_percentage > 100:
            print("Budget Status: Warning! You are over budget.")
        elif spending_percentage == 100:
            print("Budget Status: You have reached your budget limit.")
        elif spending_percentage >= 80:
            print("Budget Status: Caution! You are approaching your budget limit.")
        else:
            print("Budget Status: Great job! You are within your budget.")

    print("====================================")

def view_category_summary(expenses):
    print("\n========== CATEGORY SUMMARY ==========")

    if not expenses:
        print("No expenses have been recorded yet.")
        return

    category_totals = {
        "Food": 0.0,
        "Transportation": 0.0,
        "Entertainment": 0.0,
        "Shopping": 0.0,
        "School Supplies": 0.0,
        "Other": 0.0
    }

    for expense in expenses:
        category = expense["category"]
        category_totals[category] += expense["amount"]

    total_expenses = sum(category_totals.values())

    for category, amount in category_totals.items():
        percentage = (amount / total_expenses) * 100
        print(f"{category}: ${amount:.2f} ({percentage:.2f}%)")

    print(f"\nTotal Expenses: ${total_expenses:.2f}")
    print("======================================")

def set_savings_goal():
    while True:
        user_input = input("Enter your monthly savings goal (or type cancel): $").strip()

        if user_input.lower() == "cancel":
            print("Savings goal entry cancelled.")
            return None

        try:
            goal = float(user_input)

            if not math.isfinite(goal):
                print("Please enter a finite dollar amount.")
            elif goal <= 0:
                print("Savings goal must be greater than zero.")
            else:
                print(f"Monthly savings goal saved: ${goal:.2f}")
                return goal

        except ValueError:
            print("Please enter a valid dollar amount.")

def view_savings_progress(monthly_income, expenses, savings_goal):
    print("\n========== SAVINGS PROGRESS ==========")

    if savings_goal <= 0:
        print("Please set a savings goal first.")
        return

    if monthly_income <= 0:
        print("Please enter a positive monthly income first.")
        return

    total_expenses = sum(expense["amount"] for expense in expenses)
    remaining_budget = monthly_income - total_expenses
    available_savings = max(0, remaining_budget)
    progress = (available_savings / savings_goal) * 100

    print(f"Monthly Savings Goal: ${savings_goal:.2f}")
    print(f"Available for Savings: ${available_savings:.2f}")
    print(f"Potential Savings Progress: {progress:.2f}%")

    if available_savings >= savings_goal:
        extra = available_savings - savings_goal
        print("Great job! You have enough to meet your savings goal.")
        print(f"Additional Funds Available: ${extra:.2f}")
    else:
        shortfall = savings_goal - available_savings
        print("You have not reached your savings goal yet.")
        print(f"Additional Savings Needed: ${shortfall:.2f}")

    print("======================================")

def delete_expense(expenses):
    if not expenses:
        print("No expenses are available to delete.")
        return

    view_expenses(expenses)

    while True:
        try:
            choice = int(input("Enter the expense number to delete (0 to cancel): "))

            if choice == 0:
                print("Expense deletion cancelled.")
                return

            if 1 <= choice <= len(expenses):
                break

            print("Invalid expense number. Please try again.")

        except ValueError:
            print("Please enter a valid expense number.")

    expense = expenses[choice - 1]

    print(f"\nSelected Expense: {expense['description']}")
    print(f"Amount: ${expense['amount']:.2f}")

    while True:
        confirm = input("Are you sure you want to delete this expense? (y/n): ").strip().lower()

        if confirm == "y":
            expenses.pop(choice - 1)
            print("Expense deleted successfully.")
            return

        elif confirm == "n":
            print("Expense deletion cancelled.")
            return

        else:
            print("Please enter y or n.")

def main():
    print("Welcome to SpendSmart!")
    print("Take control of your student finances.")
    monthly_income = 0.0
    expenses = []
    savings_goal = 0.0

    while True:
        display_menu()
        choice = input("Select an option (1-9): ").strip()

        if choice == "1":
            new_income = enter_income()

            if new_income is not None:
                monthly_income = new_income

        elif choice == "2":
            add_expense(expenses)

        elif choice == "3":
            view_expenses(expenses)

        elif choice == "4":
            view_budget_summary(monthly_income, expenses)

        elif choice == "5":
            view_category_summary(expenses)

        elif choice == "6":
            new_goal = set_savings_goal()

            if new_goal is not None:
                savings_goal = new_goal

        elif choice == "7":
            view_savings_progress(monthly_income, expenses, savings_goal)

        elif choice == "8":
            delete_expense(expenses)

        elif choice == "9":
            print("Thank you for using SpendSmart!")
            break

        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()