from datetime import date
import tracker

today = date(2026, 11, 25)
categories = ["Food", "Travel", "Study"]
expenses = [{"date": "2026-11-02", "amount": 1200.0},
            {"date": "2026-11-24", "amount": 900.0},
            {"date": "2026-10-30", "amount": 500.0}]

tests = [
    ("amount 150", tracker.to_amount("150"), 150.0),
    ("amount 99.5", tracker.to_amount("99.5"), 99.5),
    ("amount abc", tracker.to_amount("abc"), None),
    ("amount -5", tracker.to_amount("-5"), None),
    ("amount 0", tracker.to_amount("0"), None),
    ("amount nan", tracker.to_amount("nan"), None),
    ("date 2026-11-05", tracker.to_date("2026-11-05", today), "2026-11-05"),
    ("date today", tracker.to_date("2026-11-25", today), "2026-11-25"),
    ("date in the future", tracker.to_date("2026-11-26", today), None),
    ("date 2026-02-30", tracker.to_date("2026-02-30", today), None),
    ("date abc", tracker.to_date("abc", today), None),
    ("category 2", tracker.to_category("2", categories), "Travel"),
    ("category 4", tracker.to_category("4", categories), None),
    ("category abc", tracker.to_category("abc", categories), None),
    ("November total", tracker.month_total(expenses, "2026-11"), 2100.0),
    ("October total", tracker.month_total(expenses, "2026-10"), 500.0),
    ("300 of 1000", tracker.budget_status(300, 1000)[1], "SAFE"),
    ("500 of 1000", tracker.budget_status(500, 1000)[1], "ON TRACK"),
    ("799.99 of 1000", tracker.budget_status(799.99, 1000)[1], "ON TRACK"),
    ("800 of 1000", tracker.budget_status(800, 1000)[1], "WARNING"),
    ("1000 of 1000", tracker.budget_status(1000, 1000)[1], "LIMIT REACHED"),
    ("1001 of 1000", tracker.budget_status(1001, 1000)[1], "EXCEEDED"),
    ("5600 of 8000 is 70%", tracker.budget_status(5600, 8000)[0], 70.0),
    ("safe to spend on the 25th", tracker.safe_to_spend(8000, 5600, today), 400.0),
    ("safe to spend on the last day", tracker.safe_to_spend(8000, 5600, date(2026, 11, 30)), 2400.0),
    ("safe to spend in leap February", tracker.safe_to_spend(2900, 0, date(2028, 2, 1)), 100.0),
    ("safe to spend when over budget", tracker.safe_to_spend(8000, 9000, today), 0),
]

passed = 0
for name, actual, expected in tests:
    if actual == expected:
        print("PASS", name)
        passed = passed + 1
    else:
        print("FAIL", name, "- got", actual, "but expected", expected)
print(passed, "of", len(tests), "tests passed")
