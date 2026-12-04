from abc import ABC, abstractmethod


# Abstraction
class BankAccount(ABC):

    def __init__(self, name, account_number, balance=0):
        self.name = name
        self.account_number = account_number
        self.__balance = balance  # Encapsulation
        self.transactions = []

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.transactions.append(f"Deposited: Rs.{amount}")
            print("Deposit successful!")
        else:
            print("Invalid amount!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount!")
        elif amount > self.__balance:
            print("Insufficient balance!")
        else:
            self.__balance -= amount
            self.transactions.append(f"Withdrawn: Rs.{amount}")
            print("Withdrawal successful!")

    def check_balance(self):
        print("Current Balance: Rs.", self.__balance)

    def transaction_history(self):
        print("\nTransaction History:")
        if not self.transactions:
            print("No transactions yet.")
        else:
            for transaction in self.transactions:
                print(transaction)

    @abstractmethod
    def account_type(self):
        pass


# Inheritance
class SavingsAccount(BankAccount):

    def account_type(self):
        return "Savings Account"


class CurrentAccount(BankAccount):

    def account_type(self):
        return "Current Account"


# Main Program
def main():

    print("===== PYTHON BANKING SYSTEM =====")

    name = input("Enter Account Holder Name: ")
    account_number = input("Enter Account Number: ")

    print("\n1. Savings Account")
    print("2. Current Account")

    choice = input("Choose Account Type: ")

    if choice == "1":
        account = SavingsAccount(name, account_number)
    elif choice == "2":
        account = CurrentAccount(name, account_number)
    else:
        print("Invalid account type!")
        return

    print("\nAccount Created Successfully!")
    print("Account Type:", account.account_type())

    while True:

        print("\n===== BANKING MENU =====")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Transaction History")
        print("5. Exit")

        option = input("Enter your choice: ")

        try:

            if option == "1":
                amount = float(input("Enter deposit amount: "))
                account.deposit(amount)

            elif option == "2":
                amount = float(input("Enter withdrawal amount: "))
                account.withdraw(amount)

            elif option == "3":
                account.check_balance()

            elif option == "4":
                account.transaction_history()

            elif option == "5":
                print("Thank you for using our Banking System!")
                break

            else:
                print("Invalid choice!")

        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":
    main()
