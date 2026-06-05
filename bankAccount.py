# Base bank account class

class BankAccount:
    bank_title = "FundU National Bank"

    def __init__(self, customer_name, current_balance, minimum_balance, account_number):
        self.customer_name = customer_name
        self.current_balance = current_balance
        self.minimum_balance = minimum_balance
        self._account_number = account_number  # protected member
        self.__routing_number = "053000196"  # private member

    def deposit(self, amount):
        if amount > 0:
            self.current_balance += amount
            print(f"${amount:.2f} deposited.")
            print(f"New balance: ${self.current_balance:.2f}")
        else:
            print("Deposit amount must be greater than 0.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be greater than 0.")
        elif self.current_balance - amount < self.minimum_balance:
            print("Withdrawal denied.")
            print("Minimum balance requirement would be violated.")
        else:
            self.current_balance -= amount
            print(f"${amount:.2f} withdrawn.")
            print(f"New balance: ${self.current_balance:.2f}")

    def get_routing_number(self):
        return self.__routing_number

    def print_customer_information(self):
        print("\n--- Account Information ---")
        print(f"BANK: {BankAccount.bank_title}")
        print(f"CUSTOMER: {self.customer_name}")
        print(f"ACCOUNT NUMBER: {self._account_number}")
        print(f"ROUTING NUMBER: {self.get_routing_number()}")
        print(f"CURRENT BALANCE: ${self.current_balance:.2f}")
        print(f"MINIMUM BALANCE: ${self.minimum_balance:.2f}")