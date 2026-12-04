# Class Diagram - Python Banking System

## BankAccount (Abstract Class)
### Attributes
- name
- account_number
- __balance
- transactions

### Methods
- deposit()
- withdraw()
- check_balance()
- transaction_history()
- account_type()

## Child Classes

### SavingsAccount
- Inherits from BankAccount
- Implements account_type()

### CurrentAccount
- Inherits from BankAccount
- Implements account_type()

## OOP Concepts
- Abstraction
- Encapsulation
- Inheritance
- Polymorphism
