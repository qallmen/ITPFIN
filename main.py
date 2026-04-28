from budget import BudgetManager


def main():
    # Initialize the system with a 100,000 limit
    manager = BudgetManager(monthly_limit=100000)

    print("--- Student Finance Tracker ---")

    # Simulate adding data (In a real app, this would come from input())
    manager.add_transaction('income', 15000, '2026-04-28', 'Scholarship')
    manager.add_transaction('expense', 2000, '2026-04-28', 'Coffee & Snacks')

    print(f"Total Expenses: {manager.get_total_expenses()}")
    print(f"Current Balance: {manager.get_balance()}")
    print("--- Data Saved Successfully ---")


if __name__ == "__main__":
    main()