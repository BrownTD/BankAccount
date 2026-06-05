from bankAccount import BankAccount

class CheckingAccount(BankAccount):
    def __init__(self, customer_name, current_balance, minimum_balance, account_number, transfer_limit):
        super().__init__(customer_name, current_balance, minimum_balance, account_number)
        self.transfer_limit = transfer_limit

    def transfer(self, amount, other_account):
        if amount > self.transfer_limit:
            print("Transfer denied.")
            print("Transfer limit exceeded.")
        elif self.current_balance - amount < self.minimum_balance:
            print("Transfer denied.")
            print("Minimum balance requirement would be violated.")
        else:
            self.current_balance -= amount
            other_account.current_balance += amount
            print(f"${amount:.2f} transferred to {other_account.customer_name}.")