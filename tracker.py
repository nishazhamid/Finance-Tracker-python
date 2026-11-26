from datetime import datetime


def to_amount(text):
    try:
        amount = float(text)
    except ValueError:
        return None
    if amount > 0 and amount <= 1000000:
        return round(amount, 2)
    return None


def to_date(text, today):
    try:
        day = datetime.strptime(text, "%Y-%m-%d").date()
    except ValueError:
        return None
    if day > today:
        return None
    return day.isoformat()


def to_category(text, categories):
    if text.isdigit() and int(text) >= 1 and int(text) <= len(categories):
        return categories[int(text) - 1]
    return None


def month_total(expenses, month):
    total = 0
    for expense in expenses:
        if expense["date"][:7] == month:
            total = total + expense["amount"]
    return total


def budget_status(spent, budget):
    percent = spent / budget * 100
    if spent > budget:
        label = "EXCEEDED"
    elif spent == budget:
        label = "LIMIT REACHED"
    elif percent >= 80:
        label = "WARNING"
    elif percent >= 50:
        label = "ON TRACK"
    else:
        label = "SAFE"
    return round(percent, 1), label


def safe_to_spend(budget, spent, today):
    days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][today.month - 1]
    if today.month == 2 and today.year % 4 == 0:
        days = 29
    if spent >= budget:
        return 0
    return round((budget - spent) / (days - today.day + 1), 2)
