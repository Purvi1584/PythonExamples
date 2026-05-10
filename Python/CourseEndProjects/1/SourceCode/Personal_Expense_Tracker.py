import csv

# ==========================================
# EXPENSE MANAGEMENT FUNCTIONS
# ==========================================

def add_expense(expenses):
    """Function to add a new expense record."""
    date = input("Enter the date (YYYY-MM-DD): ")
    category = input("Enter the category (e.g., Food, Travel): ")
    
    try:
        amount = float(input("Enter the amount: "))
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    description = input("Enter a brief description: ")
    expenses.append({
        "date": date,
        "category": category,
        "amount": amount,
        "description": description
    })
    print("Expense added successfully.")

def view_expenses(expenses):
    """Function to display all expenses."""
    if not expenses:
        print("\nNo expenses recorded.")
    else:
        print("\n--- All Expenses ---")
        for expense in expenses:
            if all(key in expense for key in ['date', 'category', 'amount', 'description']):
                print(f"Date: {expense['date']} | Category: {expense['category']} | "
                      f"Amount: {expense['amount']} | Description: {expense['description']}")
            else:
                print(f"Invalid expense record found: {expense}")

# ==========================================
# BUDGET TRACKING FUNCTIONS
# ==========================================

def set_budget():
    """Function to set a monthly budget."""
    try:
        budget = float(input("Enter your monthly budget: "))
        return budget
    except ValueError:
        print("Invalid budget amount. Defaulting to 0.")
        return 0.0

def track_budget(expenses, budget):
    """Function to track expenses and alert if budget is exceeded."""
    total_expenses = sum(expense['amount'] for expense in expenses)
    print(f"\nTotal expenses: {total_expenses}")
    
    if total_expenses > budget:
        print(f"Warning: You have exceeded your budget by {total_expenses - budget}!")
    else:
        print(f"You are within your budget. You have {budget - total_expenses} remaining.")

# ==========================================
# FILE HANDLING FUNCTIONS (CSV)
# ==========================================

def save_expenses(expenses, filename='expenses.csv'):
    """Function to save expenses to a CSV file."""
    try:
        with open(filename, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])
            for expense in expenses:
                writer.writerow([expense['date'], expense['category'], expense['amount'], expense['description']])
        print("Expenses saved successfully to", filename)
    except Exception as e:
        print(f"Error saving expenses: {e}")

def load_expenses(filename='expenses.csv'):
    """Function to load expenses from a CSV file."""
    expenses = []
    try:
        with open(filename, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if all(key in row for key in ['Date', 'Category', 'Amount', 'Description']):
                    expense = {
                        'date': row['Date'],
                        'category': row['Category'],
                        'amount': float(row['Amount']),
                        'description': row['Description']
                    }
                    expenses.append(expense)
    except FileNotFoundError:
        print("No existing expenses file found. Starting fresh.")
    except Exception as e:
        print(f"Error loading expenses: {e}")
    return expenses

# ==========================================
# MAIN INTERACTIVE MENU
# ==========================================

def main():
    print("Welcome to the Personal Expense Tracker")
    expenses = load_expenses()
    budget = set_budget()
    
    while True:
        print("\n--- Menu ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Track Budget")
        print("4. Save Expenses")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            add_expense(expenses)
        elif choice == '2':
            view_expenses(expenses)
        elif choice == '3':
            track_budget(expenses, budget)
        elif choice == '4':
            save_expenses(expenses)
        elif choice == '5':
            save_expenses(expenses) # Auto-save before exiting
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice, please select a valid option.")

if __name__ == "__main__":
    main()