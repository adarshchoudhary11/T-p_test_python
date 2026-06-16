# Q1. Create a class BankAccount with: (4 Marks)
# • Private variable __balance = 10000 
# • Method deposit(amount) → add to balance and print new balance
# • Method withdraw(amount) → if amount > balance print 'Insufficient!', else deduct
# • Method get_balance() → print current balance 
# Create 2 objects and perform deposit and withdraw operations on both.



class BankAccount:
    def __init__(self):
        self.__balance = 10000
    
    def deposit(self, amount):
        self.__balance += amount
        print("New balance:", self.__balance)

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient!")
        else:
            self.__balance -= amount
            print("New balance:", self.__balance)
            
    def get_balance(self):
        print("Current balance:", self.__balance)

obj1 = BankAccount()
obj2 = BankAccount()

obj1.deposit(5000)
obj1.withdraw(2000)
obj1.get_balance()

obj2.deposit(10000)
obj2.withdraw(5000)
obj2.get_balance()