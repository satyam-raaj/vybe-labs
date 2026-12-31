class BankAccount2:
    def __init__(self, bal):
        self.__balance = bal
    def deposit(self, amount):
        self.__balance += amount
    def withdraw(self, amount):
        if self.__balance>= amount:
             self.__balance -= amount
        else:
            print("Insufficient funds")
    def get_balance(self):
        return self.__balance
    def __str__(self):
        return f"BankAccount(balance={self.__balance})"