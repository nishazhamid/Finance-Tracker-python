from datetime import date
import tracker

categories = ["Food", "Travel", "Study", "Entertainment", "Other"]
budgets = {"2026-11": 8000.0}
expenses = [
    {"id": 1, "date": "2026-11-02", "amount": 1200.0, "category": "Food", "note": "Canteen meals"},
    {"id": 2, "date": "2026-11-05", "amount": 450.0, "category": "Travel", "note": "Cab to station"},
    {"id": 3, "date": "2026-11-08", "amount": 300.0, "category": "Entertainment", "note": "Movie ticket"},
    {"id": 4, "date": "2026-11-10", "amount": 900.0, "category": "Study", "note": "Books"},
    {"id": 5, "date": "2026-11-15", "amount": 600.0, "category": "Other", "note": "Haircut"},
    {"id": 6, "date": "2026-11-18", "amount": 800.0, "category": "Travel", "note": "Bus ticket home"},
    {"id": 7, "date": "2026-11-21", "amount": 450.0, "category": "Entertainment", "note": "Concert pass"},
    {"id": 8, "date": "2026-11-24", "amount": 900.0, "category": "Food", "note": "Weekend brunch"},
]


def ask_amount():
    while True:
        amount = tracker.to_amount(input("Amount (Rs): ").strip())
        if amount is not None:
            return amount
        print("Please type a number above 0.")


def fill_expense(expense, today):
    expense["amount"] = ask_amount()
    for i in range(len(categories)):
        print(i + 1, categories[i])
    while True:
        category = tracker.to_category(input("Category number: ").strip(), categories)
        if category is not None:
            expense["category"] = category
            break
        print("Please choose a number from the list.")
    while True:
        text = input("Date YYYY-MM-DD (Enter = today): ").strip()
        if text == "":
            expense["date"] = today.isoformat()
            break
        day = tracker.to_date(text, today)
        if day is not None:
            expense["date"] = day
            break
        print("Please type a real date that is not in the future.")
    expense["note"] = input("Note: ").strip()


def show_expenses():
    total = 0
    for expense in expenses:
        print(f"{expense['id']}  {expense['date']}  Rs.{expense['amount']:.2f}  {expense['category']}  {expense['note']}")
        total = total + expense["amount"]
    print(f"Total: Rs.{total:.2f}")


def find_expense():
    show_expenses()
    text = input("Expense ID: ").strip()
    for expense in expenses:
        if str(expense["id"]) == text:
            return expense
    print("No expense with that ID.")
    return None


while True:
    today = date.today()
    month = today.isoformat()[:7]
    print("\n===== STUDENT EXPENSE TRACKER =====")
    print("1. Add expense")
    print("2. View expenses")
    print("3. Edit expense")
    print("4. Delete expense")
    print("5. Add category")
    print("6. Set this month's budget")
    print("7. Budget status and daily safe-to-spend")
    print("8. Spending summary")
    print("9. Reset all expenses")
    print("0. Exit")
    choice = input("Choose an option: ").strip()

    if choice == "1":
        new_id = 1
        for expense in expenses:
            if expense["id"] >= new_id:
                new_id = expense["id"] + 1
        expense = {"id": new_id}
        fill_expense(expense, today)
        expenses.append(expense)
        print("Expense added.")

    elif choice == "2":
        show_expenses()

    elif choice == "3":
        expense = find_expense()
        if expense is not None:
            fill_expense(expense, today)
            print("Expense updated.")

    elif choice == "4":
        expense = find_expense()
        if expense is not None and input("Delete it? (y/n): ").strip().lower() == "y":
            expenses.remove(expense)
            print("Expense deleted.")

    elif choice == "5":
        name = input("New category name: ").strip().title()
        if name.isalpha() and name not in categories:
            categories.append(name)
            print("Category added.")
        else:
            print("Use letters only, and a name that is not in the list yet.")

    elif choice == "6":
        budgets[month] = ask_amount()
        print("Budget set for this month.")

    elif choice == "7":
        spent = tracker.month_total(expenses, month)
        print(f"Spent this month: Rs.{spent:.2f}")
        if month in budgets:
            percent, label = tracker.budget_status(spent, budgets[month])
            print(f"Budget: Rs.{budgets[month]:.2f} - {percent}% used - {label}")
            print(f"Daily safe-to-spend: Rs.{tracker.safe_to_spend(budgets[month], spent, today):.2f}")
        else:
            print("No budget set for this month (use option 6).")

    elif choice == "8":
        total = tracker.month_total(expenses, month)
        print(f"Total spent this month: Rs.{total:.2f}")
        pairs = []
        for name in categories:
            amount = 0
            for expense in expenses:
                if expense["category"] == name and expense["date"][:7] == month:
                    amount = amount + expense["amount"]
            if amount > 0:
                pairs.append((amount, name))
        pairs.sort(reverse=True)
        for amount, name in pairs:
            percent = round(amount / total * 100, 1)
            print(f"{name}: Rs.{amount:.2f} ({percent}%) " + "#" * round(percent / 5))

    elif choice == "9":
        if input("Delete ALL expenses? (y/n): ").strip().lower() == "y":
            expenses.clear()
            print("All expenses deleted.")

    elif choice == "0":
        print("Goodbye!")
        break

    else:
        print("Please type a number from 0 to 9.")
