class Transaction:
    def __init__(self, amount, date, category):
        self.amount = float(amount)
        self.date = date
        self.category = category

    def to_dict(self):
        return {"amount": self.amount, "date": self.date, "category": self.category}

class Income(Transaction):
    pass

class Expense(Transaction):
    pass