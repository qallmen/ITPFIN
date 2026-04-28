from models import Income, Expense
import storage


class BudgetManager:
    def __init__(self, monthly_limit=50000):
        self.monthly_limit = monthly_limit
        self.transactions = self._load_data()

    def _load_data(self):
        """Converts raw JSON dicts back into Python Objects."""
        raw_data = storage.load_all()
        objects = []
        for item in raw_data:
            if item.get('type') == 'income':
                objects.append(Income(item['amount'], item['date'], item['category']))
            else:
                objects.append(Expense(item['amount'], item['date'], item['category']))
        return objects

    def add_transaction(self, tx_type, amount, date, category):
        """Creates an object, adds to list, and saves to file."""
        if tx_type == 'income':
            new_tx = Income(amount, date, category)
        else:
            new_tx = Expense(amount, date, category)

        self.transactions.append(new_tx)
        self._sync()

        # Checking logic for the "Budget Limit" requirement
        if tx_type == 'expense' and self.get_total_expenses() > self.monthly_limit:
            print("⚠️ ALERT: Monthly budget limit exceeded!")

    def get_total_expenses(self):
        return sum(t.amount for t in self.transactions if isinstance(t, Expense))

    def get_balance(self):
        """Calculates Income minus Expenses."""
        total = 0
        for t in self.transactions:
            if isinstance(t, Income):
                total += t.amount
            else:
                total -= t.amount
        return total

    def _sync(self):
        """Internal method to update the JSON file."""
        data = []
        for t in self.transactions:
            d = t.to_dict()
            d['type'] = 'income' if isinstance(t, Income) else 'expense'
            data.append(d)
        storage.save_all(data)
