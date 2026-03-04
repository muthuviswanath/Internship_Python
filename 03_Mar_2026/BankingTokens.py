class BankTokens:
    # implement __iter__() and __next__()

    def __init__(self, customers):
        self.customers = customers
        self.current = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < len(self.customers):
            customer = self.customers[self.current]
            self.current += 1
            return f"Serving : {customer}"
        else:
            raise StopIteration

banking_queue = BankTokens(["Rohan","Raghu","Pradeep","Milton","Muthu"])
for token in banking_queue:
    print(token)