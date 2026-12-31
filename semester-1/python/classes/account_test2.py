import bankaccount2

def main():
    start_bal=float(input("Enter starting balance: "))
    savings = bankaccount2.BankAccount2(start_bal)
    pay=float(input("Enter pay amount: "))
    print("i want to deposit in my account:")
    savings.deposit(pay)
    print(savings)
    cash=float(input("Enter cash amount to withdraw: "))
    print("i want to withdraw in cash:")
    savings.withdraw(cash)
    print(savings)
if __name__ == "__main__":
    main()