# Store each expense as a dictionary in this simple list.
expenses = []

# Ask for an expense name and amount, then save it.
def add_expense():
    name = input("Expense name: ").strip()

    if not name:
        print("Expense name cannot be empty.")
        return

    try:
        amount = float(input("Amount: "))
        if amount < 0:
            print("Amount cannot be negative.")
            return
    except ValueError:
        print("Please enter a valid amount.")
        return

    expenses.append({"name": name, "amount": amount})
    print(f"Added: {name} - ${amount:.2f}")

# Display every saved expense.
def view_expenses():
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\n--- Your Expenses ---")
    for number, expense in enumerate(expenses, start=1):
        print(f"{number}. {expense['name']}: ${expense['amount']:.2f}")

# Add together the amount from every expense.
def show_total():
    total = sum(expense["amount"] for expense in expenses)
    print(f"Total spent: ${total:.2f}")

# Show the menu repeatedly until the user chooses Exit.
def main():
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add expense")
        print("2. View expenses")
        print("3. Show total spent")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_total()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")

# Start the program only when this file is run directly.
if __name__ == "__main__":
    main()
