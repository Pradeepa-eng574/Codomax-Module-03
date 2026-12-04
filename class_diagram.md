# Class Diagram - Python Banking System

```text
              BankAccount
                   |
        -------------------------
        |          |            |
   account_holder  account_number  balance
                   |
              transactions
                   |
        -------------------------
        |          |            |
      deposit    withdraw   check_balance
                   |
           transaction_history
```

## Class Description

The `BankAccount` class manages customer account details and banking operations.

### Attributes
- account_holder
- account_number
- balance
- transactions

### Methods
- deposit()
- withdraw()
- check_balance()
- transaction_history()
