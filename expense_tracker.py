
expenses = []

def add_expense():
    print("\n--- ADD EXPENSE ---")

    date = input("Enter date: ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))
    payment = input("Enter payment method: ")
    description = input("Enter description: ")

    expenses.append({
        "date": date,
        "category": category,
        "amount": amount,
        "payment": payment,
        "description": description
    })

    print("Expense added successfully!")


def view_expenses():
    print("\n--- ALL EXPENSES ---")

    if not expenses:
        print("No expenses found.")
        return

    for i, expense in enumerate(expenses, start=1):
        print(f"\nExpense ID: {i}")
        for key, value in expense.items():
            print(f"{key.title()}: {value}")


def update_expense():
    view_expenses()

    if not expenses:
        return

    expense_id = int(input("\nEnter Expense ID to update: "))

    if 1 <= expense_id <= len(expenses):
        expense = expenses[expense_id - 1]

        print("1. Date")
        print("2. Category")
        print("3. Amount")
        print("4. Payment")
        print("5. Description")

        choice = input("What do you want to update? ")

        fields = {
            "1": "date",
            "2": "category",
            "3": "amount",
            "4": "payment",
            "5": "description"
        }

        if choice in fields:
            field = fields[choice]

            if field == "amount":
                expense[field] = float(input("Enter new amount: "))
            else:
                expense[field] = input("Enter new value: ")

            print("Expense updated successfully!")
        else:
            print("Invalid choice.")
    else:
        print("Invalid Expense ID.")


def delete_expense():
    view_expenses()

    if not expenses:
        return

    expense_id = int(input("\nEnter Expense ID to delete: "))

    if 1 <= expense_id <= len(expenses):
        expenses.pop(expense_id - 1)
        print("Expense deleted successfully!")
    else:
        print("Invalid Expense ID.")


def total_expenses():
    total = sum(e["amount"] for e in expenses)
    print(f"\nTotal Expenses: ₹{total:.2f}")


def category_analysis():
    print("\n--- CATEGORY-WISE EXPENSE ANALYSIS ---")

    if not expenses:
        print("No expenses found.")
        return

    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        category_totals[category] = (
            category_totals.get(category, 0) + amount
        )

    for category, total in category_totals.items():
        print(f"{category}: ₹{total:.2f}")


def monthly_analysis():
    print("\n--- MONTHLY EXPENSE ANALYSIS ---")

    if not expenses:
        print("No expenses found.")
        return

    monthly_totals = {}

    for expense in expenses:
        date = expense["date"]

        try:
            month = date[3:5]
            year = date[6:10]
            month_year = month + "-" + year
        except (TypeError, IndexError):
            print("Invalid date format.")
            continue

        amount = expense["amount"]

        monthly_totals[month_year] = (
            monthly_totals.get(month_year, 0) + amount
        )

    for month, total in sorted(monthly_totals.items()):
        print(f"{month}: ₹{total:.2f}")




while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Update Expense")
    print("4. Delete Expense")
    print("5. Total Expenses")
    print("6. Category-wise Analysis")
    print("7. Monthly Expense Analysis")
    print("8. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        update_expense()
    elif choice == "4":
        delete_expense()
    elif choice == "5":
        total_expenses()
    elif choice == "6":
        category_analysis()
    elif choice == "7":
     monthly_analysis()
    elif choice == "8":
     print("Thank you!")
    break