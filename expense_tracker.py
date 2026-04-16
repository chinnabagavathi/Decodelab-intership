import json
import os

FILE_NAME = "expenses.json"

# Load expenses from file
def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save expenses to file
def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)

# Add expense
def add_expense(expenses):
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))
    
    expense = {
        "name": name,
        "amount": amount
    }
    
    expenses.append(expense)
    save_expenses(expenses)
    print("Expense added successfully!\n")

# View expenses
def view_expenses(expenses):
    if not expenses:
        print("No expenses found.\n")
        return
    
    total = 0
    print("\n--- Expense List ---")
    for i, exp in enumerate(expenses, start=1):
        print(f"{i}. {exp['name']} - ₹{exp['amount']}")
        total += exp['amount']
    
    print(f"\nTotal : ₹{total}\n")

# Main menu
def main():
    expenses = load_expenses()
    
    while True:
        print("==== Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")
        
        choice = input("Enter choice: ")
        
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()