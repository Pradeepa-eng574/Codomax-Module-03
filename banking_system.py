class BankAccount:
    def __init__(self, account_holder, account_number, balance=0):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance
        self.transactions = []

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transactions.append(f"Deposited: Rs.{amount}")
            print("Deposit successful!")
        else:
            print("Enter a valid amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Enter a valid amount.")
        elif amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            self.transactions.append(f"Withdrawn: Rs.{amount}")
            print("Withdrawal successful!")

    def check_balance(self):
        print("Account Holder:", self.account_holder)
        print("Account Number:", self.account_number)
        print("Current Balance: Rs.", self.balance)

    def transaction_history(self):
        print("\nTransaction History:")
        if not self.transactions:
            print("No transactions yet.")
        else:
            for transaction in self.transactions:
                print(transaction)


def main():
    print("===== PYTHON BANKING SYSTEM =====")

    name = input("Enter Account Holder Name: ")
    account_number = input("Enter Account Number: ")

    account = BankAccount(name, account_number)

    while True:
        print("\n1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Transaction History")
        print("5. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                amount = float(input("Enter deposit amount: "))
                account.deposit(amount)

            elif choice == "2":
                amount = float(input("Enter withdrawal amount: "))
                account.withdraw(amount)

            elif choice == "3":
                account.check_balance()

            elif choice == "4":
                account.transaction_history()

            elif choice == "5":
                print("Thank you for using our banking system!")
                break

            else:
                print("Invalid choice!")

        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":
    main()
