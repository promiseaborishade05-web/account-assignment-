from Account import Account


class Savings(Account):
    def __init__(self, owner, balance=0):
        super().__init__(owner, balance)
        self.interest_rate = 0.02
        self.withdraw_limit = 100

    def withdraw(self, amount):
        """Override withdraw to enforce the $100 withdraw limit"""
        if amount > self.withdraw_limit:
            print(f"Withdrawal failed. Amount exceeds withdraw limit of ${self.withdraw_limit}.")
        elif amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self._balance:
            print("Invalid withdrawal amount or insufficient funds.")
        else:
            self._balance -= amount
            print(f"Withdrawal of ${amount} successful. New balance: ${self._balance}")

    def apply_interest(self):
        interest = self.get_balance() * self.interest_rate
        self.deposit(interest)
        print(f"Interest of {interest} applied. New balance: {self.get_balance()}")



if __name__ == "__main__":
    print("---Savings Account---")
    savings = Savings("Alice", 1000)
    print(f"Initial balance: {savings.get_balance()}")
    savings.deposit(500)
    savings.withdraw(50)
    savings.apply_interest()