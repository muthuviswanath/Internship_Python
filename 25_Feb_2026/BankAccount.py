class BankAccount:
        def set_balance(self, balance):
            self._balance = balance

        def get_balance(self):
            return self._balance

b = BankAccount()
b.set_balance(100)
print(b.get_balance())
print(b._balance)
